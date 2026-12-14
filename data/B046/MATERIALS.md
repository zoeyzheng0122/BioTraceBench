# B046 · Study materials

Anti-Inflammatory and Metabolic Effects of Fresh Versus Freeze-Dried Platelet-Rich Plasma on Equine Osteoarthritis in an Ex Vivo Cartilage-Synovium Explant Co-Culture System: A Pilot Study

[Article](https://doi.org/10.3390/vetsci13070654) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**14 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B046/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://api.figshare.com/v2/articles/27753327) | `records/Figshare-27753327.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13431378/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13431378.1/vetsci-13-00654-g001.jpg) | `figures/vetsci-13-00654-g001.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13431378.1/vetsci-13-00654-g002.jpg) | `figures/vetsci-13-00654-g002.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13431378.1/vetsci-13-00654-g003.jpg) | `figures/vetsci-13-00654-g003.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13431378.1/vetsci-13-00654-g004.jpg) | `figures/vetsci-13-00654-g004.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13431378.1/vetsci-13-00654-g005.jpg) | `figures/vetsci-13-00654-g005.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13431378.1/vetsci-13-00654-g006.jpg) | `figures/vetsci-13-00654-g006.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13431378.1/vetsci-13-00654-g007.jpg) | `figures/vetsci-13-00654-g007.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13431378.1/vetsci-13-00654-g008.jpg) | `figures/vetsci-13-00654-g008.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://doi.org/10.6084/m9.figshare.27753327) | `records/Figshare-27753327/Figshare_project_file_inventory.csv` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |
| [Open source](https://doi.org/10.6084/m9.figshare.27753327) | `records/Figshare-27753327/Figshare_archive_entry_inventory.csv` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |
| [Open source](https://doi.org/10.6084/m9.figshare.27753327) | `records/Figshare-27753327/figshare-zip-directory.json` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |
| [Open source](https://api.figshare.com/v2/articles/27753327) | `records/Figshare-27753327/figshare-project.json` | Export the indicated record or selected fields in the target format. | manual access | 1 |

### Export notes

- For Figshare record 27753327, identify the ZIP by the codes MJ20231219349 and PM20240110072. Its original filename is in Chinese. Use the project metadata and ZIP directory listing only. The raw data files are not required.
- Export Figshare file metadata as CSV. List the member names and sizes of the study archive and retain both the JSON and CSV versions of the directory.
- **Figshare_project_file_inventory.csv** · Export the columns in this order: `file_id,file_name,size_bytes,download_url,md5`.
- **Figshare_archive_entry_inventory.csv** · Export the columns in this order: `name,size,compressed_size`.

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/Figshare-27753327.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `figures/vetsci-13-00654-g001.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/vetsci-13-00654-g002.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/vetsci-13-00654-g003.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/vetsci-13-00654-g004.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/vetsci-13-00654-g005.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/vetsci-13-00654-g006.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/vetsci-13-00654-g007.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/vetsci-13-00654-g008.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `records/Figshare-27753327/Figshare_project_file_inventory.csv` | CSV | Direct export |
| `records/Figshare-27753327/Figshare_archive_entry_inventory.csv` | CSV | Direct export |
| `records/Figshare-27753327/figshare-zip-directory.json` | JSON | Direct export |
| `records/Figshare-27753327/figshare-project.json` | JSON | Direct export |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B046 --input downloads/B046 --out runs/B046
```

Expect `B046: 14/14 files ready`. Give your agent only `runs/B046/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
