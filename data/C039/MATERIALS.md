# C039 · Study materials

Vagus nerve-mediated neuroimmune modulation for rheumatoid arthritis: a pivotal randomized controlled trial

[Article](https://doi.org/10.1038/s41591-025-04114-7) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**26 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C039/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12823386/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 1 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT04539964) | `records/NCT04539964.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12823386.1/41591_2025_4114_Fig1_HTML.jpg) | `figures/41591_2025_4114_Fig1_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12823386.1/41591_2025_4114_Fig2_HTML.jpg) | `figures/41591_2025_4114_Fig2_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12823386.1/41591_2025_4114_Fig3_HTML.jpg) | `figures/41591_2025_4114_Fig3_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12823386.1/41591_2025_4114_Fig4_HTML.jpg) | `figures/41591_2025_4114_Fig4_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12823386.1/41591_2025_4114_Fig5_ESM.jpg) | `figures/41591_2025_4114_Fig5_ESM.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12823386.1/41591_2025_4114_MOESM1_ESM.pdf) | `raw/supplements/41591_2025_4114_MOESM1_ESM.pdf` | Save the named file. | source listed, live access untested | 14 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12823386.1/41591_2025_4114_MOESM2_ESM.pdf) | `raw/supplements/41591_2025_4114_MOESM2_ESM.pdf` | Save the named file. | source listed, live access untested | 5 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/NCT04539964.json` | JSON | Direct export |
| `figures/41591_2025_4114_Fig1_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41591_2025_4114_Fig2_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41591_2025_4114_Fig3_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41591_2025_4114_Fig4_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41591_2025_4114_Fig5_ESM.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `supplements/41591_2025_4114_MOESM1_ESM__refine/page-0001-region-01.png` | PNG | Convert 41591_2025_4114_MOESM1_ESM.pdf · page=1, tile_index=[0, 0] |
| `supplements/41591_2025_4114_MOESM1_ESM__refine/page-0009-region-01.png` | PNG | Convert 41591_2025_4114_MOESM1_ESM.pdf · page=9, tile_index=[0, 0] |
| `supplements/41591_2025_4114_MOESM1_ESM__refine/page-0010-region-01.png` | PNG | Convert 41591_2025_4114_MOESM1_ESM.pdf · page=10, tile_index=[0, 0] |
| `supplements/41591_2025_4114_MOESM1_ESM__refine/page-0011-region-01.png` | PNG | Convert 41591_2025_4114_MOESM1_ESM.pdf · page=11, tile_index=[0, 0] |
| `supplements/41591_2025_4114_MOESM1_ESM__refine/page-0012-region-01.png` | PNG | Convert 41591_2025_4114_MOESM1_ESM.pdf · page=12, tile_index=[0, 0] |
| `supplements/41591_2025_4114_MOESM1_ESM__refine/page-0013-region-01.png` | PNG | Convert 41591_2025_4114_MOESM1_ESM.pdf · page=13, tile_index=[0, 0] |
| `supplements/41591_2025_4114_MOESM1_ESM__refine/page-0018-region-01.png` | PNG | Convert 41591_2025_4114_MOESM1_ESM.pdf · page=18, tile_index=[0, 0] |
| `supplements/41591_2025_4114_MOESM1_ESM__refine/page-0019-region-01.png` | PNG | Convert 41591_2025_4114_MOESM1_ESM.pdf · page=19, tile_index=[0, 0] |
| `supplements/41591_2025_4114_MOESM1_ESM__refine/page-0020-region-01.png` | PNG | Convert 41591_2025_4114_MOESM1_ESM.pdf · page=20, tile_index=[0, 0] |
| `supplements/41591_2025_4114_MOESM1_ESM__refine/page-0020-region-02.png` | PNG | Convert 41591_2025_4114_MOESM1_ESM.pdf · page=20, tile_index=[0, 0] |
| `supplements/41591_2025_4114_MOESM1_ESM__refine/page-0021-region-01.png` | PNG | Convert 41591_2025_4114_MOESM1_ESM.pdf · page=21, tile_index=[0, 0] |
| `supplements/41591_2025_4114_MOESM1_ESM__refine/page-0021-region-02.png` | PNG | Convert 41591_2025_4114_MOESM1_ESM.pdf · page=21, tile_index=[0, 0] |
| `supplements/41591_2025_4114_MOESM1_ESM__refine/page-0035-region-01.png` | PNG | Convert 41591_2025_4114_MOESM1_ESM.pdf · page=35, tile_index=[0, 0] |
| `supplements/41591_2025_4114_MOESM1_ESM__refine/content.md` | MD | Convert 41591_2025_4114_MOESM1_ESM.pdf |
| `supplements/41591_2025_4114_MOESM2_ESM__refine/page-0001-region-01.png` | PNG | Convert 41591_2025_4114_MOESM2_ESM.pdf · page=1, tile_index=[0, 0] |
| `supplements/41591_2025_4114_MOESM2_ESM__refine/page-0002-region-01.png` | PNG | Convert 41591_2025_4114_MOESM2_ESM.pdf · page=2, tile_index=[0, 0] |
| `supplements/41591_2025_4114_MOESM2_ESM__refine/page-0003-region-01.png` | PNG | Convert 41591_2025_4114_MOESM2_ESM.pdf · page=3, tile_index=[0, 0] |
| `supplements/41591_2025_4114_MOESM2_ESM__refine/page-0004-region-01.png` | PNG | Convert 41591_2025_4114_MOESM2_ESM.pdf · page=4, tile_index=[0, 0] |
| `supplements/41591_2025_4114_MOESM2_ESM__refine/content.md` | MD | Convert 41591_2025_4114_MOESM2_ESM.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C039 --input downloads/C039 --out runs/C039
```

Expect `C039: 26/26 files ready`. Give your agent only `runs/C039/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
