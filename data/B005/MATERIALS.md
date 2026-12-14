# B005 · Study materials

Proteomic analysis of 7-octenoic acid antifibrotic effects in TGF-β1 activated hepatic stellate cells

[Article](https://doi.org/10.1038/s41598-025-29722-8) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**10 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B005/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12753640.1/PMC12753640.1.xml) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD063183) | `records/PXD063183-record.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12753640.1/41598_2025_29722_Fig1_HTML.jpg) | `figures/41598_2025_29722_Fig1_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12753640.1/41598_2025_29722_Fig2_HTML.jpg) | `figures/41598_2025_29722_Fig2_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12753640.1/41598_2025_29722_Fig3_HTML.jpg) | `figures/41598_2025_29722_Fig3_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12753640.1/41598_2025_29722_Fig4_HTML.jpg) | `figures/41598_2025_29722_Fig4_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12753640.1/41598_2025_29722_Fig5_HTML.jpg) | `figures/41598_2025_29722_Fig5_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12753640.1/41598_2025_29722_Fig6_HTML.jpg) | `figures/41598_2025_29722_Fig6_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12753640.1/41598_2025_29722_Fig7_HTML.jpg) | `figures/41598_2025_29722_Fig7_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/PXD063183-record.json` | JSON | Direct export |
| `figures/41598_2025_29722_Fig1_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_29722_Fig2_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_29722_Fig3_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_29722_Fig4_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_29722_Fig5_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_29722_Fig6_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_29722_Fig7_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/captions.txt` | TXT | Extract from XML |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B005 --input downloads/B005 --out runs/B005
```

Expect `B005: 10/10 files ready`. Give your agent only `runs/B005/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
