# B025 · Study materials

Exercise Training Stimulates the Release of Glutathione Peroxidase 1 ( GPX1 )‐Enriched Extracellular Vesicles That Promote Angiogenesis

[Article](https://doi.org/10.1096/fj.202505096RR) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**12 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B025/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13278521/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD064533) | `records/PRIDE-PXD064533.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13278521.1/FSB2-40-e72052-g001.jpg) | `figures/FSB2-40-e72052-g001.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13278521.1/FSB2-40-e72052-g002.jpg) | `figures/FSB2-40-e72052-g002.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13278521.1/FSB2-40-e72052-g003.jpg) | `figures/FSB2-40-e72052-g003.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13278521.1/FSB2-40-e72052-g004.jpg) | `figures/FSB2-40-e72052-g004.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13278521.1/FSB2-40-e72052-g005.jpg) | `figures/FSB2-40-e72052-g005.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13278521.1/FSB2-40-e72052-g006.jpg) | `figures/FSB2-40-e72052-g006.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13278521.1/FSB2-40-e72052-s002.tif) | `raw/figures/FSB2-40-e72052-s002.tif` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13278521.1/FSB2-40-e72052-s003.tif) | `raw/figures/FSB2-40-e72052-s003.tif` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/pride/archive/projects/PXD064533) | `records/PRIDE-PXD064533-files.csv` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |
| [Open source](https://www.ebi.ac.uk/pride/archive/projects/PXD064533) | `records/PRIDE-PXD064533-files.json` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |

### Export notes

- Export the PRIDE file inventory as JSON and project those entries into the CSV below.
- **PRIDE-PXD064533-files.csv** · Export the columns in this order: `File Name,File Category,File Size (bytes),PRIDE File Accession,FTP Location`.

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/PRIDE-PXD064533.json` | JSON | Direct export |
| `figures/FSB2-40-e72052-g001.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/FSB2-40-e72052-g002.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/FSB2-40-e72052-g003.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/FSB2-40-e72052-g004.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/FSB2-40-e72052-g005.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/FSB2-40-e72052-g006.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/FSB2-40-e72052-s002.png` | PNG | Convert FSB2-40-e72052-s002.tif · frame=0, tile_index=[0, 0] |
| `figures/FSB2-40-e72052-s003.png` | PNG | Convert FSB2-40-e72052-s003.tif · frame=0, tile_index=[0, 0] |
| `records/PRIDE-PXD064533-files.csv` | CSV | Direct export |
| `records/PRIDE-PXD064533-files.json` | JSON | Direct export |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B025 --input downloads/B025 --out runs/B025
```

Expect `B025: 12/12 files ready`. Give your agent only `runs/B025/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
