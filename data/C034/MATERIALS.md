# C034 · Study materials

A Phase 2 Trial of Hydroxychloroquine in Individuals at Risk for Rheumatoid Arthritis

[Article](https://doi.org/10.1002/art.43366) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**88 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C034/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13032181/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 1 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT02603146) | `records/ClinicalTrials-NCT02603146.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13032181.2/ART-78-809-g001.jpg) | `figures/ART-78-809-g001.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13032181.2/ART-78-809-g002.jpg) | `figures/ART-78-809-g002.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13032181.2/ART-78-809-g003.jpg) | `figures/ART-78-809-g003.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13032181.2/ART-78-809-g004.jpg) | `figures/ART-78-809-g004.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13032181.2/ART-78-809-s002.pdf) | `raw/supplements/ART-78-809-s002.pdf` | Save the named file. | source listed, live access untested | 62 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13032181/supplementaryFiles) | `raw/supplements/ART-78-809-s003.pdf` | Extract the named file from the archive. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13032181.2/ART-78-809-s005.pdf) | `raw/supplements/ART-78-809-s005.pdf` | Save the named file. | source listed, live access untested | 19 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/ClinicalTrials-NCT02603146.json` | JSON | Direct export |
| `figures/ART-78-809-g001.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ART-78-809-g002.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ART-78-809-g003.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ART-78-809-g004.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0001-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=1, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0002-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=2, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0003-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=3, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0004-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=4, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0005-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=5, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0006-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=6, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0007-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=7, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0008-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=8, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0009-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=9, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0010-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=10, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0011-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=11, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0012-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=12, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0013-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=13, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0014-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=14, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0015-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=15, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0016-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=16, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0017-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=17, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0018-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=18, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0019-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=19, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0020-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=20, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0021-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=21, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0022-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=22, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0023-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=23, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0024-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=24, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0025-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=25, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0026-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=26, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0027-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=27, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0028-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=28, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0029-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=29, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0030-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=30, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0031-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=31, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0032-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=32, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0033-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=33, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0034-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=34, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0035-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=35, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0036-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=36, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0037-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=37, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0038-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=38, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0039-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=39, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0040-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=40, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0041-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=41, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0042-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=42, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0047-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=47, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0048-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=48, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0053-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=53, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0054-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=54, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0058-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=58, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0060-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=60, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0060-region-02.png` | PNG | Convert ART-78-809-s002.pdf · page=60, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0061-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=61, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0061-region-02.png` | PNG | Convert ART-78-809-s002.pdf · page=61, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0062-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=62, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0062-region-02.png` | PNG | Convert ART-78-809-s002.pdf · page=62, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0063-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=63, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0063-region-02.png` | PNG | Convert ART-78-809-s002.pdf · page=63, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0064-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=64, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0065-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=65, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0066-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=66, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0067-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=67, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0068-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=68, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/page-0069-region-01.png` | PNG | Convert ART-78-809-s002.pdf · page=69, tile_index=[0, 0] |
| `supplements/ART-78-809-s002__refine/content.md` | MD | Convert ART-78-809-s002.pdf |
| `supplements/ART-78-809-s003__refine/content.md` | MD | Convert ART-78-809-s003.pdf |
| `supplements/ART-78-809-s005__refine/page-0003-region-01.png` | PNG | Convert ART-78-809-s005.pdf · page=3, tile_index=[0, 0] |
| `supplements/ART-78-809-s005__refine/page-0009-region-01.png` | PNG | Convert ART-78-809-s005.pdf · page=9, tile_index=[0, 0] |
| `supplements/ART-78-809-s005__refine/page-0010-region-01.png` | PNG | Convert ART-78-809-s005.pdf · page=10, tile_index=[0, 0] |
| `supplements/ART-78-809-s005__refine/page-0011-region-01.png` | PNG | Convert ART-78-809-s005.pdf · page=11, tile_index=[0, 0] |
| `supplements/ART-78-809-s005__refine/page-0013-region-01.png` | PNG | Convert ART-78-809-s005.pdf · page=13, tile_index=[0, 0] |
| `supplements/ART-78-809-s005__refine/page-0013-region-02.png` | PNG | Convert ART-78-809-s005.pdf · page=13, tile_index=[0, 0] |
| `supplements/ART-78-809-s005__refine/page-0013-region-03.png` | PNG | Convert ART-78-809-s005.pdf · page=13, tile_index=[0, 0] |
| `supplements/ART-78-809-s005__refine/page-0014-region-01.png` | PNG | Convert ART-78-809-s005.pdf · page=14, tile_index=[0, 0] |
| `supplements/ART-78-809-s005__refine/page-0015-region-01.png` | PNG | Convert ART-78-809-s005.pdf · page=15, tile_index=[0, 0] |
| `supplements/ART-78-809-s005__refine/page-0016-region-01.png` | PNG | Convert ART-78-809-s005.pdf · page=16, tile_index=[0, 0] |
| `supplements/ART-78-809-s005__refine/page-0017-region-01.png` | PNG | Convert ART-78-809-s005.pdf · page=17, tile_index=[0, 0] |
| `supplements/ART-78-809-s005__refine/page-0018-region-01.png` | PNG | Convert ART-78-809-s005.pdf · page=18, tile_index=[0, 0] |
| `supplements/ART-78-809-s005__refine/page-0025-region-01.png` | PNG | Convert ART-78-809-s005.pdf · page=25, tile_index=[0, 0] |
| `supplements/ART-78-809-s005__refine/page-0032-region-01.png` | PNG | Convert ART-78-809-s005.pdf · page=32, tile_index=[0, 0] |
| `supplements/ART-78-809-s005__refine/page-0033-region-01.png` | PNG | Convert ART-78-809-s005.pdf · page=33, tile_index=[0, 0] |
| `supplements/ART-78-809-s005__refine/page-0035-region-01.png` | PNG | Convert ART-78-809-s005.pdf · page=35, tile_index=[0, 0] |
| `supplements/ART-78-809-s005__refine/page-0036-region-01.png` | PNG | Convert ART-78-809-s005.pdf · page=36, tile_index=[0, 0] |
| `supplements/ART-78-809-s005__refine/page-0037-region-01.png` | PNG | Convert ART-78-809-s005.pdf · page=37, tile_index=[0, 0] |
| `supplements/ART-78-809-s005__refine/content.md` | MD | Convert ART-78-809-s005.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C034 --input downloads/C034 --out runs/C034
```

Expect `C034: 88/88 files ready`. Give your agent only `runs/C034/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
