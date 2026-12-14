# C019 · Study materials

Polypill for heart failure with reduced ejection fraction: the POLY-HF randomized trial

[Article](https://doi.org/10.1038/s41591-026-04504-5) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**24 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C019/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13472951/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT04633005) | `records/ClinicalTrials-NCT04633005.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13472951.1/41591_2026_4504_Fig1_HTML.jpg) | `figures/41591_2026_4504_Fig1_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13472951.1/41591_2026_4504_Fig2_HTML.jpg) | `figures/41591_2026_4504_Fig2_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13472951.1/41591_2026_4504_Fig3_HTML.jpg) | `figures/41591_2026_4504_Fig3_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13472951.1/41591_2026_4504_Fig4_ESM.jpg) | `figures/41591_2026_4504_Fig4_ESM.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13472951.1/41591_2026_4504_Fig5_ESM.jpg) | `figures/41591_2026_4504_Fig5_ESM.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13472951.1/41591_2026_4504_Fig6_ESM.jpg) | `figures/41591_2026_4504_Fig6_ESM.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13472951.1/41591_2026_4504_MOESM1_ESM.pdf) | `raw/supplements/41591_2026_4504_MOESM1_ESM.pdf` | Save the named file. | source listed, live access untested | 11 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13472951.1/41591_2026_4504_MOESM2_ESM.pdf) | `raw/supplements/41591_2026_4504_MOESM2_ESM.pdf` | Save the named file. | source listed, live access untested | 4 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/ClinicalTrials-NCT04633005.json` | JSON | Direct export |
| `figures/41591_2026_4504_Fig1_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41591_2026_4504_Fig2_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41591_2026_4504_Fig3_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41591_2026_4504_Fig4_ESM.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41591_2026_4504_Fig5_ESM.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41591_2026_4504_Fig6_ESM.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/captions.txt` | TXT | Extract from XML |
| `supplements/41591_2026_4504_MOESM1_ESM__refine/page-0001-region-01.png` | PNG | Convert 41591_2026_4504_MOESM1_ESM.pdf · page=1, tile_index=[0, 0] |
| `supplements/41591_2026_4504_MOESM1_ESM__refine/page-0003-region-01.png` | PNG | Convert 41591_2026_4504_MOESM1_ESM.pdf · page=3, tile_index=[0, 0] |
| `supplements/41591_2026_4504_MOESM1_ESM__refine/page-0004-region-01.png` | PNG | Convert 41591_2026_4504_MOESM1_ESM.pdf · page=4, tile_index=[0, 0] |
| `supplements/41591_2026_4504_MOESM1_ESM__refine/page-0006-region-01.png` | PNG | Convert 41591_2026_4504_MOESM1_ESM.pdf · page=6, tile_index=[0, 0] |
| `supplements/41591_2026_4504_MOESM1_ESM__refine/page-0011-region-01.png` | PNG | Convert 41591_2026_4504_MOESM1_ESM.pdf · page=11, tile_index=[0, 0] |
| `supplements/41591_2026_4504_MOESM1_ESM__refine/page-0014-region-01.png` | PNG | Convert 41591_2026_4504_MOESM1_ESM.pdf · page=14, tile_index=[0, 0] |
| `supplements/41591_2026_4504_MOESM1_ESM__refine/page-0016-region-01.png` | PNG | Convert 41591_2026_4504_MOESM1_ESM.pdf · page=16, tile_index=[0, 0] |
| `supplements/41591_2026_4504_MOESM1_ESM__refine/page-0017-region-01.png` | PNG | Convert 41591_2026_4504_MOESM1_ESM.pdf · page=17, tile_index=[0, 0] |
| `supplements/41591_2026_4504_MOESM1_ESM__refine/page-0022-region-01.png` | PNG | Convert 41591_2026_4504_MOESM1_ESM.pdf · page=22, tile_index=[0, 0] |
| `supplements/41591_2026_4504_MOESM1_ESM__refine/page-0023-region-01.png` | PNG | Convert 41591_2026_4504_MOESM1_ESM.pdf · page=23, tile_index=[0, 0] |
| `supplements/41591_2026_4504_MOESM1_ESM__refine/content.md` | MD | Convert 41591_2026_4504_MOESM1_ESM.pdf |
| `supplements/41591_2026_4504_MOESM2_ESM__refine/page-0001-region-01.png` | PNG | Convert 41591_2026_4504_MOESM2_ESM.pdf · page=1, tile_index=[0, 0] |
| `supplements/41591_2026_4504_MOESM2_ESM__refine/page-0002-region-01.png` | PNG | Convert 41591_2026_4504_MOESM2_ESM.pdf · page=2, tile_index=[0, 0] |
| `supplements/41591_2026_4504_MOESM2_ESM__refine/page-0003-region-01.png` | PNG | Convert 41591_2026_4504_MOESM2_ESM.pdf · page=3, tile_index=[0, 0] |
| `supplements/41591_2026_4504_MOESM2_ESM__refine/content.md` | MD | Convert 41591_2026_4504_MOESM2_ESM.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C019 --input downloads/C019 --out runs/C019
```

Expect `C019: 24/24 files ready`. Give your agent only `runs/C019/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
