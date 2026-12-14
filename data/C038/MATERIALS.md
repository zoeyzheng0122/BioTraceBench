# C038 · Study materials

Efficacy, Safety, and Pharmacokinetics of Upadacitinib Among Patients in East Asia With Moderately to Severely Active Ulcerative Colitis: A Post Hoc Subanalysis of Randomized Phase 3 Studies

[Article](https://doi.org/10.1111/jgh.70634) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**27 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C038/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13534267/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT03653026) | `records/registry-NCT03653026.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT02819635) | `records/ClinicalTrials-NCT02819635.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13534267.1/JGH-41-2709-g001.webp) | `raw/figures/JGH-41-2709-g001.webp` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13534267.1/JGH-41-2709-g002.webp) | `raw/figures/JGH-41-2709-g002.webp` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13534267.1/JGH-41-2709-s001.pdf) | `raw/supplements/JGH-41-2709-s001.pdf` | Save the named file. | source listed, live access untested | 21 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/registry-NCT03653026.json` | JSON | Direct export |
| `records/ClinicalTrials-NCT02819635.json` | JSON | Direct export |
| `figures/JGH-41-2709-g001.png` | PNG | Convert JGH-41-2709-g001.webp · frame=0, tile_index=[0, 0] |
| `figures/JGH-41-2709-g002.png` | PNG | Convert JGH-41-2709-g002.webp · frame=0, tile_index=[0, 0] |
| `figures/captions.txt` | TXT | Extract from XML |
| `supplements/JGH-41-2709-s001__refine/page-0003-region-01.png` | PNG | Convert JGH-41-2709-s001.pdf · page=3, tile_index=[0, 0] |
| `supplements/JGH-41-2709-s001__refine/page-0004-region-01.png` | PNG | Convert JGH-41-2709-s001.pdf · page=4, tile_index=[0, 0] |
| `supplements/JGH-41-2709-s001__refine/page-0005-region-01.png` | PNG | Convert JGH-41-2709-s001.pdf · page=5, tile_index=[0, 0] |
| `supplements/JGH-41-2709-s001__refine/page-0006-region-01.png` | PNG | Convert JGH-41-2709-s001.pdf · page=6, tile_index=[0, 0] |
| `supplements/JGH-41-2709-s001__refine/page-0007-region-01.png` | PNG | Convert JGH-41-2709-s001.pdf · page=7, tile_index=[0, 0] |
| `supplements/JGH-41-2709-s001__refine/page-0008-region-01.png` | PNG | Convert JGH-41-2709-s001.pdf · page=8, tile_index=[0, 0] |
| `supplements/JGH-41-2709-s001__refine/page-0009-region-01.png` | PNG | Convert JGH-41-2709-s001.pdf · page=9, tile_index=[0, 0] |
| `supplements/JGH-41-2709-s001__refine/page-0010-region-01.png` | PNG | Convert JGH-41-2709-s001.pdf · page=10, tile_index=[0, 0] |
| `supplements/JGH-41-2709-s001__refine/page-0011-region-01.png` | PNG | Convert JGH-41-2709-s001.pdf · page=11, tile_index=[0, 0] |
| `supplements/JGH-41-2709-s001__refine/page-0012-region-01.png` | PNG | Convert JGH-41-2709-s001.pdf · page=12, tile_index=[0, 0] |
| `supplements/JGH-41-2709-s001__refine/page-0013-region-01.png` | PNG | Convert JGH-41-2709-s001.pdf · page=13, tile_index=[0, 0] |
| `supplements/JGH-41-2709-s001__refine/page-0014-region-01.png` | PNG | Convert JGH-41-2709-s001.pdf · page=14, tile_index=[0, 0] |
| `supplements/JGH-41-2709-s001__refine/page-0015-region-01.png` | PNG | Convert JGH-41-2709-s001.pdf · page=15, tile_index=[0, 0] |
| `supplements/JGH-41-2709-s001__refine/page-0016-region-01.png` | PNG | Convert JGH-41-2709-s001.pdf · page=16, tile_index=[0, 0] |
| `supplements/JGH-41-2709-s001__refine/page-0017-region-01.png` | PNG | Convert JGH-41-2709-s001.pdf · page=17, tile_index=[0, 0] |
| `supplements/JGH-41-2709-s001__refine/page-0018-region-01.png` | PNG | Convert JGH-41-2709-s001.pdf · page=18, tile_index=[0, 0] |
| `supplements/JGH-41-2709-s001__refine/page-0019-region-01.png` | PNG | Convert JGH-41-2709-s001.pdf · page=19, tile_index=[0, 0] |
| `supplements/JGH-41-2709-s001__refine/page-0020-region-01.png` | PNG | Convert JGH-41-2709-s001.pdf · page=20, tile_index=[0, 0] |
| `supplements/JGH-41-2709-s001__refine/page-0021-region-01.png` | PNG | Convert JGH-41-2709-s001.pdf · page=21, tile_index=[0, 0] |
| `supplements/JGH-41-2709-s001__refine/page-0022-region-01.png` | PNG | Convert JGH-41-2709-s001.pdf · page=22, tile_index=[0, 0] |
| `supplements/JGH-41-2709-s001__refine/content.md` | MD | Convert JGH-41-2709-s001.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C038 --input downloads/C038 --out runs/C038
```

Expect `C038: 27/27 files ready`. Give your agent only `runs/C038/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
