"""Read source images and render selected PDF regions."""
from contextlib import closing
from functools import lru_cache
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

from PIL import Image
import pypdfium2

@lru_cache(maxsize=3)
def raw_bitmap(path, member):
    if member is None:
        return Path(path).read_bytes()
    with ZipFile(path) as archive:
        return archive.read(member)

def normalize(im):
    if im.mode == 'P' or 'A' in im.getbands():
        rgba = im.convert('RGBA')
        with Image.new('RGBA', rgba.size, 'white') as background:
            background.alpha_composite(rgba)
            return background.convert('RGB')
    return im.convert('RGB')

def source_image(stack, path, record):
    if 'page' not in record:
        image=stack.enter_context(Image.open(BytesIO(raw_bitmap(path,record.get('office_member')))))
        image.seek(record.get('frame',0))
        return normalize(image)
    original=stack.enter_context(pypdfium2.PdfDocument(path))
    doc=original
    if record.get('attachment'):
        names={doc.get_attachment(i).get_name():i for i in range(doc.count_attachments())}
        attachment=doc.get_attachment(names[record['attachment']])
        doc=stack.enter_context(pypdfium2.PdfDocument(attachment.get_data()))
    doc.init_forms()
    page=stack.enter_context(closing(doc[record["page"]-1]))
    x0,top,x1,bottom=record['crop_pdf_points_top_left']
    width,height=record['page_size_points']
    crop=x0,max(0,height-bottom),max(0,width-x1),top
    bitmap=stack.enter_context(closing(page.render(
        scale=record['render_scale'],crop=crop,fill_color=(255,255,255,255),
        draw_annots=True,may_draw_forms=True,limit_image_cache=True)))
    image=stack.enter_context(bitmap.to_pil())
    return normalize(image)
