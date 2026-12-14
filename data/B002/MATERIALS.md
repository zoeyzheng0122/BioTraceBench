# B002 · Study materials

Comparative effects of standardized Centella asiatica extract (ECa 233) and its active compound mixture on proteomics and mitochondrial function

[Article](https://doi.org/10.1038/s41598-025-12622-2) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**16 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B002/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12339980.1/PMC12339980.1.xml) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD057572) | `records/PXD057572-record.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12339980.1/41598_2025_12622_Fig1_HTML.jpg) | `figures/41598_2025_12622_Fig1_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12339980.1/41598_2025_12622_Fig2_HTML.jpg) | `figures/41598_2025_12622_Fig2_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12339980.1/41598_2025_12622_Fig3_HTML.jpg) | `figures/41598_2025_12622_Fig3_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12339980.1/41598_2025_12622_Fig4_HTML.jpg) | `figures/41598_2025_12622_Fig4_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12339980.1/41598_2025_12622_Fig5_HTML.jpg) | `figures/41598_2025_12622_Fig5_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12339980.1/41598_2025_12622_Fig6_HTML.jpg) | `figures/41598_2025_12622_Fig6_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12339980.1/41598_2025_12622_Fig7_HTML.jpg) | `figures/41598_2025_12622_Fig7_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12339980.1/41598_2025_12622_Fig8_HTML.jpg) | `figures/41598_2025_12622_Fig8_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12339980.1/41598_2025_12622_MOESM1_ESM.pdf?md5=c1ba296de8b372e902e9ae26b2bc8558) | `raw/supplements/41598_2025_12622_MOESM1_ESM.pdf` | Save the named file. | source listed, live access untested | 5 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/PXD057572-record.json` | JSON | Direct export |
| `figures/41598_2025_12622_Fig1_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_12622_Fig2_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_12622_Fig3_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_12622_Fig4_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_12622_Fig5_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_12622_Fig6_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_12622_Fig7_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_12622_Fig8_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/captions.txt` | TXT | Extract from XML |
| `supplements/41598_2025_12622_MOESM1_ESM__refine/page-0001-region-01.png` | PNG | Convert 41598_2025_12622_MOESM1_ESM.pdf · page=1, tile_index=[0, 0] |
| `supplements/41598_2025_12622_MOESM1_ESM__refine/page-0003-region-01.png` | PNG | Convert 41598_2025_12622_MOESM1_ESM.pdf · page=3, tile_index=[0, 0] |
| `supplements/41598_2025_12622_MOESM1_ESM__refine/page-0004-region-01.png` | PNG | Convert 41598_2025_12622_MOESM1_ESM.pdf · page=4, tile_index=[0, 0] |
| `supplements/41598_2025_12622_MOESM1_ESM__refine/page-0005-region-01.png` | PNG | Convert 41598_2025_12622_MOESM1_ESM.pdf · page=5, tile_index=[0, 0] |
| `supplements/41598_2025_12622_MOESM1_ESM__refine/content.md` | MD | Convert 41598_2025_12622_MOESM1_ESM.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B002 --input downloads/B002 --out runs/B002
```

Expect `B002: 16/16 files ready`. Give your agent only `runs/B002/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
