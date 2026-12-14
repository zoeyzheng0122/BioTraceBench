# B023 · Study materials

Reduced collagen degradation in pelvic urine precedes kidney fibrosis induced by unilateral ureteral obstruction

[Article](https://doi.org/10.1038/s41598-025-29217-6) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**15 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B023/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD064569) | `records/PRIDE-PXD064569.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12749882.1/PMC12749882.1.xml) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12749882.1/41598_2025_29217_Fig1_HTML.jpg) | `figures/41598_2025_29217_Fig1_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12749882.1/41598_2025_29217_Fig2_HTML.jpg) | `figures/41598_2025_29217_Fig2_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12749882.1/41598_2025_29217_Fig3_HTML.jpg) | `figures/41598_2025_29217_Fig3_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12749882.1/41598_2025_29217_Fig4_HTML.jpg) | `figures/41598_2025_29217_Fig4_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12749882.1/41598_2025_29217_Fig5_HTML.jpg) | `figures/41598_2025_29217_Fig5_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12749882.1/41598_2025_29217_Fig6_HTML.jpg) | `figures/41598_2025_29217_Fig6_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12749882.1/41598_2025_29217_MOESM4_ESM.pdf) | `raw/supplements/41598_2025_29217_MOESM4_ESM.pdf` | Save the named file. | source listed, live access untested | 3 |
| [Open source](https://www.ebi.ac.uk/pride/archive/projects/PXD064569) | `records/CE-MS-sample-header-metadata.csv` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |
| [Open source](https://www.ebi.ac.uk/pride/archive/projects/PXD064569) | `records/PRIDE-PXD064569-files.json` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |
| [Open source](https://www.ebi.ac.uk/pride/archive/projects/PXD064569) | `records/PRIDE-PXD064569-files.csv` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |

### Export notes

- Use the PRIDE inventory for both file lists. Read the column headers of the CE-MS study matrix to obtain the sample annotations.
- **CE-MS-sample-header-metadata.csv** · Export the columns in this order: `source_column,group_label,analysis_id,sample_name`.
- **PRIDE-PXD064569-files.csv** · Export the columns in this order: `File Name,File Category,File Size (bytes),PRIDE File Accession,FTP Location`.

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/PRIDE-PXD064569.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `figures/41598_2025_29217_Fig1_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_29217_Fig2_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_29217_Fig3_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_29217_Fig4_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_29217_Fig5_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_29217_Fig6_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/captions.txt` | TXT | Extract from XML |
| `supplements/41598_2025_29217_MOESM4_ESM__refine/page-0003-region-01-tile-1-1.png` | PNG | Convert 41598_2025_29217_MOESM4_ESM.pdf · page=3, tile_index=[0, 0] |
| `supplements/41598_2025_29217_MOESM4_ESM__refine/page-0003-region-01-tile-1-2.png` | PNG | Convert 41598_2025_29217_MOESM4_ESM.pdf · page=3, tile_index=[1, 0] |
| `supplements/41598_2025_29217_MOESM4_ESM__refine/content.md` | MD | Convert 41598_2025_29217_MOESM4_ESM.pdf |
| `records/CE-MS-sample-header-metadata.csv` | CSV | Direct export |
| `records/PRIDE-PXD064569-files.json` | JSON | Direct export |
| `records/PRIDE-PXD064569-files.csv` | CSV | Direct export |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B023 --input downloads/B023 --out runs/B023
```

Expect `B023: 15/15 files ready`. Give your agent only `runs/B023/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
