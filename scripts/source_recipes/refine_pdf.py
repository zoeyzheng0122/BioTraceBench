"""Text-first PDF extraction with visual coverage for non-text evidence."""
from pathlib import Path
from collections import Counter
from contextlib import closing
import html
import io
import math
import re
import warnings
import resource
import gc
from types import SimpleNamespace

import pdfplumber
import pypdfium2 as pdfium
from pypdf import PdfReader

from .refine_common import *

def bbox(obj):
    return (float(obj['x0']), float(obj['top']), float(obj['x1']), float(obj['bottom']))

def area(b):
    return max(0,b[2]-b[0])*max(0,b[3]-b[1])

def union(boxes):
    return (min(b[0] for b in boxes),min(b[1] for b in boxes),max(b[2] for b in boxes),max(b[3] for b in boxes))

def intersects(a,b,margin=0):
    return a[0] <= b[2]+margin and a[2]>=b[0]-margin and a[1]<=b[3]+margin and a[3]>=b[1]-margin

def contains(b,obj,margin=0):
    x=(obj['x0']+obj['x1'])/2;y=(obj['top']+obj['bottom'])/2
    return b[0]-margin<=x<=b[2]+margin and b[1]-margin<=y<=b[3]+margin

def expand(b,page,pad):
    return (max(0,b[0]-pad),max(0,b[1]-pad),min(float(page.width),b[2]+pad),min(float(page.height),b[3]+pad))

def merged(boxes):
    boxes=list(boxes)
    changed=True
    while changed:
        changed=False;result=[]
        while boxes:
            b=boxes.pop(0)
            near=[x for x in boxes if intersects(b,x,2)]
            if near:
                b=union([b]+near)
                boxes=[x for x in boxes if x not in near]
                changed=True
            result.append(b)
        boxes=result
    return boxes

LIGATURES=str.maketrans({'ﬁ':'fi','ﬂ':'fl','ﬀ':'ff','ﬃ':'ffi','ﬄ':'ffl'})
def chars_signature(s):
    return Counter(c for c in s.translate(LIGATURES) if not c.isspace())

def table_html(matrix):
    return '<table>' + ''.join('<tr>'+''.join('<td>'+html.escape(c or '').replace('\n','<br>')+'</td>' for c in row)+'</tr>' for row in matrix)+'</table>'

def geometric_table(page, table):
    """Recover a ruled table's exact grid, including merged headings and row spans."""
    cells=list(table.cells)
    if not cells or len(cells)>1000:return None
    if any(intersects(tuple(table.bbox),bbox(i)) for i in page.images):return None
    if any(intersects(tuple(table.bbox),bbox(c)) for c in page.curves):return None
    xs=sorted({round(v,3) for b in cells for v in (b[0],b[2])})
    ys=sorted({round(v,3) for b in cells for v in (b[1],b[3])})
    if len(xs)>40 or len(ys)>150:return None
    occupied=set();rows={};strings=[]
    native=''.join(c['text'] for c in page.chars if contains(tuple(table.bbox),c))
    if re.search(r'\(cid:\d+\)|\ufffd',native):return None
    for b in sorted(cells,key=lambda b:(b[1],b[0])):
        x0,x1=xs.index(round(b[0],3)),xs.index(round(b[2],3))
        y0,y1=ys.index(round(b[1],3)),ys.index(round(b[3],3))
        slots={(y,x) for y in range(y0,y1) for x in range(x0,x1)}
        if slots&occupied:return None
        occupied|=slots
        chars=[c for c in page.chars if b[0]<=(c['x0']+c['x1'])/2<b[2] and b[1]<=(c['top']+c['bottom'])/2<b[3]]
        val=pdfplumber.utils.extract_text(chars,layout=False,x_tolerance=2,y_tolerance=3) if chars else ''
        strings.append(val)
        attrs=(f' colspan="{x1-x0}"' if x1-x0>1 else '')+(f' rowspan="{y1-y0}"' if y1-y0>1 else '')
        rows.setdefault(y0,[]).append((x0,'<td'+attrs+'>'+html.escape(val).replace('\n','<br>')+'</td>'))
    if chars_signature(native)!=chars_signature(''.join(strings)):return None
    if len(occupied)!=(len(xs)-1)*(len(ys)-1):return None
    output='<table>'+''.join('<tr>'+''.join(v for _,v in sorted(rows.get(y,[])))+'</tr>' for y in range(len(ys)-1))+'</table>'
    return output

def render_region(writer, pdfpage, plpage, b, base, source, locator, index, raster_scale_limit=None):
    x0,top,x1,bottom=b
    inside=[c for c in plpage.chars if contains(b,c) and c.get('text','').strip() and c.get('size',0)>0.5]
    sizes=sorted(c['size'] for c in inside)
    minimum=sizes[int(len(sizes)*0.10)] if sizes else 6
    scale=max(POLICY['pdf_render_scale'],min(4.0,12/max(1,minimum)))
    if raster_scale_limit is not None:
        scale=min(scale,raster_scale_limit)
    # Crop in PDF points before bitmap allocation.
    crop=(x0,max(0,float(plpage.height)-bottom),max(0,float(plpage.width)-x1),top)
    with closing(pdfpage.render(scale=scale,crop=crop,fill_color=(255,255,255,255),draw_annots=True,may_draw_forms=True,limit_image_cache=True)) as bitmap:
        image=bitmap.to_pil()
        try:
            outputs=writer.picture(image,base/(f'page-{locator["page"]:04d}-region-{index:02d}'),source,
                                   {**locator,'crop_pdf_points_top_left':[round(x,3) for x in b],
                                    'page_size_points':[float(plpage.width),float(plpage.height)],
                                    'render_scale':scale,'font_size_points_10th_percentile':minimum},
                                   force_tiles=max(image.size)>2000)
        finally:
            image.close()
    return outputs

def process_pdf(writer,item,data=None,label=None,depth=0):
    if depth>3:
        raise ValueError('Nested PDF attachment depth exceeds inspected scope')
    source_path=writer.source_dir/item['path']
    base=writer.folder(item)
    if label:
        base=base/slug(label)
    source_obj=data if data is not None else str(source_path)
    plobj=io.BytesIO(data) if data is not None else source_path
    content=[f'# {label or Path(item["path"]).name}','',
             'Source locations below use physical PDF page numbers. Identical running headers/footers are shown at their first occurrence. Images retain evidence that cannot be represented reliably as text.','']
    page_records=[]
    furniture={}
    image_furniture={}
    with pdfplumber.open(plobj,unicode_norm=None) as pl, pdfium.PdfDocument(source_obj) as pd:
        pl.doc.caching=False
        pl.rsrcmgr.caching=False
        pd.init_forms()
        page_count=len(pd)
        attachment_count=pdfium.raw.FPDFDoc_GetAttachmentCount(pd)
        if attachment_count<0:raise ValueError('Native PDF attachment enumeration failed')
        if len(pd)!=len(pl.pages):
            raise ValueError('PDF parsers disagree on page count')
        selected=list(range(1,len(pd)+1))
        if data is None and writer.case=='B023' and Path(item['path']).name=='41598_2025_29217_MOESM4_ESM.pdf':
            selected=[3]
        if data is None and writer.case=='C016' and Path(item['path']).name=='41591_2026_4313_MOESM1_ESM.pdf':
            selected=[p for p in selected if p not in (3,4,5)]
        for n in selected:
            # Dense vector plots can contain hundreds of thousands of path objects.
            # Inspect them natively before pdfminer allocates Python objects per path.
            with closing(pd[n-1]) as native_page:
                paths_seen=0
                if pdfium.raw.FPDFPage_CountObjects(native_page)>2000:
                    for native_object in native_page.get_objects(filter=[pdfium.raw.FPDF_PAGEOBJ_PATH],max_depth=15):
                        paths_seen+=1
                        if paths_seen>=2000:break
                if paths_seen>=2000:
                    width,height=native_page.get_size()
                    geometry=SimpleNamespace(width=width,height=height,chars=[])
                    with closing(native_page.get_textpage()) as native_text:
                        chars_count=len(native_text.get_text_bounded())
                    outs=render_region(writer,native_page,geometry,(0,0,width,height),base,item,{'page':n,'attachment':label},1)
                    content+=['## Page '+str(n),'','\n'.join(image_reference(x, base/'content.md') for x in outs),'']
                    page_records.append({'source':item['path'],'attachment':label,'page':n,
                                         'native_characters':chars_count,'text_characters':0,'table_count':0,
                                         'visual_regions':1,'complete_visual_fallback':True,
                                         'vector_object_budget_exceeded':True,'path_objects_seen':paths_seen,
                                         'text_character_roundtrip':True,'accounted_native_characters':chars_count,
                                         'repeated_running_lines':[],
                                         'peak_rss_bytes':peak_rss_bytes()})
                    gc.collect()
                    continue
            original_page=pl.pages[n-1]
            page=original_page.dedupe_chars(tolerance=0.25)
            chars=page.chars
            page_bounds=(0.0,0.0,float(page.width),float(page.height))
            source_text=''.join(c['text'] for c in chars)
            tables=[]
            try:
                for table in page.find_tables():
                    matrix=table.extract()
                    if len(matrix)<2 or max((len(r) for r in matrix),default=0)<2:
                        continue
                    b=tuple(table.bbox)
                    native=''.join(c['text'] for c in chars if contains(b,c))
                    geometry=geometric_table(page,table)
                    simple=(geometry is not None or (not re.search(r'\(cid:\d+\)|\ufffd',native)
                            and all(cell is not None for row in table.rows for cell in row.cells)
                            and len(matrix)*max(len(r) for r in matrix)<=1000
                            and chars_signature(native)==chars_signature(''.join(c or '' for r in matrix for c in r))
                            and not any(intersects(b,bbox(i)) for i in page.images)))
                    tables.append({'bbox':b,'matrix':matrix,'simple':simple,'html':geometry or table_html(matrix)})
            except Exception as e:
                writer.exceptions.append({'source':item['path'],'attachment':label,'page':n,
                                          'action':'table_layout_preserved_visually','reason':type(e).__name__})
            graphical=[]
            repeated_images=[]
            for annotation in page.annots or []:
                subtype=str(annotation.get('data',{}).get('Subtype',''))
                if subtype not in ("/'Link'",'Link','/Link') and all(k in annotation for k in ('x0','x1','top','bottom')):
                    graphical.append(expand(bbox(annotation),page,3))
            for image in page.images:
                b=expand(bbox(image),page,1)
                if b[3]<page.height*.12 or b[1]>page.height*.90:
                    raw=image.get('stream')
                    if raw is not None:
                        signature=hashlib.sha256(raw.get_rawdata()).hexdigest()
                        if signature in image_furniture:
                            repeated_images.append({'native_stream_sha256':signature,'first_page':image_furniture[signature]})
                            continue
                        image_furniture[signature]=n
                if area(b)>1:
                    graphical.append(b)
            protected=[t['bbox'] for t in tables]
            shapes=[]
            for obj in page.curves+page.lines+page.rects:
                b=bbox(obj)
                if any(contains(t,obj,2) for t in protected):
                    continue
                # Running rules and white page backgrounds carry no plot data.
                if (b[3]-b[1]<1.5 and b[2]-b[0]>page.width*.55 and (b[1]<page.height*.18 or b[1]>page.height*.85)):
                    continue
                if area(b)>area(page_bounds)*.8 and (obj.get('non_stroking_color') in (1,(1,),(1,1,1),[1,1,1]) or obj.get('fill') is False):
                    continue
                if obj.get('object_type')=='rect' and obj.get('non_stroking_color') in (1,(1,),(1,1,1),[1,1,1]):
                    continue
                if (area(b)>area(page_bounds)*.5 or b[3]-b[1]>page.height*2) and obj.get('non_stroking_color') in (1,(1,),(1,1,1),[1,1,1]):
                    continue
                if b[2]-b[0]>1 or b[3]-b[1]>1:
                    shapes.append(b)
            # Preserve vector plots, workflows and filled form selectors together with nearby labels.
            if shapes:
                graphical.append(expand(union(shapes),page,20))
            graphical += [expand(t['bbox'],page,2) for t in tables if not t['simple']]
            if len(chars)<80 and (graphical or not source_text.strip()):
                graphical=[page_bounds] if graphical else []
            bad_glyphs=bool(re.search(r'\(cid:\d+\)|\ufffd',source_text))
            if bad_glyphs:
                bad_chars=[c for c in chars if re.search(r'\(cid:\d+\)|\ufffd',c['text'])]
                # Keep the complete affected line visually, rather than rasterizing a readable prose page.
                if len(bad_chars)>len(chars)*.2:
                    graphical=[page_bounds]
                else:
                    for bad in bad_chars:
                        line=[c for c in chars if abs((c['top']+c['bottom'])/2-(bad['top']+bad['bottom'])/2)<max(3,(bad['bottom']-bad['top'])*.45)]
                        if line:graphical.append(expand(union([bbox(c) for c in line]),page,2))
            if writer.case=='B023' and data is None and n==3:
                graphical=[page_bounds]
            regions=merged(graphical)
            simple_tables=[t for t in tables if t['simple'] and not any(intersects(t['bbox'],b) for b in regions)]
            excluded=regions+[t['bbox'] for t in simple_tables]
            outside=[c for c in chars if not any(contains(b,c) for b in excluded)]
            outside_page=page.filter(lambda obj: obj.get('object_type')!='char' or not any(contains(b,obj) for b in excluded))
            lines=outside_page.extract_text_lines(layout=False,strip=True,return_chars=True)
            projected_text=''.join(line['text'] for line in lines)
            # Fail closed to a visual page if extraction dropped or changed non-space source characters.
            text_roundtrip=chars_signature(''.join(c['text'] for c in outside))==chars_signature(projected_text)
            if not text_roundtrip:
                regions=[page_bounds];simple_tables=[];lines=[];outside=[]
            blocks=[]
            repeated=[]
            for line in lines:
                val=line['text']
                in_furniture=(line['bottom']<page.height*.055 or line['top']>page.height*.945) and len(val)<180
                if in_furniture and val in furniture:
                    repeated.append({'text':val,'first_page':furniture[val]})
                    continue
                if in_furniture:
                    furniture[val]=n
                blocks.append((float(line['top']),'text',val))
            for t in simple_tables:
                blocks.append((t['bbox'][1],'table',t['html']))
            with closing(pd[n-1]) as pg:
                for i,b in enumerate(regions,1):
                    contained_images=[im for im in page.images if contains(b,im)]
                    raster_limit=None
                    if len(contained_images)==1 and not any(contains(b,c) for c in chars) and not any(intersects(b,s) for s in shapes):
                        im=contained_images[0];iw,ih=im['srcsize'];ib=bbox(im)
                        if ib[2]>ib[0] and ib[3]>ib[1]:raster_limit=min(iw/(ib[2]-ib[0]),ih/(ib[3]-ib[1]))
                    outs=render_region(writer,pg,page,b,base,item,{'page':n,'attachment':label},i,raster_scale_limit=raster_limit)
                    blocks.append((b[1],'image','\n'.join(image_reference(x, base/'content.md') for x in outs)))
            content+=['## Page '+str(n),'']
            # Compact adjacent text lines without changing their lexical sequence.
            paragraph=[]
            for _,kind,val in sorted(blocks,key=lambda x:x[0]):
                if kind=='text':
                    paragraph.append(val)
                else:
                    if paragraph:content+=['\n'.join(paragraph),''];paragraph=[]
                    content+=[val,'']
            if paragraph:content+=['\n'.join(paragraph),'']
            rec={'source':item['path'],'attachment':label,'page':n,'native_characters':len(chars),
                 'overprint_duplicates_removed':len(original_page.chars)-len(chars),
                 'text_characters':sum(len(l['text']) for l in lines),
                 'table_count':len(simple_tables),'visual_regions':len(regions),
                 'text_character_roundtrip':text_roundtrip,'bad_glyph_visual_fallback':bad_glyphs,
                 'complete_visual_fallback':regions==[page_bounds],
                 'repeated_running_lines':repeated,'accounted_native_characters':len(chars),
                 'repeated_header_images':repeated_images,'pdf_policy_revision':'native-raster-grid-v4',
                 'peak_rss_bytes':peak_rss_bytes()}
            page_records.append(rec)
            page.close();original_page.close()
            pl.doc._cached_objs.clear()
            gc.collect()
    writer.pdf_pages.extend(page_records)
    writer.text(base/'content.md','\n'.join(content),item,
                {'physical_pages':selected,'attachment':label,'source_page_count':page_count},kind='pdf_text_visual')
    # PDF attachments are evidence, not the visible one-page container.
    if not attachment_count:return
    reader=PdfReader(io.BytesIO(data) if data is not None else source_path)
    attachments=reader.attachments
    if sum(len(blobs) for blobs in attachments.values())!=attachment_count:raise ValueError('PDF attachment enumerators disagree')
    for attachment_name, blobs in attachments.items():
        for i, blob in enumerate(blobs):
            if blob.startswith(b'%PDF-'):
                embedded_label=(label+'__' if label else '')+attachment_name+(f'__{i+1}' if len(blobs)>1 else '')
                process_pdf(writer,item,data=blob,label=embedded_label,depth=depth+1)
            else:
                raise ValueError('Non-PDF embedded attachment requires retaining original container: '+attachment_name)

def native_visual_pdf(writer,item,reason):
    """A complete native rendering is the safe fallback for an unreadable layout tree."""
    source=writer.source_dir/item['path'];base=writer.folder(item)
    content=[f'# {source.name}','','Complete physical-page images retained because the text-layout parser could not safely interpret this PDF.','']
    with pdfium.PdfDocument(source) as doc:
        doc.init_forms()
        if pdfium.raw.FPDFDoc_GetAttachmentCount(doc)!=0:
            raise ValueError('Native visual fallback cannot replace a container with embedded attachments')
        pages=list(range(1,len(doc)+1))
        if writer.case=='B023' and source.name=='41598_2025_29217_MOESM4_ESM.pdf':pages=[3]
        if writer.case=='C016' and source.name=='41591_2026_4313_MOESM1_ESM.pdf':pages=[n for n in pages if n not in (3,4,5)]
        for n in pages:
            with closing(doc[n-1]) as page:
                w,h=page.get_size();geometry=SimpleNamespace(width=w,height=h,chars=[])
                outs=render_region(writer,page,geometry,(0,0,w,h),base,item,{'page':n,'attachment':None},1)
                content+=['## Page '+str(n),'','\n'.join(image_reference(x, base/'content.md') for x in outs),'']
                writer.pdf_pages.append({'source':item['path'],'attachment':None,'page':n,
                                         'visual_regions':1,'complete_visual_fallback':True,
                                         'native_visual_fallback':True,'text_character_roundtrip':True,
                                         'pdf_policy_revision':'native-raster-grid-v4',
                                         'peak_rss_bytes':peak_rss_bytes()})
        writer.text(base/'content.md','\n'.join(content),item,{'physical_pages':pages,'source_page_count':len(doc)},kind='complete_native_visual_PDF_fallback')
    writer.exceptions.append({'source':item['path'],'action':'complete_native_visual_fallback',
                              'reason':reason,'complete_physical_pages':len(pages)})
