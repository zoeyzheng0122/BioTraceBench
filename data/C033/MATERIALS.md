# C033 · Study materials

Abatacept versus hydroxychloroquine for prevention of rheumatoid arthritis in individuals with palindromic rheumatism: a randomized open-label trial

[Article](https://doi.org/10.1038/s41591-026-04395-6) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**52 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C033/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13375639/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | manual access | 1 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT03669367) | `records/ClinicalTrials-NCT03669367.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13375639.1/41591_2026_4395_Fig1_HTML.jpg) | `figures/41591_2026_4395_Fig1_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13375639.1/41591_2026_4395_Fig2_HTML.jpg) | `figures/41591_2026_4395_Fig2_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13375639.1/41591_2026_4395_Fig3_HTML.jpg) | `figures/41591_2026_4395_Fig3_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13375639.1/41591_2026_4395_Fig4_HTML.jpg) | `figures/41591_2026_4395_Fig4_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13375639.1/41591_2026_4395_MOESM1_ESM.pdf) | `raw/supplements/41591_2026_4395_MOESM1_ESM.pdf` | Save the named file. | source listed, live access untested | 5 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13375639.1/41591_2026_4395_MOESM2_ESM.pdf) | `raw/supplements/41591_2026_4395_MOESM2_ESM.pdf` | Save the named file. | source listed, live access untested | 8 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13375639.1/41591_2026_4395_MOESM3_ESM.pdf) | `raw/supplements/41591_2026_4395_MOESM3_ESM.pdf` | Save the named file. | source listed, live access untested | 10 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13375639.1/41591_2026_4395_MOESM4_ESM.pdf) | `raw/supplements/41591_2026_4395_MOESM4_ESM.pdf` | Save the named file. | source listed, live access untested | 23 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/ClinicalTrials-NCT03669367.json` | JSON | Direct export |
| `figures/41591_2026_4395_Fig1_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41591_2026_4395_Fig2_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41591_2026_4395_Fig3_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41591_2026_4395_Fig4_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM1_ESM__refine/page-0001-region-01.png` | PNG | Convert 41591_2026_4395_MOESM1_ESM.pdf · page=1, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM1_ESM__refine/page-0003-region-01.png` | PNG | Convert 41591_2026_4395_MOESM1_ESM.pdf · page=3, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM1_ESM__refine/page-0004-region-01.png` | PNG | Convert 41591_2026_4395_MOESM1_ESM.pdf · page=4, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM1_ESM__refine/page-0005-region-01.png` | PNG | Convert 41591_2026_4395_MOESM1_ESM.pdf · page=5, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM1_ESM__refine/content.md` | MD | Convert 41591_2026_4395_MOESM1_ESM.pdf |
| `supplements/41591_2026_4395_MOESM2_ESM__refine/page-0001-region-01.png` | PNG | Convert 41591_2026_4395_MOESM2_ESM.pdf · page=1, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM2_ESM__refine/page-0002-region-01.png` | PNG | Convert 41591_2026_4395_MOESM2_ESM.pdf · page=2, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM2_ESM__refine/page-0003-region-01.png` | PNG | Convert 41591_2026_4395_MOESM2_ESM.pdf · page=3, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM2_ESM__refine/page-0004-region-01.png` | PNG | Convert 41591_2026_4395_MOESM2_ESM.pdf · page=4, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM2_ESM__refine/page-0005-region-01.png` | PNG | Convert 41591_2026_4395_MOESM2_ESM.pdf · page=5, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM2_ESM__refine/page-0006-region-01.png` | PNG | Convert 41591_2026_4395_MOESM2_ESM.pdf · page=6, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM2_ESM__refine/page-0007-region-01.png` | PNG | Convert 41591_2026_4395_MOESM2_ESM.pdf · page=7, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM2_ESM__refine/content.md` | MD | Convert 41591_2026_4395_MOESM2_ESM.pdf |
| `supplements/41591_2026_4395_MOESM3_ESM__refine/page-0001-region-01.png` | PNG | Convert 41591_2026_4395_MOESM3_ESM.pdf · page=1, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM3_ESM__refine/page-0005-region-01.png` | PNG | Convert 41591_2026_4395_MOESM3_ESM.pdf · page=5, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM3_ESM__refine/page-0013-region-01.png` | PNG | Convert 41591_2026_4395_MOESM3_ESM.pdf · page=13, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM3_ESM__refine/page-0020-region-01.png` | PNG | Convert 41591_2026_4395_MOESM3_ESM.pdf · page=20, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM3_ESM__refine/page-0024-region-01.png` | PNG | Convert 41591_2026_4395_MOESM3_ESM.pdf · page=24, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM3_ESM__refine/page-0027-region-01.png` | PNG | Convert 41591_2026_4395_MOESM3_ESM.pdf · page=27, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM3_ESM__refine/page-0028-region-01.png` | PNG | Convert 41591_2026_4395_MOESM3_ESM.pdf · page=28, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM3_ESM__refine/page-0029-region-01.png` | PNG | Convert 41591_2026_4395_MOESM3_ESM.pdf · page=29, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM3_ESM__refine/page-0030-region-01.png` | PNG | Convert 41591_2026_4395_MOESM3_ESM.pdf · page=30, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM3_ESM__refine/content.md` | MD | Convert 41591_2026_4395_MOESM3_ESM.pdf |
| `supplements/41591_2026_4395_MOESM4_ESM__refine/page-0001-region-01.png` | PNG | Convert 41591_2026_4395_MOESM4_ESM.pdf · page=1, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM4_ESM__refine/page-0002-region-01.png` | PNG | Convert 41591_2026_4395_MOESM4_ESM.pdf · page=2, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM4_ESM__refine/page-0003-region-01.png` | PNG | Convert 41591_2026_4395_MOESM4_ESM.pdf · page=3, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM4_ESM__refine/page-0005-region-01.png` | PNG | Convert 41591_2026_4395_MOESM4_ESM.pdf · page=5, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM4_ESM__refine/page-0007-region-01.png` | PNG | Convert 41591_2026_4395_MOESM4_ESM.pdf · page=7, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM4_ESM__refine/page-0008-region-01.png` | PNG | Convert 41591_2026_4395_MOESM4_ESM.pdf · page=8, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM4_ESM__refine/page-0010-region-01.png` | PNG | Convert 41591_2026_4395_MOESM4_ESM.pdf · page=10, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM4_ESM__refine/page-0012-region-01.png` | PNG | Convert 41591_2026_4395_MOESM4_ESM.pdf · page=12, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM4_ESM__refine/page-0013-region-01.png` | PNG | Convert 41591_2026_4395_MOESM4_ESM.pdf · page=13, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM4_ESM__refine/page-0014-region-01.png` | PNG | Convert 41591_2026_4395_MOESM4_ESM.pdf · page=14, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM4_ESM__refine/page-0016-region-01.png` | PNG | Convert 41591_2026_4395_MOESM4_ESM.pdf · page=16, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM4_ESM__refine/page-0021-region-01.png` | PNG | Convert 41591_2026_4395_MOESM4_ESM.pdf · page=21, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM4_ESM__refine/page-0022-region-01.png` | PNG | Convert 41591_2026_4395_MOESM4_ESM.pdf · page=22, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM4_ESM__refine/page-0023-region-01.png` | PNG | Convert 41591_2026_4395_MOESM4_ESM.pdf · page=23, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM4_ESM__refine/page-0024-region-01.png` | PNG | Convert 41591_2026_4395_MOESM4_ESM.pdf · page=24, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM4_ESM__refine/page-0025-region-01.png` | PNG | Convert 41591_2026_4395_MOESM4_ESM.pdf · page=25, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM4_ESM__refine/page-0028-region-01.png` | PNG | Convert 41591_2026_4395_MOESM4_ESM.pdf · page=28, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM4_ESM__refine/page-0034-region-01.png` | PNG | Convert 41591_2026_4395_MOESM4_ESM.pdf · page=34, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM4_ESM__refine/page-0035-region-01.png` | PNG | Convert 41591_2026_4395_MOESM4_ESM.pdf · page=35, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM4_ESM__refine/page-0036-region-01.png` | PNG | Convert 41591_2026_4395_MOESM4_ESM.pdf · page=36, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM4_ESM__refine/page-0037-region-01.png` | PNG | Convert 41591_2026_4395_MOESM4_ESM.pdf · page=37, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM4_ESM__refine/page-0038-region-01.png` | PNG | Convert 41591_2026_4395_MOESM4_ESM.pdf · page=38, tile_index=[0, 0] |
| `supplements/41591_2026_4395_MOESM4_ESM__refine/content.md` | MD | Convert 41591_2026_4395_MOESM4_ESM.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C033 --input downloads/C033 --out runs/C033
```

Expect `C033: 52/52 files ready`. Give your agent only `runs/C033/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
