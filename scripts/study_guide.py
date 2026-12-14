"""Generate human and machine-readable acquisition instructions from the same catalogue."""
import csv
import io
import re
from collections import defaultdict
from pathlib import PurePosixPath as P
from urllib.parse import quote

SPECIAL = {
    'B023': 'https://www.ebi.ac.uk/pride/archive/projects/PXD064569',
    'B033': 'https://www.ncbi.nlm.nih.gov/sra/?term=SRP497138',
    'B041': 'https://doi.org/10.6084/m9.figshare.32051796',
    'B044': 'https://www.ebi.ac.uk/ena/browser/view/PRJNA1309769',
    'B045': 'https://www.ebi.ac.uk/ena/browser/view/PRJNA1187529',
    'B046': 'https://doi.org/10.6084/m9.figshare.27753327',
    'B047': 'https://doi.org/10.5061/dryad.xksn02vw6',
    'C009': 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12044543/',
}
FIGSHARE = {
    'Supplementary_appendix_TIRTLE_diabetes_care.pdf': '59090435',
    'TIRTLE_protocol_supplement.pdf': '59090438',
    'Supplementary_-_Diabetes_Care_21.08.25.pdf': '61754779',
}
def local_path(row):
    return row['path'].split('/',3)[3]


def recipe(row):
    final = local_path(row)
    if row['role']=='figure_captions':
        return 'sources/article.xml', 'captions'
    source = row['provenance'][0]['input_file']
    ext = P(source).suffix.lower()
    if ext in {'.pdf','.xlsx','.pptx','.docx'}:
        return 'raw/'+source, 'convert'
    if row['role']=='asset' and (source!=final or ext!=P(final).suffix.lower()):
        return 'raw/'+source, 'image'
    return final, 'file'


def manual_link(row,filename):
    pxd=re.search(r'PXD\d+',filename)
    if pxd:
        return 'https://www.ebi.ac.uk/pride/archive/projects/'+pxd[0]
    if filename.startswith('raw/supplements/'):
        return 'https://doi.org/'+row['doi']
    return SPECIAL.get(row['case'],'https://doi.org/'+row['doi'])


def link(row,source,method):
    filename=P(source).name
    route=row['retrieval']
    url=route.get('url') or next(iter(row['source_urls']),None)
    if method=='captions':
        return '', 'Extract labels and captions from the article XML.'
    if filename in FIGSHARE:
        return 'https://ndownloader.figshare.com/files/'+FIGSHARE[filename], 'Download this PDF from Figshare.'
    if row['case'] in {'C012','C015'} and row['role'] in {'main','asset'} and '/supplements/' not in row['path']:
        return 'https://doi.org/'+row['doi'], 'Obtain the authorized article file or figure from the publisher.'
    if not url:
        url=manual_link(row,source)
        if method=='convert':
            return url,'Select the named attachment on the article page.'
        if filename.endswith('.converted.xml'):
            return url,'Save the article as JATS XML, or export the XML from an authorized article service.'
        return url,'Manual export. Use the source metadata and the format notes below.'
    if route.get('member'):
        return url,'Extract '+route['member']+' from the archive.'
    if 'supplementaryFiles' in url or url.split('?')[0].lower().endswith(('.zip','.tar.gz','.tgz')):
        return url,'Extract the named file from the archive.'
    if row['role']=='main':
        return url,'Save the full JATS XML. Check the DOI and article body.'
    if row['role'] in {'related_report','design_metadata','audit_original'}:
        return url,'Export the indicated record or selected fields in the target format.'
    return url,'Save the named file.'


def rows_for(case,domain,inputs,catalog):
    output=[]
    for item in inputs['files']:
        row=catalog[f"materials/{domain}/{case}/{item['path']}"]
        source,action=recipe(row)
        url,instruction=link(row,source,action)
        if action=='captions':
            url='https://doi.org/'+row['doi']
        locator=row['provenance'][0].get('locator',{})
        keys=['worksheet','page','office_member','attachment','frame','tile_index']
        selection=', '.join(f'{k}={locator[k]}' for k in keys if locator.get(k) is not None)
        if P(source).name in FIGSHARE:
            status='PDF downloaded and converted'
        elif not row.get('source_urls') or row['retrieval']['kind']=='manual' or case in ('C012','C015') and row['role'] in ('main','asset','figure_captions'):
            status='manual access'
        else:
            status='source listed, live access untested'
        output.append(dict(case=case,domain=domain,doi=row['doi'],required='yes',role=row['role'],
                           supply='user',source_url=url,access_check=status,
                           source_path=source,action=action,how=instruction,selection=selection,
                           target_path=item['path'],format=P(item['path']).suffix.lstrip('.').upper()))
    return output


def csvfile(rows):
    out=io.StringIO(newline='')
    w=csv.DictWriter(out,list(rows[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    return out.getvalue().encode('utf-8-sig')


def md(text):
    return str(text).replace('|','&#124;').replace('\n',' ')


def guide(case,domain,inputs,rows,notes):
    info=inputs['case']
    groups=defaultdict(list)
    for r in rows:
        groups[r['source_path']].append(r)
    base='downloads/'+case
    lines=[f'# {case} · Study materials','',info['title'],'',
           f"[Article](https://doi.org/{info['doi']}) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)",'',
           f"**{len(rows)} required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.",'']
    if case in ('C012','C015'):
        fig='30455297' if case=='C012' else '31298458'
        lines+=['Use article text and figures only under terms covering the planned processing. See the [ADA policy](https://diabetesjournals.org/journals/pages/ai_content_licensing_policy_and_terms). '
                f'The [supplementary files](https://doi.org/10.2337/figshare.{fig}.v1) have separate [CC BY-NC-SA 4.0 terms](https://creativecommons.org/licenses/by-nc-sa/4.0/).','']
    lines+=['## 1. Collect the source files','',
            (f'Create `{base}/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.'),'',
            '| Source | Path within the study folder | Action | Access check | Outputs |','| --- | --- | --- | --- | ---: |']
    for src,items in groups.items():
        row=next((r for r in items if r['action']!='captions'),items[0])
        url=quote(row['source_url'],safe=':/?&%#=+,;~@!-_.')
        lines.append(f"| [Open source]({url}) | `{md(src)}` | {md(row['how'])} | {row['access_check']} | {len(items)} |")
    if case in notes:
        lines+=['','### Export notes','']+['- '+txt for txt in notes[case]]
    lines+=['','## 2. Check the model inputs','',
            'File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.','',
            '| Target file | Format | Preparation |','| --- | --- | --- |']
    for row in rows:
        action={'convert':'Convert '+P(row['source_path']).name,'file':'Direct export','image':'Convert '+P(row['source_path']).name,'captions':'Extract from XML'}[row['action']]
        if row['selection']:action+=' · '+row['selection']
        lines.append(f"| `{md(row['target_path'])}` | {row['format']} | {md(action)} |")
    lines+=['','## 3. Import and run','',
            'From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).','',
            '```sh',f'python scripts/prepare_study.py --case {case} --input {base} --out runs/{case}','```','',
            f"Expect `{case}: {len(rows)}/{len(rows)} files ready`. Give your agent only `runs/{case}/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).",'']
    return '\n'.join(lines).encode()
