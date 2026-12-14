# B014 · Study materials

Temporal multiomics gene expression data across human embryonic stem cell-derived polyhormonal cell differentiation

[Article](https://doi.org/10.1038/s41597-026-06606-8) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**13 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B014/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE305933&view=brief) | `records/GEO-GSE305933-browser.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12920657.1/PMC12920657.1.xml) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12920657.1/41597_2026_6606_Fig1_HTML.jpg) | `figures/41597_2026_6606_Fig1_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12920657.1/41597_2026_6606_Fig2_HTML.jpg) | `figures/41597_2026_6606_Fig2_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12920657.1/41597_2026_6606_Fig3_HTML.jpg) | `figures/41597_2026_6606_Fig3_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12920657.1/41597_2026_6606_Fig4_HTML.jpg) | `figures/41597_2026_6606_Fig4_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12920657.1/41597_2026_6606_Fig5_HTML.jpg) | `figures/41597_2026_6606_Fig5_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12920657.1/41597_2026_6606_Fig6_HTML.jpg) | `figures/41597_2026_6606_Fig6_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12920657.1/41597_2026_6606_Fig7_HTML.jpg) | `figures/41597_2026_6606_Fig7_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12920657.1/41597_2026_6606_Fig8_HTML.jpg) | `figures/41597_2026_6606_Fig8_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE305934&targ=self&form=text&view=brief) | `records/GEO-GSE305934-record.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE305nnn/GSE305933/soft/GSE305933_family.soft.gz) | `records/GEO-GSE305933-family.soft.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/GEO-GSE305933-browser.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `figures/41597_2026_6606_Fig1_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41597_2026_6606_Fig2_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41597_2026_6606_Fig3_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41597_2026_6606_Fig4_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41597_2026_6606_Fig5_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41597_2026_6606_Fig6_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41597_2026_6606_Fig7_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41597_2026_6606_Fig8_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/captions.txt` | TXT | Extract from XML |
| `records/GEO-GSE305934-record.txt` | TXT | Direct export |
| `records/GEO-GSE305933-family.soft.txt` | TXT | Direct export |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B014 --input downloads/B014 --out runs/B014
```

Expect `B014: 13/13 files ready`. Give your agent only `runs/B014/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
