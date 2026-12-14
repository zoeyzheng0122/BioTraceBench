# B041 · Study materials

The molecular signature of degeneration in explanted decellularized allogeneic heart valves

[Article](https://doi.org/10.3389/fcvm.2026.1865343) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**11 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B041/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://api.figshare.com/v2/articles/32051796) | `records/Figshare-m9.figshare.32051796-record.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13470892/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://api.figshare.com/v2/articles/32051796) | `records/Figshare-m9.figshare.32051796-record.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13470892.1/fcvm-13-1865343-g001.jpg) | `figures/fcvm-13-1865343-g001.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13470892.1/fcvm-13-1865343-g002.jpg) | `figures/fcvm-13-1865343-g002.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13470892.1/fcvm-13-1865343-g003.jpg) | `figures/fcvm-13-1865343-g003.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13470892.1/fcvm-13-1865343-g004.jpg) | `figures/fcvm-13-1865343-g004.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://doi.org/10.6084/m9.figshare.32051796) | `records/Figshare-32051796-v3-fibrosis-av-normalized-headers.csv` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |
| [Open source](https://doi.org/10.6084/m9.figshare.32051796) | `records/Figshare-32051796-v3-fibrosis-raw-profile-headers.csv` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |
| [Open source](https://doi.org/10.6084/m9.figshare.32051796) | `records/Figshare-32051796-v3-fibrosis-sample-annotation.csv` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |

### Export notes

- Download the fibrosis workbook from the specified Figshare record. Export the sample annotation sheet and the two header ranges as CSV with cell coordinates.
- **Figshare-32051796-v3-fibrosis-av-normalized-headers.csv** · Export the columns in this order: `worksheet,row,cell,published_value`.
- **Figshare-32051796-v3-fibrosis-raw-profile-headers.csv** · Export the columns in this order: `worksheet,cell,native_profile_label`.
- **Figshare-32051796-v3-fibrosis-sample-annotation.csv** · Export the columns in this order: `ID,Lab ID,Inflammation_ID,Valve,Sex,Valve retention time,Age at explantation`.

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/Figshare-m9.figshare.32051796-record.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `records/Figshare-m9.figshare.32051796-record.json` | JSON | Direct export |
| `figures/captions.txt` | TXT | Extract from XML |
| `figures/fcvm-13-1865343-g001.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/fcvm-13-1865343-g002.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/fcvm-13-1865343-g003.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/fcvm-13-1865343-g004.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `records/Figshare-32051796-v3-fibrosis-av-normalized-headers.csv` | CSV | Direct export |
| `records/Figshare-32051796-v3-fibrosis-raw-profile-headers.csv` | CSV | Direct export |
| `records/Figshare-32051796-v3-fibrosis-sample-annotation.csv` | CSV | Direct export |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B041 --input downloads/B041 --out runs/B041
```

Expect `B041: 11/11 files ready`. Give your agent only `runs/B041/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
