"""Build study pages and checklists from the local task definitions and source catalogue."""
import argparse
import csv
from study_guide import rows_for, csvfile, guide as make_guide
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = Path('src/biotracebench/review_configs/schemas')
DOMAINS = {
    'basic': ('Basic research', 'basic-research', 'BASIC_RESEARCH.md'),
    'clinical': ('Clinical research', 'clinical-trials', 'CLINICAL_TRIALS.md'),
}


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def case_files(study, sources):
    case, domain, title, doi, schema = (study[key] for key in
                                         ('case', 'domain', 'title', 'doi', 'schema'))
    label, current, guide = DOMAINS[domain]
    folder = Path('data')/case
    reference = Path('reference')/current/f'{case}.json'
    task = read_json(ROOT/folder/'task.json')
    inputs = read_json(ROOT/folder/'inputs.json')
    for meta in (task, inputs['case']):
        if (meta['case_id'], meta['doi'], meta['pipeline']) != (case, doi, current):
            raise ValueError(f'Study metadata mismatch: {case}')
    if task['domain'] != domain or schema != current+'.schema.json' or not read_json(ROOT/reference):
        raise ValueError(f'Invalid study definition: {case}')
    for key in ('prompt','complete_prompt','materials_manifest','schema','field_dictionary'):
        if not (ROOT/folder/task[key]).is_file():
            raise ValueError(f'Missing {key} for {case}')
    if not (ROOT/folder/inputs['source_license']).is_file():
        raise ValueError(f'Missing source terms for {case}')
    result = {}
    acquisition = rows_for(case, domain, inputs, sources)
    notes = read_json(ROOT/"scripts/export_notes.json")
    result[folder/"MATERIALS.md"] = make_guide(case, domain, inputs, acquisition, notes)
    result[folder/"materials.csv"] = csvfile(acquisition)
    for source in inputs['files']:
        path = Path(source['path'])
        if path.is_absolute() or '..' in path.parts:
            raise ValueError(f'Invalid source path: {path}')
        key = f'materials/{domain}/{case}/{path}'
        entry = sources[key]
        if entry['sha256'] != source['sha256'] or entry['bytes'] != source['bytes']:
            raise ValueError(f'Source manifest differs from the catalogue: {key}')
    lines = [
        f'# {case}',
        '',
        title,
        '',
        f'[{label}](../../docs/{guide}) · [Study DOI](https://doi.org/{doi}) · '
        f'[Target schema]({task["schema"]}) · [Dataset guide](../../docs/DATASET.md)',
        '',
        '## Task files',
        '',
        '| File | Purpose |',
        '| --- | --- |',
        '| [Query](query.md) | Study instructions and scope |',
        '| [Generation prompt](generation-prompt.md) | Full instructions and schema for the model |',
        '| [Task definition](task.json) | Structured case information |',
        f'| [Input manifest](inputs.json) | File paths and source information for {len(inputs["files"])} inputs |',
        '| [Source licenses](LICENSES.txt) | Terms for the study sources |',
        f'| [Reference database](../../{reference.as_posix()}) | Final reference for scoring |',
        '',
        '[**Collect and prepare the files**](MATERIALS.md) · [Download checklist (CSV)](materials.csv)',
        '',
    ]
    lines.extend(['[All cases](../README.md) · [Evaluation guide](../../docs/EVALUATION.md)', ''])
    result[folder/'README.md'] = '\n'.join(lines).encode()
    return result


def dataset():
    with (ROOT/'data/studies.csv').open(encoding='utf-8-sig', newline='') as stream:
        studies = list(csv.DictReader(stream))
    cases = {row['case'] for row in studies}
    if cases != {f'{prefix}{i:03d}' for prefix in 'BC' for i in range(1,51)}:
        raise ValueError('Missing study ID')
    rows = read_json(ROOT/'data/source-catalog.json')
    sources = {row['path']:row for row in rows}
    if len(sources) != len(rows):
        raise ValueError('Duplicate source paths')
    result = {}
    lines = [
        '# Study index',
        '',
        'Browse 100 studies. Each case directory contains its instructions, full prompt, '
        'input manifest, and link to its curated reference database.',
        '',
        '[Dataset guide](../docs/DATASET.md) · [Study files](../docs/TASK_MATERIALS.md) · '
        '[All 2,028 file paths](materials.csv) · [Study list CSV](studies.csv) · [Source catalogue](source-catalog.json)',
        '',
        '[Basic research](#basic-research) · [Clinical research](#clinical-research)',
    ]
    for domain, (label, _, _) in DOMAINS.items():
        lines.extend(['', f'## {label}', '', '| Case | Study |', '| --- | --- |'])
        section = sorted((row for row in studies if row['domain'] == domain),
                         key=lambda row: row['case'])
        if len(section) != 50:
            raise ValueError(f'Expected 50 {domain} cases')
        for study in section:
            case = study['case']
            title = study['title'].replace('|', r'\|')
            lines.append(f'| [{case}]({case}/README.md) | {title} |')
            if not (ROOT/SCHEMAS/study['schema']).is_file():
                raise ValueError(f"Missing repository schema: {study['schema']}")
            result.update(case_files(study, sources))
    combined = []
    for case in sorted(cases):
        content = result[Path('data')/case/'materials.csv'].decode('utf-8-sig')
        combined.extend(csv.DictReader(content.splitlines()))
    if {f"materials/{r['domain']}/{r['case']}/{r['target_path']}" for r in combined} != sources.keys() or len(combined) != len(sources):
        raise ValueError("Duplicate, missing or unlisted materials")
    result[Path('data/materials.csv')] = csvfile(combined)
    result[Path('data/README.md')] = ('\n'.join(lines)+'\n').encode()
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Compare with repository files')
    args = parser.parse_args()
    result = dataset()
    for path, content in result.items():
        destination = ROOT/path
        if args.check:
            if not destination.is_file() or destination.read_bytes() != content:
                parser.error(f'Outdated or missing dataset file: {path}')
        else:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(content)
    print(len(result), 'index and checklist files', 'verified.' if args.check else 'generated.')


if __name__ == '__main__':
    main()
