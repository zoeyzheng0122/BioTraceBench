"""Extract recorded XLSX row and column ranges as UTF-8 TSV."""
import csv
from io import StringIO
import posixpath
import xml.etree.ElementTree as ET
from zipfile import ZipFile

ns={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
relkey='{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id'

def rebuild(path, locator):
    name=locator['worksheet']
    ordered_rows=locator['source_rows']
    cols=locator['source_columns']
    selected={f'{col}{row}' for col in cols for row in ordered_rows}
    with ZipFile(path) as archive:
        links={v.get('Id'):v.get('Target') for v in ET.fromstring(archive.read('xl/_rels/workbook.xml.rels'))}
        workbook=ET.fromstring(archive.read('xl/workbook.xml'))
        sheet=next(node for node in workbook.findall('s:sheets/s:sheet',ns) if node.get('name')==name)
        target=links[sheet.get(relkey)]
        key=target.lstrip('/') if target.startswith('/') else posixpath.normpath(posixpath.join('xl',target))
        shared=[]
        if 'xl/sharedStrings.xml' in archive.namelist():
            shared=[''.join(n.text or '' for n in node.findall('.//s:t',ns))
                    for node in ET.fromstring(archive.read('xl/sharedStrings.xml'))]
        values={}
        with archive.open(key) as handle:
            for event,row in ET.iterparse(handle,events=('end',)):
                if row.tag!='{'+ns['s']+'}row':
                    continue
                for c in row:
                    coord=c.get('r')
                    if coord not in selected:
                        continue
                    value=c.findtext('s:v','',ns)
                    if c.get('t')=='s' and value:
                        value=shared[int(value)]
                    elif c.get('t')=='inlineStr':
                        value=''.join(n.text or '' for n in c.findall('.//s:t',ns))
                    values[coord]=value
                row.clear()
    output=StringIO(newline='')
    writer=csv.writer(output,delimiter='\t',lineterminator='\n')
    writer.writerow(['SourceRow',*cols])
    for row in ordered_rows:
        writer.writerow([row,*(values.get(col+str(row),'') for col in cols)])
    return output.getvalue().encode('utf-8')

