# B018 · Study materials

Preliminary investigation on the impact of salty and sugary former foods on pig liver and plasma profiles using OMICS approaches

[Article](https://doi.org/10.1038/s41598-024-70310-z) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**14 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B018/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD049972) | `records/PRIDE-PXD049972.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11339069.1/PMC11339069.1.xml) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11339069.1/41598_2024_70310_Fig1_HTML.jpg) | `figures/41598_2024_70310_Fig1_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11339069.1/41598_2024_70310_Fig2_HTML.jpg) | `figures/41598_2024_70310_Fig2_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11339069.1/41598_2024_70310_Fig3_HTML.jpg) | `figures/41598_2024_70310_Fig3_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11339069.1/41598_2024_70310_Fig4_HTML.jpg) | `figures/41598_2024_70310_Fig4_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11339069.1/41598_2024_70310_Fig5_HTML.jpg) | `figures/41598_2024_70310_Fig5_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11339069.1/41598_2024_70310_Fig6_HTML.jpg) | `figures/41598_2024_70310_Fig6_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD047855) | `records/PRIDE-PXD047855.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11339069.1/41598_2024_70310_MOESM2_ESM.pdf) | `raw/supplements/41598_2024_70310_MOESM2_ESM.pdf` | Save the named file. | source listed, live access untested | 2 |
| [Open source](https://www.ebi.ac.uk/pride/archive/projects/PXD049972) | `records/PRIDE-PXD049972-files.json` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |
| [Open source](https://www.ebi.ac.uk/pride/archive/projects/PXD049972) | `records/PRIDE-PXD049972-files.csv` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |

### Export notes

- Export the PRIDE file inventory as JSON and project those entries into the CSV below.
- **PRIDE-PXD049972-files.csv** · Export the columns in this order: `File Name,File Category,File Size (bytes),PRIDE File Accession,FTP Location`.

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/PRIDE-PXD049972.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `figures/41598_2024_70310_Fig1_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2024_70310_Fig2_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2024_70310_Fig3_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2024_70310_Fig4_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2024_70310_Fig5_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2024_70310_Fig6_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/captions.txt` | TXT | Extract from XML |
| `records/PRIDE-PXD047855.txt` | TXT | Direct export |
| `supplements/41598_2024_70310_MOESM2_ESM__refine/page-0001-region-01.png` | PNG | Convert 41598_2024_70310_MOESM2_ESM.pdf · page=1, tile_index=[0, 0] |
| `supplements/41598_2024_70310_MOESM2_ESM__refine/content.md` | MD | Convert 41598_2024_70310_MOESM2_ESM.pdf |
| `records/PRIDE-PXD049972-files.json` | JSON | Direct export |
| `records/PRIDE-PXD049972-files.csv` | CSV | Direct export |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B018 --input downloads/B018 --out runs/B018
```

Expect `B018: 14/14 files ready`. Give your agent only `runs/B018/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
