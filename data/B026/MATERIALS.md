# B026 · Study materials

Single-cell RNA sequencing dataset of hearts from wild type and Cyp26b1 knockout mouse embryos

[Article](https://doi.org/10.1038/s41597-025-05497-5) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**9 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B026/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://api.figshare.com/v2/articles/29088062) | `records/Figshare-29088062.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12241566.1/PMC12241566.1.xml) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://api.figshare.com/v2/articles/29088062) | `records/Figshare-29088062.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12241566.1/41597_2025_5497_Fig1_HTML.jpg) | `figures/41597_2025_5497_Fig1_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12241566.1/41597_2025_5497_Fig2_HTML.jpg) | `figures/41597_2025_5497_Fig2_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12241566.1/41597_2025_5497_Fig3_HTML.jpg) | `figures/41597_2025_5497_Fig3_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12241566.1/41597_2025_5497_Fig4_HTML.jpg) | `figures/41597_2025_5497_Fig4_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12241566.1/41597_2025_5497_MOESM1_ESM.xlsx?md5=99aed86a31b03064f42a817fb127fea5) | `supplements/Table-S3-design.csv` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/Figshare-29088062.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `records/Figshare-29088062.json` | JSON | Direct export |
| `figures/41597_2025_5497_Fig1_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41597_2025_5497_Fig2_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41597_2025_5497_Fig3_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41597_2025_5497_Fig4_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/captions.txt` | TXT | Extract from XML |
| `supplements/Table-S3-design.csv` | CSV | Direct export |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B026 --input downloads/B026 --out runs/B026
```

Expect `B026: 9/9 files ready`. Give your agent only `runs/B026/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
