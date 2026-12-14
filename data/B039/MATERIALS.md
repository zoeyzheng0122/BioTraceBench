# B039 · Study materials

Female metabolic resilience and male-biased protein quality defects under hypoxia in human brain organoids

[Article](https://doi.org/10.1016/j.isci.2026.115714) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**7 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B039/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://zenodo.org/api/records/17993221) | `records/Zenodo-17993221.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13157167/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 1 |
| [Open source](https://zenodo.org/api/records/17993221) | `records/Zenodo-17993221.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13157167.1/fx1.jpg) | `figures/fx1.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13157167.1/gr1.jpg) | `figures/gr1.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13157167.1/gr2.jpg) | `figures/gr2.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13157167.1/gr3.jpg) | `figures/gr3.jpg` | Save the named file. | source listed, live access untested | 1 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/Zenodo-17993221.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `records/Zenodo-17993221.json` | JSON | Direct export |
| `figures/fx1.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/gr1.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/gr2.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/gr3.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B039 --input downloads/B039 --out runs/B039
```

Expect `B039: 7/7 files ready`. Give your agent only `runs/B039/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
