# B036 · Study materials

​Temporal proteomic profiling of iPSC-derived human liver organoids reveals optimal maturation for drug metabolism and toxicology

[Article](https://doi.org/10.1038/s41598-025-32539-0) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**13 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B036/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD063438) | `records/PRIDE-PXD063438.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12824400/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD063438) | `records/PRIDE-PXD063438-project-20261023.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12824400.1/41598_2025_32539_Fig1_HTML.jpg) | `figures/41598_2025_32539_Fig1_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12824400.1/41598_2025_32539_Fig2_HTML.jpg) | `figures/41598_2025_32539_Fig2_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12824400.1/41598_2025_32539_Fig3_HTML.jpg) | `figures/41598_2025_32539_Fig3_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12824400.1/41598_2025_32539_Fig4_HTML.jpg) | `figures/41598_2025_32539_Fig4_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/pride/archive/projects/PXD063438) | `records/PRIDE-PXD063438-TMT-channel-annotations.csv` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |
| [Open source](https://www.ebi.ac.uk/pride/archive/projects/PXD063438) | `records/PRIDE-PXD063438-files.csv` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |
| [Open source](https://www.ebi.ac.uk/pride/archive/projects/PXD063438) | `records/PRIDE-PXD063438-files.json` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |
| [Open source](https://www.ebi.ac.uk/pride/archive/projects/PXD063438) | `records/PRIDE-PXD063438-fileset-fractions.csv` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |
| [Open source](https://www.ebi.ac.uk/pride/archive/projects/PXD063438) | `records/PRIDE-PXD063438-AnalysisDefinition.xml` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |
| [Open source](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD063438/files?pageSize=100&page=0) | `records/PRIDE-PXD063438-files-20261023.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |

### Export notes

- From the PRIDE project export the file inventory, retrieve the analysis definition XML, and map its file sets and channel labels to the CSV columns below.
- **PRIDE-PXD063438-TMT-channel-annotations.csv** · Export the columns in this order: `Native File Set,Native Software Sample Name,TMT Channel,Reported Factor Values`.
- **PRIDE-PXD063438-files.csv** · Export the columns in this order: `File Name,File Category,File Size (bytes),PRIDE File Accession,FTP Location`.
- **PRIDE-PXD063438-fileset-fractions.csv** · Export the columns in this order: `Native File Set,Fraction Number,Raw File Name`.

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/PRIDE-PXD063438.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `records/PRIDE-PXD063438-project-20261023.json` | JSON | Direct export |
| `figures/41598_2025_32539_Fig1_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_32539_Fig2_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_32539_Fig3_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_32539_Fig4_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `records/PRIDE-PXD063438-TMT-channel-annotations.csv` | CSV | Direct export |
| `records/PRIDE-PXD063438-files.csv` | CSV | Direct export |
| `records/PRIDE-PXD063438-files.json` | JSON | Direct export |
| `records/PRIDE-PXD063438-fileset-fractions.csv` | CSV | Direct export |
| `records/PRIDE-PXD063438-AnalysisDefinition.xml` | XML | Direct export |
| `records/PRIDE-PXD063438-files-20261023.json` | JSON | Direct export |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B036 --input downloads/B036 --out runs/B036
```

Expect `B036: 13/13 files ready`. Give your agent only `runs/B036/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
