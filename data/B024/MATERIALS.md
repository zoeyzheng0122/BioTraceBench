# B024 · Study materials

Extracellular C1qbp inhibits myogenesis by suppressing NFATc1

[Article](https://doi.org/10.1038/s41598-024-66549-1) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**15 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B024/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11231330.1/PMC11231330.1.xml) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD043715) | `records/PXD043715-record.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11231330.1/41598_2024_66549_Fig1_HTML.jpg) | `figures/41598_2024_66549_Fig1_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11231330.1/41598_2024_66549_Fig2_HTML.jpg) | `figures/41598_2024_66549_Fig2_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11231330.1/41598_2024_66549_Fig3_HTML.jpg) | `figures/41598_2024_66549_Fig3_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11231330.1/41598_2024_66549_Fig4_HTML.jpg) | `figures/41598_2024_66549_Fig4_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11231330.1/41598_2024_66549_Fig5_HTML.jpg) | `figures/41598_2024_66549_Fig5_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11231330.1/41598_2024_66549_Fig6_HTML.jpg) | `figures/41598_2024_66549_Fig6_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11231330.1/41598_2024_66549_Fig7_HTML.jpg) | `figures/41598_2024_66549_Fig7_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11231330.1/41598_2024_66549_MOESM1_ESM.pdf?md5=1a45829d10ebf43b7f4c45595b3c57c8) | `raw/supplements/41598_2024_66549_MOESM1_ESM.pdf` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/pride/archive/projects/PXD043715) | `records/PRIDE-PXD043715-files.json` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |
| [Open source](https://ftp.pride.ebi.ac.uk/pride/data/archive/2024/08/PXD043715/Sample_Code.xlsx) | `raw/records/Sample_Code.xlsx` | Export the indicated record or selected fields in the target format. | manual access | 2 |
| [Open source](https://www.ebi.ac.uk/pride/archive/projects/PXD043715) | `records/PRIDE-PXD043715-files.csv` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |

### Export notes

- Export the PRIDE file inventory as JSON and project those entries into the CSV below.
- **PRIDE-PXD043715-files.csv** · Export the columns in this order: `File Name,File Category,File Size (bytes),PRIDE File Accession,FTP Location`.

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/PXD043715-record.json` | JSON | Direct export |
| `figures/41598_2024_66549_Fig1_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2024_66549_Fig2_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2024_66549_Fig3_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2024_66549_Fig4_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2024_66549_Fig5_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2024_66549_Fig6_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2024_66549_Fig7_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/captions.txt` | TXT | Extract from XML |
| `supplements/41598_2024_66549_MOESM1_ESM__refine/content.md` | MD | Convert 41598_2024_66549_MOESM1_ESM.pdf |
| `records/PRIDE-PXD043715-files.json` | JSON | Direct export |
| `records/Sample_Code__refine/20170720_KoJM_mouse_muscle_4typ.tsv` | TSV | Convert Sample_Code.xlsx · worksheet=20170720_KoJM_mouse_muscle_4typ |
| `records/Sample_Code__refine/source-notes.md` | MD | Convert Sample_Code.xlsx |
| `records/PRIDE-PXD043715-files.csv` | CSV | Direct export |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B024 --input downloads/B024 --out runs/B024
```

Expect `B024: 15/15 files ready`. Give your agent only `runs/B024/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
