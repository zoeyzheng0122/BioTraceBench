# B008 · Study materials

Activation of TP53 target genes in the primary response of triple-negative breast cancer cells to doxorubicin treatment

[Article](https://doi.org/10.1038/s41598-025-31087-x) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**15 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B008/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE174692&targ=self&form=text&view=brief) | `records/GSE174692-project.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE174692&targ=gsm&form=text&view=brief) | `records/GSE174692-samples.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12796491.1/PMC12796491.1.xml) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12796491.1/41598_2025_31087_Fig1_HTML.jpg) | `figures/41598_2025_31087_Fig1_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12796491.1/41598_2025_31087_Fig2_HTML.jpg) | `figures/41598_2025_31087_Fig2_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12796491.1/41598_2025_31087_Fig3_HTML.jpg) | `figures/41598_2025_31087_Fig3_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12796491.1/41598_2025_31087_Fig4_HTML.jpg) | `figures/41598_2025_31087_Fig4_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12796491.1/41598_2025_31087_Fig5_HTML.jpg) | `figures/41598_2025_31087_Fig5_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12796491.1/41598_2025_31087_Fig6_HTML.jpg) | `figures/41598_2025_31087_Fig6_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12796491.1/41598_2025_31087_Fig7_HTML.jpg) | `figures/41598_2025_31087_Fig7_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12796491.1/41598_2025_31087_Fig8_HTML.jpg) | `figures/41598_2025_31087_Fig8_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12796491.1/41598_2025_31087_Fig9_HTML.jpg) | `figures/41598_2025_31087_Fig9_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE202536&targ=self&form=text&view=brief) | `records/GSE202536-project.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE202536&targ=gsm&form=text&view=brief) | `records/GSE202536-samples.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/GSE174692-project.txt` | TXT | Direct export |
| `records/GSE174692-samples.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `figures/41598_2025_31087_Fig1_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_31087_Fig2_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_31087_Fig3_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_31087_Fig4_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_31087_Fig5_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_31087_Fig6_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_31087_Fig7_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_31087_Fig8_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_31087_Fig9_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/captions.txt` | TXT | Extract from XML |
| `records/GSE202536-project.txt` | TXT | Direct export |
| `records/GSE202536-samples.txt` | TXT | Direct export |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B008 --input downloads/B008 --out runs/B008
```

Expect `B008: 15/15 files ready`. Give your agent only `runs/B008/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
