"""Build a run-local model workspace and reviewer directory from user-supplied files."""
from collections import defaultdict
from contextlib import ExitStack
import argparse
import csv
import hashlib
from io import BytesIO
import json
from pathlib import Path
import re
import shutil
import sys
from tempfile import TemporaryDirectory
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


def load(path):
    return json.loads(path.read_bytes())


def dump(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')


def child(base, name):
    p = (base / name).resolve()
    if not p.is_relative_to(base.resolve()):
        raise ValueError(f'path outside the study folder: {name}')
    return p


def validate(data, item, study):
    """Check structure and study identifiers without imposing historical file hashes."""
    name = item['path']
    suffix = Path(name).suffix.lower()
    if not data:
        raise ValueError('empty file')
    if suffix in ('.png', '.jpg'):
        from PIL import Image
        with Image.open(BytesIO(data)) as img:
            if img.format != {'.jpg':'JPEG', '.png':'PNG'}[suffix]:
                raise ValueError('wrong image format')
            img.verify()
        return
    text = data.decode('utf-8-sig')
    if not text.strip():
        raise ValueError('blank file')
    if suffix != '.html' and re.match(r'\s*(?:<!doctype html|<html\b)',text,re.I):
        raise ValueError('received an HTML page instead of the requested record')
    if suffix == '.xml':
        tree = ET.fromstring(data)
        if item['role'] in ('main','main_alternate'):
            ids={''.join(node.itertext()).strip().lower() for node in tree.iter()
                 if node.tag.split('}')[-1]=='article-id' and node.get('pub-id-type')=='doi'}
            if ids and study['doi'].lower() not in ids:
                raise ValueError('article DOI differs from '+study['doi'])
            if not any(x.tag.split('}')[-1]=='body' for x in tree.iter()):
                raise ValueError('expected full article XML including the body')
    elif suffix == '.json':
        if not isinstance(json.loads(text), (list,dict)):
            raise ValueError('expected a JSON record or collection')
    elif suffix in {'.csv','.tsv'}:
        first = next(csv.reader(text.splitlines(),delimiter=',' if suffix=='.csv' else '\t'))
        if not first or not any(first):
            raise ValueError('missing table header')
    elif suffix=='.html' and '<' not in text:
        raise ValueError('expected HTML')
    if item['role'].startswith('main') and study['doi'].lower() not in text.lower():
        raise ValueError('missing study DOI '+study['doi'])
    trial=re.search(r'NCT[0-9]{8}',name,re.I)
    if trial and trial[0].upper() not in text.upper():
        raise ValueError('expected registry identifier '+trial[0])


def captions(parent):
    root = ET.parse(parent)
    entries = []
    for figure in root.findall('.//fig'):
        label = figure.find('label')
        cap = figure.find('caption')
        if cap is not None and figure.get('id'):
            text = list(label.itertext()) if label is not None else []
            text.extend(cap.itertext())
            entries.append(figure.get('id')+'\n'+' '.join(' '.join(text).split()))
    return ('\n\n'.join(entries)+'\n').encode('utf-8')


def derived(entry, path, action):
    """Build a model input from the listed source file."""
    if action == 'captions':
        return captions(path)
    prov=entry['provenance'][0]
    if action == 'image':
        from PIL import Image
        from source_recipes.images import source_image
        loc=prov['locator']
        with ExitStack() as stack:
            image=stack.enter_context(source_image(stack,path,loc))
            old=tuple(loc['original_bitmap_size'])
            ratio=loc['resize_scale']
            if tuple(loc['tile_grid']) != (1,1) and image.size != old:
                raise ValueError('tile layout changed. Supply the individual target images.')
            if ratio != 1:
                image=image.resize(tuple(max(1,round(d*ratio)) for d in image.size),Image.Resampling.LANCZOS)
            if tuple(loc['tile_grid']) != (1,1):
                image=image.crop(loc['bitmap_crop'])
            out=BytesIO()
            image.save(out,format='PNG' if entry['path'].endswith('.png') else 'JPEG')
            return out.getvalue()
    if prov['method']=='worksheet_tsv':
        from source_recipes.worksheets import rebuild
        return rebuild(path,prov['locator'])
    from source_recipes.documents import converted
    domain,case=entry['path'].split('/')[1:3]
    native=prov['method']=='complete_native_visual_PDF_fallback'
    results=converted(domain,case,path,Path(prov['input_file']),hashlib.sha256(path.read_bytes()).hexdigest(),native)
    target=entry['path'].split('/',3)[3]
    if target not in results:
        raise ValueError('document layout differs. Provide the prepared target shown in the study guide.')
    return results[target]


def reviewer_files(reviewer, case, domain, pipeline):
    dump(reviewer/'manifest.json', {
        'format': 'biotracebench-submission-1',
        'paths': {'published': 'evaluation', 'materials': 'benchmark',
                  'annotations': 'evaluation/information-states.json'},
    })
    evaluation = reviewer/'evaluation'
    references = evaluation/'projection/references'
    references.mkdir(parents=True)
    for name in ('source-dispositions.json', 'source-evidence.csv', 'information-states.json', 'reference-content-digests.json'):
        shutil.copyfile(ROOT/'reference'/name, evaluation/name)
    shutil.copyfile(ROOT/'reference'/pipeline/(case+'.json'), references/(case+'.json'))
    task = reviewer/'benchmark/tasks'/domain/case
    task.mkdir(parents=True)
    shutil.copyfile(ROOT/'data'/case/'task.json', task/'task.json')


def prepare(case, folder, out, check=False):
    if not re.fullmatch('[BC][0-9]{3}',case):
        raise ValueError('use a study ID such as B008')
    domain='basic' if case[0]=='B' else 'clinical'
    rel=f'{domain}/{case}'
    manifest=load(ROOT/'data'/case/'inputs.json')
    pipeline='basic-research' if domain=='basic' else 'clinical-trials'
    if manifest['case']['case_id']!=case:
        raise ValueError('manifest study ID differs')
    if not check and (out.is_relative_to(folder) or out.exists()):
        raise ValueError('choose a new output directory outside the input folder')
    with (ROOT/f'data/{case}/materials.csv').open(encoding='utf-8-sig',newline='') as f:
        steps={v['target_path']:v for v in csv.DictReader(f)}
    entries={r['path'].split('/',3)[3]:r for r in load(ROOT/'data/source-catalog.json') if r['case']==case}
    if set(steps)!=set(entries) or set(steps)!={item['path'] for item in manifest['files']}:
        raise ValueError('checklist and source catalogue do not match')
    if not check:
        out.parent.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=None if check else out.parent) as tmp:
        work=Path(tmp)
        agent=work/'agent'
        reviewer=work/'reviewer'
        files=agent/'inputs'
        errors=defaultdict(list)
        changes=[]
        for item in manifest['files']:
            name=item['path']
            step=steps[name]
            src=child(folder,name)
            try:
                if src.is_file():
                    raw=src.read_bytes()
                else:
                    original=child(folder,step['source_path'])
                    if not original.is_file() or step['action']=='file':
                        errors['missing '+step['source_path']].append(name)
                        continue
                    raw=derived(entries[name],original,step['action'])
                validate(raw,item,manifest['case'])
                identity=hashlib.sha256(raw).hexdigest()
                if identity!=item['sha256']:
                    changes.append(name)
                item.update(bytes=len(raw),sha256=identity)
                if not check:
                    dest=child(files,name)
                    dest.parent.mkdir(parents=True,exist_ok=True)
                    dest.write_bytes(raw)
            except Exception as exc:
                errors[f'{type(exc).__name__}: {exc}'].append(name)
        if errors:
            for message,names in errors.items():
                print(f'{message} -> {", ".join(names)}',file=sys.stderr)
            raise ValueError(f'{case}: {sum(map(len,errors.values()))} files need attention. See data/{case}/MATERIALS.md')
        if not check:
            reviewer_files(reviewer, case, domain, pipeline)
            dump(reviewer/f'benchmark/metadata/manifests/{rel}.json',manifest)
            shutil.copytree(files,reviewer/f'benchmark/materials/{rel}')
            shutil.copyfile(ROOT/f'data/{case}/generation-prompt.md',agent/'generation-prompt.md')
            shutil.copyfile(ROOT/f'src/biotracebench/review_configs/schemas/{pipeline}.schema.json',
                            agent/f'{pipeline}.schema.json')
            shared=ROOT/'data/shared'
            shutil.copytree(shared,agent/'shared')
            prompt=agent/'generation-prompt.md'
            prompt.write_text(prompt.read_text(encoding='utf-8').replace('](../shared/','](shared/'),encoding='utf-8')
            dump(work/'import.json',dict(case=case,mode='new submission',files=len(steps),
                                        changed_from_recorded_inputs=changes))
            if out.exists():
                raise ValueError('output directory exists')
            work.rename(out)
    print(f'{case}: {len(steps)}/{len(steps)} files ready')
    if changes:
        print(f'{len(changes)} file(s) differ from the input manifest. Confirm that the reference still applies to your evidence.')
    if not check:
        print('Give the model only',out/'agent')


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--case',required=True)
    ap.add_argument('--input',type=Path,required=True)
    ap.add_argument('--out',type=Path)
    ap.add_argument('--check',action='store_true',help='Validate without creating a workspace')
    args=ap.parse_args()
    if not args.check and not args.out:
        ap.error('supply --out or --check')
    try:
        prepare(args.case,args.input.resolve(),
                args.out.resolve() if args.out else None,args.check)
    except (OSError,ValueError,KeyError) as exc:
        ap.error(str(exc))


if __name__=='__main__':
    main()
