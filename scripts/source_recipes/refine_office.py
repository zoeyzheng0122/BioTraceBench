"""OOXML extraction preserving lexical values and source structure."""
from pathlib import Path
from lxml import etree as ET
import csv
import io
import json
import posixpath
import re
import sys
import tempfile
import zipfile
import struct

from .refine_common import *

S = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'

def text(node):
    """Preserve superscripts, subscripts, tabs and explicit line breaks."""
    pieces = []
    for child in node:
        kind = local(child.tag)
        if kind in ('t', 'delText', 'instrText'):
            pieces.append(child.text or '')
        elif kind == 'tab':
            pieces.append('\t')
        elif kind in ('br', 'cr'):
            pieces.append('\n')
        elif kind in ('footnoteReference','endnoteReference'):
            pieces.append(' ['+kind+':'+child.get('{'+W+'}id','')+'] ')
        elif kind in ('del','ins'):
            pieces.append(' ['+kind+']'+text(child)+'[/'+kind+'] ')
        elif kind == 'r':
            content = text(child)
            va = child.find('.//{' + W + '}vertAlign')
            if va is not None and content:
                val = va.get('{' + W + '}val')
                content = ('^(' + content + ')') if val == 'superscript' else ('_(' + content + ')') if val == 'subscript' else content
            pieces.append(content)
        elif kind in ('oMath', 'oMathPara'):
            pieces.append(math_text(child))
        elif kind not in ('rPr', 'pPr', 'tcPr', 'tblPr', 'tblGrid'):
            pieces.append(text(child))
    return ''.join(pieces)

def math_text(node):
    if node is None:return ''
    k = local(node.tag)
    children = [c for c in node if not local(c.tag).endswith('Pr')]
    if k == 't':
        return node.text or ''
    if k == 'f':
        return '(' + math_text(node.find('{*}num')) + ')/(' + math_text(node.find('{*}den')) + ')'
    if k in ('sSup', 'sSub', 'sSubSup'):
        base = math_text(node.find('{*}e'))
        sub = node.find('{*}sub'); sup = node.find('{*}sup')
        return base + ('_(' + math_text(sub) + ')' if sub is not None else '') + ('^(' + math_text(sup) + ')' if sup is not None else '')
    if k == 'rad':
        return 'root(' + ','.join(math_text(c) for c in children) + ')'
    return ''.join(math_text(c) for c in children)

def rels(z, part):
    rp = str(Path(part).parent / '_rels' / (Path(part).name + '.rels'))
    if rp not in z.namelist():
        return {}
    return {r.get('Id'): {'target': posixpath.normpath(posixpath.join(posixpath.dirname(part), r.get('Target', ''))),
                         'type': r.get('Type', ''), 'mode': r.get('TargetMode')}
            for r in ET.fromstring(z.read(rp))}

def cell_text(cell, shared):
    kind = cell.get('t', 'n')
    v = cell.find('{' + S + '}v')
    raw = v.text if v is not None else None
    if kind == 's':
        return shared[int(raw)] if raw is not None else ''
    if kind == 'inlineStr':
        return ''.join(n.text or '' for n in cell.findall('.//{' + S + '}t'))
    return raw if raw is not None else ''

def excel(writer, item):
    path = writer.source_dir / item['path']
    base = writer.folder(item)
    source_counts = 0
    retained_counts = 0
    notes = [f'# {Path(item["path"]).name}', '',
             'Tables preserve original worksheet row numbers and column letters. Numeric values use the exact stored OOXML representation; formulas are not recalculated.', '']
    selection = {}
    if writer.case == 'B012':
        selection = {'sheets': ['Table S1', 'Table S2']}
    metadata = {'source': item['path'], 'source_sha256': item['sha256'], 'sheets': []}
    with zipfile.ZipFile(path) as z:
        ns = {'s': S}
        shared = []
        if 'xl/sharedStrings.xml' in z.namelist():
            shared = [''.join(t.text or '' for t in si.findall('.//s:t', ns)) for si in ET.fromstring(z.read('xl/sharedStrings.xml'))]
        formats = {}
        styles = []
        if 'xl/styles.xml' in z.namelist():
            sty = ET.fromstring(z.read('xl/styles.xml'))
            formats = {n.get('numFmtId'): n.get('formatCode') for n in sty.findall('s:numFmts/s:numFmt', ns)}
            styles = [n.get('numFmtId', '0') for n in sty.findall('s:cellXfs/s:xf', ns)]
        relationships = {r.get('Id'): r.get('Target') for r in ET.fromstring(z.read('xl/_rels/workbook.xml.rels'))}
        workbook = ET.fromstring(z.read('xl/workbook.xml'))
        for sheet in workbook.find('s:sheets', ns):
            name = sheet.get('name')
            if selection.get('sheets') and name not in selection['sheets']:
                continue
            target = relationships[sheet.get('{' + R + '}id')]
            target = target.lstrip('/') if target.startswith('/') else posixpath.normpath(posixpath.join('xl', target))
            cells_by_row = {}
            types, formulas, special_formats = {}, [], {}
            source_cell_hash = hashlib.sha256()
            kept_source = {}
            scan_seen = set()
            with z.open(target) as stream:
                for _, row in ET.iterparse(stream, events=('end',), tag='{' + S + '}row'):
                    values = {}
                    row_no = int(row.get('r'))
                    raw_cells = []
                    for c in row:
                        coord = c.get('r'); val = cell_text(c, shared)
                        if val == '' and c.find('s:f', ns) is None:
                            continue
                        source_counts += 1
                        keep = True
                        if writer.case == 'B010':
                            keep = coord == 'B1'
                            if val == 'FileScan':
                                keep = True
                            if re.match(r'R\d+[^,]*,\d+', val):
                                prefix = val.split(',')[0]
                                keep = prefix not in scan_seen
                                scan_seen.add(prefix)
                        elif writer.case == 'B038':
                            keep = c.get('t') in ('s', 'inlineStr', 'str') and (row_no <= 2 or re.search(r'control|light|line\s*[23]', val, re.I))
                        elif writer.case == 'B024':
                            # The workbook maps all files; row filtering follows native regimen names.
                            pass
                        elif writer.case == 'C018':
                            col=re.sub(r'\d+$','',coord)
                            if name=='Extended Data Figure 5':
                                keep=col in ('A','J','K','R','S') or coord in ('H1','L1')
                            else:
                                keep=col in ('A','B','O','P','Q','AA','AB','AC') or coord in ('L1','R1')
                        values[coord] = val
                        raw_cells.append((coord, val, c))
                        if keep:
                            types[coord] = c.get('t', 'n')
                    if writer.case == 'B024':
                        row_keep = row_no == 1 or any(re.search(r'Exercise|Unloading', v, re.I) for v in values.values())
                    elif writer.case == 'C018':
                        wc='A' if name=='Extended Data Figure 5' else 'B'
                        week=values.get(wc+str(row_no),'')
                        try:
                            row_keep=row_no<=3 or float(week)<=48
                        except ValueError:
                            row_keep=True
                    else:
                        row_keep = True
                    kept = {}
                    for coord, val, c in raw_cells:
                        if coord not in types or not row_keep:
                            types.pop(coord, None)
                            continue
                        kept[coord] = val
                        kept_source[coord] = val
                        source_cell_hash.update(encoded([coord, val]))
                        retained_counts += 1
                        f = c.find('s:f', ns)
                        if f is not None:
                            formulas.append({'cell': coord, 'formula': f.text or '', 'attributes': dict(f.attrib), 'cached': val})
                        si = int(c.get('s', '0'))
                        nf = styles[si] if si < len(styles) else '0'
                        if nf != '0':
                            special_formats[coord] = formats.get(nf, {'9': '0%', '10': '0.00%', '49': '@'}.get(nf, 'Excel built-in format ' + nf))
                    if kept:
                        cells_by_row[row_no] = kept
                    row.clear()
            if not cells_by_row:
                continue
            # Source workbook geometry and comments stay in the non-model provenance map.
            with z.open(target) as stream:
                merges = [n.get('ref') for _, n in ET.iterparse(stream, events=('end',), tag='{' + S + '}mergeCell')]
            def col_number(s):
                n = 0
                for x in re.sub(r'\d+$', '', s):
                    n = n * 26 + ord(x) - 64
                return n
            cols = sorted({re.sub(r'\d+$', '', c) for r in cells_by_row.values() for c in r}, key=col_number)
            rel = base / (slug(name) + '.tsv')
            dest = writer.output_dir / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            with dest.open('w', encoding='utf-8', newline='') as out:
                w = csv.writer(out, delimiter='\t', lineterminator='\n')
                w.writerow(['SourceRow'] + cols)
                for n, vals in sorted(cells_by_row.items()):
                    w.writerow([n] + [vals.get(c + str(n), '') for c in cols])
            restored = {}
            with dest.open(encoding='utf-8', newline='') as inp:
                rr = csv.reader(inp, delimiter='\t'); header = next(rr)
                for r in rr:
                    for col, val in zip(header[1:], r[1:]):
                        coord = col + r[0]
                        if coord in kept_source:
                            restored[coord] = val
            if restored != kept_source:
                raise ValueError('Lexical cell roundtrip failed: ' + name)
            writer.register(rel, item, {'worksheet': name, 'source_rows': sorted(cells_by_row), 'source_columns': cols}, kind='worksheet_tsv')
            notes += ['## ' + name, '', 'Table: ' + rel.name, '']
            if writer.case=='C018':
                notes+=['Selection: source-labeled semaglutide 2.4 mg and bimagrumab 30 mg/kg + semaglutide 2.4 mg; baseline through Week 48. Original parent headers and estimand labels retained.','']
            if merges:
                notes += ['Original merged ranges: ' + ', '.join(merges), '']
            if formulas:
                notes += ['Formulas and cached values:', '']
                notes += [f'- {f["cell"]}: ={f["formula"]}; cached={f["cached"]}' for f in formulas]
                notes.append('')
            if special_formats:
                notes += ['Source display formats (stored values above are unchanged):', '']
                notes += [f'- {c}: {fmt}' for c, fmt in special_formats.items()]
                notes.append('')
            rec = {'worksheet': name, 'part': target, 'retained_cells': len(kept_source),
                   'lexical_sha256': source_cell_hash.hexdigest(), 'roundtrip': 'exact',
                   'cell_types': types, 'formulas': formulas, 'merged_ranges': merges,
                   'number_formats': special_formats, 'rows': sorted(cells_by_row), 'columns': cols}
            metadata['sheets'].append(rec)
            writer.cell_checks.append({k:rec[k] for k in ('worksheet', 'retained_cells', 'lexical_sha256', 'roundtrip')})
        extra_xml = []
        for member in z.namelist():
            if re.search(r'xl/(?:comments|threadedComments|charts)/?', member) and member.endswith('.xml'):
                t = ' '.join(ET.fromstring(z.read(member)).itertext())
                if t.strip():
                    extra_xml.append('## ' + member + '\n\n' + t)
        if extra_xml:
            notes.extend(extra_xml)
    notes += [f'Source selection retained {retained_counts} cells. Source locations are recorded in the refinement provenance map.', '']
    writer.text(base / 'source-notes.md', '\n'.join(notes), item, {'worksheet_selection': selection}, kind='worksheet_context')
    metadata['source_cells_read'] = source_counts
    write_json(context().audit / 'cell-maps' / (writer.case + '__' + slug(Path(item['path']).stem) + '.json'), metadata)

def word_table(node):
    """HTML retains merged headings, vertical merges, and paragraph boundaries."""
    rows = []
    for tr in node.findall('{' + W + '}tr'):
        row = []
        col = 0
        for tc in tr.findall('{' + W + '}tc'):
            span = tc.find('{' + W + '}tcPr/{' + W + '}gridSpan')
            colspan = int(span.get('{' + W + '}val')) if span is not None else 1
            vm = tc.find('{' + W + '}tcPr/{' + W + '}vMerge')
            merge = vm.get('{' + W + '}val', 'continue') if vm is not None else None
            paragraphs = [text(p) for p in tc.findall('{' + W + '}p')]
            nested=[word_table(t) for t in tc.findall('{'+W+'}tbl')]
            row.append({'col': col, 'colspan': colspan, 'rowspan': 1, 'merge': merge, 'text': '\n'.join(paragraphs),'nested':nested})
            col += colspan
        rows.append(row)
    active = {}
    for row in rows:
        for c in row:
            if c['merge'] == 'continue':
                if c['col'] in active:
                    active[c['col']]['rowspan'] += 1
                    if c['text'].strip():
                        active[c['col']]['text'] += '\n' + c['text']
                    active[c['col']]['nested'].extend(c['nested'])
                    c['skip'] = True
                else:
                    raise ValueError('Unresolved Word table vertical merge')
            elif c['merge'] == 'restart':
                active[c['col']] = c
            else:
                active.pop(c['col'], None)
    import html
    chunks = ['<table>']
    for row in rows:
        chunks.append('<tr>')
        for c in row:
            if c.get('skip'):
                continue
            attrs = (f' colspan="{c["colspan"]}"' if c['colspan']>1 else '') + (f' rowspan="{c["rowspan"]}"' if c['rowspan']>1 else '')
            chunks.append('<td' + attrs + '>' + html.escape(c['text']).replace('\n','<br>') + ''.join(c['nested']) + '</td>')
        chunks.append('</tr>')
    chunks.append('</table>')
    return ''.join(chunks)

def paragraph_images(node):
    found = []
    for x in node.iter():
        if local(x.tag) in ('blip', 'imagedata'):
            rid = x.get('{' + R + '}embed') or x.get('{' + R + '}id')
            if rid:
                found.append(rid)
    return found

def office_image(writer, z, member, item, base, locator):
    if (writer.case == 'C032' and item['path'] == 'supplements/Supplementary_file_1.docx'
            and member == 'word/media/image3.emf'):
        writer.exceptions.append({
            'source': item['path'], 'source_member': member,
            'source_member_sha256': hashlib.sha256(z.read(member)).hexdigest(),
            'action': 'source_member_omitted_task_scope',
            'reason': 'Outside the task scope', 'source_kind': 'user',
            'authorization': 'Omit this out-of-scope EMF from the derived files. Retain the other text, tables and required images.',
            'locator': locator,
        })
        return []
    with tempfile.TemporaryDirectory(prefix='refine-office-') as temp:
        path = Path(temp) / Path(member).name
        path.write_bytes(z.read(member))
        if path.suffix.lower() in ('.wmf', '.emf'):
            recovered=emfplus_bitmap(path.read_bytes())
            if recovered is not None:
                bitmap,identity=recovered
                try:
                    return writer.picture(bitmap,base,item,{**locator,'office_member':member,'emfplus_bitmap':identity})
                finally:
                    bitmap.close()
            from .office import office_convert
            path = office_convert(path, Path(temp) / 'converted', 'png', context().office_bin)
            with Image.open(path) as im:
                if im.convert('RGB').getextrema() == ((255,255),(255,255),(255,255)):
                    raise ValueError('Vector image conversion is blank: ' + member)
        return writer.image_file(path, base, item, {**locator, 'office_member': member})

def emfplus_bitmap(blob):
    """Recover a sole, untransformed native bitmap; never approximate EMF+ vectors."""
    pos=0;records=[]
    while pos+8<=len(blob):
        kind,size=struct.unpack_from('<II',blob,pos)
        if size<8:return None
        if kind==70:
            comment=blob[pos+12:pos+size]
            if comment[:4]==b'EMF+':
                at=4
                while at+12<=len(comment):
                    typ,flags,record_size,data_size=struct.unpack_from('<HHII',comment,at)
                    if record_size<12:return None
                    records.append((typ,flags,comment[at+12:at+12+data_size]));at+=record_size
        pos+=size
    allowed={0x4001,0x4002,0x4008,0x4009,0x401a,0x4023,0x4030}
    if not records or any(t not in allowed for t,_,_ in records):return None
    objects=[(f,d) for t,f,d in records if t==0x4008 and ((f>>8)&0x7f)==5]
    drawings=[(f,d) for t,f,d in records if t==0x401a]
    if len(objects)!=1 or len(drawings)!=1:return None
    flags,data=objects[0]
    if flags&0x8000 or len(data)<28:return None
    version,image_type,width,height,stride,pixel_format,bitmap_type=struct.unpack_from('<IIiiiII',data)
    if image_type!=1 or bitmap_type!=0 or width<=0 or height<=0 or stride!=width*4:return None
    if pixel_format not in (0xE200B,0x26200A):return None
    draw_flags,draw=drawings[0]
    if (draw_flags&0xff)!=(flags&0xff) or len(draw)!=40:return None
    attrs,unit,x,y,w,h,dx,dy,dw,dh=struct.unpack('<IIffffffff',draw)
    if unit!=2 or (x,y,w,h,dx,dy,dw,dh)!=(0,0,float(width),float(height),0,0,float(width),float(height)):return None
    pixels=data[28:]
    if len(pixels)!=stride*height:return None
    import numpy as np
    a=np.frombuffer(pixels,dtype=np.uint8).reshape(height,width,4)
    rgb=a[:,:,:3][:,:,::-1].astype(np.uint16)
    alpha=a[:,:,3].astype(np.uint16)
    if pixel_format==0xE200B:
        rgb=np.minimum(rgb+255-alpha[:,:,None],255)
    else:
        rgb=(rgb*alpha[:,:,None]+255*(255-alpha[:,:,None])+127)//255
    im=Image.fromarray(rgb.astype(np.uint8),'RGB')
    return im,{'format':hex(pixel_format),'width':width,'height':height,'stride':stride,
               'native_pixel_bytes_sha256':hashlib.sha256(pixels).hexdigest(),
               'sole_draw_image_full_rect':True,'alpha_values':np.unique(alpha).tolist()}

def word(writer, item):
    base = writer.folder(item)
    pieces = [f'# {Path(item["path"]).name}', '']
    keep_media = set()
    locations = []
    source = writer.source_dir / item['path']
    with zipfile.ZipFile(source) as z:
        if any('/embeddings/' in n and not n.endswith('/') for n in z.namelist()):
            raise ValueError('Office embedded binary object needs source fallback')
        parts = ['word/document.xml'] + sorted(n for n in z.namelist() if re.fullmatch(r'word/(?:footnotes|endnotes|comments|header\d+|footer\d+)\.xml', n))
        for part in parts:
            tree = ET.fromstring(z.read(part))
            if writer.case == 'C032':
                # Word field instructions are hidden control text; displayed
                # citation results and the visible reference list remain intact.
                codes = tree.findall('.//{' + W + '}instrText')
                for code in codes:
                    code.getparent().remove(code)
                if codes:
                    writer.transforms.append({'source':item['path'], 'source_sha256':item['sha256'],
                                              'kind':'hidden_word_field_instructions_omitted',
                                              'output':(base/'content.md').as_posix(),
                                              'locator':{'part':part,'field_instruction_runs':len(codes),
                                                         'visible_field_results_retained':True}})
            body = tree.find('{' + W + '}body') if part == 'word/document.xml' else tree
            relationships = rels(z, part)
            pieces += ['## ' + part, '']
            section = None
            for i, node in enumerate(body):
                k = local(node.tag)
                if k not in ('p', 'tbl', 'footnote', 'endnote','comment'):
                    continue
                val = text(node).strip()
                keep = True
                if part == 'word/document.xml':
                    if writer.case == 'B042':
                        m = re.match(r'Supplement(?:al|ary) Figure\s+(\d+)', val, re.I)
                        if m:section = int(m.group(1))
                        keep = k == 'p' and section in (3,4,5,13) and bool(val)
                    elif writer.case == 'C037':
                        keep = bool(re.search(r'(?:Fig(?:ure)?\.?\s*S?1|AUC|concentration|pharmacokinetic)', val, re.I)) or bool(paragraph_images(node))
                        # Keep both linked source images until PK/CONSORT image identity has been adjudicated.
                    elif writer.case == 'C042':
                        if re.match(r'Table S\d+:',val):
                            section = re.match(r'Table (S\d+)',val).group(1)
                        keep = section == 'S2'
                    elif writer.case == 'C049':
                        if val in ('Questionnaire battery','Statistical analysis approach','Secondary outcomes','Depression','Anxiety','Sleepiness','Fatigue','Maladaptive beliefs about sleep','References'):
                            section=val
                        keep = section in ('Questionnaire battery','Statistical analysis approach','Depression','Anxiety')
                        if section in ('Depression','Anxiety') and val != section:
                            keep = ('group by time' in val.lower() or 'between-group' in val.lower() or 'compared to the control' in val.lower()) and not re.search(r'(?:16-weeks|24-weeks)',val)
                if not keep:
                    continue
                locator = {'part':part, 'block':i, 'kind':k}
                if k == 'tbl':
                    pieces += [word_table(node), '']
                elif val:
                    if k in ('footnote','endnote','comment'):
                        val='['+k+':'+node.get('{'+W+'}id','')+'] '+val
                    pieces += [val, '']
                locations.append(locator)
                for rid in paragraph_images(node):
                    if rid not in relationships or relationships[rid].get('mode') == 'External':
                        continue
                    member = relationships[rid]['target']
                    if member in keep_media:
                        continue
                    keep_media.add(member)
                    outputs = office_image(writer,z,member,item,base/('asset-'+slug(Path(member).stem)),locator)
                    pieces.extend(image_reference(out, base/'content.md') for out in outputs)
                    pieces.append('')
        # Floating images can be attached outside paragraphs; preserve all for non-partial files.
        if writer.case not in ('B042','C042','C049'):
            for member in z.namelist():
                if member.startswith('word/media/') and not member.endswith('/') and member not in keep_media:
                    outputs=office_image(writer,z,member,item,base/('asset-'+slug(Path(member).stem)),{'part':'word/media','floating':True})
                    pieces.extend(image_reference(out, base/'content.md') for out in outputs)
        if any(local(n.tag) in ('oMath','oMathPara') for n in ET.fromstring(z.read('word/document.xml')).iter()):
            writer.exceptions.append({'source':item['path'],'action':'math_markup_transcribed','reason':'OMML fractions, exponents and subscripts preserved in linear notation; original remains in source archive.'})
    writer.text(base/'content.md','\n'.join(pieces),item,{'blocks':locations},kind='office_text_tables')

def powerpoint(writer,item):
    base=writer.folder(item);pieces=[f'# {Path(item["path"]).name}','']
    with zipfile.ZipFile(writer.source_dir/item['path']) as z:
        if any('/embeddings/' in n and not n.endswith('/') for n in z.namelist()):
            raise ValueError('Embedded PowerPoint object needs source fallback')
        members=sorted((n for n in z.namelist() if re.fullmatch(r'ppt/slides/slide\d+\.xml',n)),key=lambda n:int(re.search(r'slide(\d+)',n).group(1)))
        seen=set()
        for part in members:
            tree=ET.fromstring(z.read(part));relationships=rels(z,part)
            pieces+=['## '+part,'']
            for p in tree.iter():
                if local(p.tag)=='p':
                    val=text(p).strip()
                    if val:pieces+=[val,'']
            for rid in paragraph_images(tree):
                if rid not in relationships or relationships[rid].get('mode')=='External':continue
                member=relationships[rid]['target']
                if member in seen:continue
                seen.add(member)
                outputs=office_image(writer,z,member,item,base/('asset-'+slug(Path(member).stem)),{'slide':part})
                pieces.extend(image_reference(out, base/'content.md') for out in outputs)
                pieces.append('')
            notes_name=part.replace('slides/slide','notesSlides/notesSlide')
            if notes_name in z.namelist():
                notes_tree=ET.fromstring(z.read(notes_name))
                notes=[text(p).strip() for p in notes_tree.iter() if local(p.tag)=='p' and text(p).strip()]
                if notes:pieces+=['Notes: '+'\n'.join(notes),'']
        for member in z.namelist():
            if member.startswith('ppt/media/') and not member.endswith('/') and member not in seen:
                outputs=office_image(writer,z,member,item,base/('asset-'+slug(Path(member).stem)),{'part':'ppt/media','unlinked':True})
                pieces.extend(image_reference(out, base/'content.md') for out in outputs)
    writer.text(base/'content.md','\n'.join(pieces),item,{'slides':members},kind='office_text_images')
