# B004 · Study materials

Recombinant ADAMTS-1 promotes muscle regeneration accompanied by downregulation of Notch signaling

[Article](https://doi.org/10.3892/ijmm.2025.5718) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**11 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B004/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://zenodo.org/api/records/17579631) | `records/Zenodo-17579631-record.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12768481/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://zenodo.org/api/records/17579631) | `records/Zenodo-17579631-record.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12768481.1/ijmm-57-02-05718-g00.jpg) | `figures/ijmm-57-02-05718-g00.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12768481.1/ijmm-57-02-05718-g01.jpg) | `figures/ijmm-57-02-05718-g01.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12768481.1/ijmm-57-02-05718-g02.jpg) | `figures/ijmm-57-02-05718-g02.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12768481.1/ijmm-57-02-05718-g03.jpg) | `figures/ijmm-57-02-05718-g03.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12768481.1/ijmm-57-02-05718-g04.jpg) | `figures/ijmm-57-02-05718-g04.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12768481.1/ijmm-57-02-05718-g05.jpg) | `figures/ijmm-57-02-05718-g05.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12768481.1/ijmm-57-02-05718-g06.jpg) | `figures/ijmm-57-02-05718-g06.jpg` | Save the named file. | source listed, live access untested | 1 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/Zenodo-17579631-record.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `records/Zenodo-17579631-record.json` | JSON | Direct export |
| `figures/captions.txt` | TXT | Extract from XML |
| `figures/ijmm-57-02-05718-g00.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ijmm-57-02-05718-g01.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ijmm-57-02-05718-g02.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ijmm-57-02-05718-g03.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ijmm-57-02-05718-g04.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ijmm-57-02-05718-g05.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ijmm-57-02-05718-g06.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B004 --input downloads/B004 --out runs/B004
```

Expect `B004: 11/11 files ready`. Give your agent only `runs/B004/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
