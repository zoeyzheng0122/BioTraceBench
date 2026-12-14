"""Check the input instructions without any external source downloads."""
from pathlib import Path
from tempfile import TemporaryDirectory
import csv
import json
import sys
import unittest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from prepare_study import child, reviewer_files, validate


class TestMaterials(unittest.TestCase):
    def test_inventory(self):
        with (ROOT/'data/materials.csv').open(encoding='utf-8-sig',newline='') as f:
            items=list(csv.DictReader(f))
        self.assertEqual(len(items),2028)
        cases=sorted({r['case'] for r in items})
        self.assertEqual(len(cases),100)
        self.assertEqual({r['supply'] for r in items}, {'user'})
        for case in cases:
            folder=ROOT/'data'/case
            with (folder/'materials.csv').open(encoding='utf-8-sig',newline='') as f:
                local=list(csv.DictReader(f))
            self.assertEqual(local,[r for r in items if r['case']==case])
            guide=(folder/'MATERIALS.md').read_text(encoding='utf-8')
            manifest=json.loads((folder/'inputs.json').read_bytes())
            self.assertEqual([r['target_path'] for r in local],[r['path'] for r in manifest['files']])
            for r in local:
                self.assertIn(r['target_path'],guide)
                self.assertIn(r['source_path'],guide)
                self.assertTrue(r['source_url'].startswith(('https://','http://')))
                for k in ('source_path','target_path'):
                    self.assertFalse(Path(r[k]).is_absolute() or '..' in Path(r[k]).parts)

    def test_reviewer_workspace(self):
        for case, domain, pipeline in [('B008','basic','basic-research'), ('C002','clinical','clinical-trials')]:
            with TemporaryDirectory() as tmp:
                output = Path(tmp)
                reviewer_files(output, case, domain, pipeline)
                self.assertEqual((output/f'evaluation/projection/references/{case}.json').read_bytes(),
                                 (ROOT/f'reference/{pipeline}/{case}.json').read_bytes())
                task = json.loads((output/f'benchmark/tasks/{domain}/{case}/task.json').read_bytes())
                self.assertEqual(task['case_id'], case)
                paths = json.loads((output/'manifest.json').read_bytes())['paths']
                self.assertTrue((output/paths['annotations']).is_file())

    def test_article_identity_and_format(self):
        item={'path':'sources/article.xml','role':'main'}
        study={'doi':'10.1234/one'}
        def article(doi):
            return f'<article><article-id pub-id-type="doi">{doi}</article-id><body>new text</body></article>'.encode()
        validate(article(study['doi']),item,study)
        for data in (b'',b'<html>Error</html>',article('10.1234/other')):
            with self.assertRaises(ValueError):
                validate(data,item,study)

    def test_registry(self):
        item={'path':'records/ClinicalTrials-NCT05193578.json','role':'related_report'}
        validate(b'{"nctId":"NCT05193578","timestamp":"new"}',item,{})
        for data in (b'{}',b'{"nctId":"NCT00000000"}',b'invalid'):
            with self.assertRaises(ValueError):
                validate(data,item,{})

    def test_relative_paths(self):
        with TemporaryDirectory() as folder:
            with self.assertRaises(ValueError):
                child(Path(folder),'../unrelated')
