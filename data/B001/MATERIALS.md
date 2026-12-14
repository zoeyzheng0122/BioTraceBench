# B001 · Study materials

Seco-Duocarmycin SA in Aggressive Glioblastoma Cell Lines

[Article](https://doi.org/10.3390/ijms26062766) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**12 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B001/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11943345.1/PMC11943345.1.xml) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD061023) | `records/PXD061023-record.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11943345.1/ijms-26-02766-g001.jpg) | `figures/ijms-26-02766-g001.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11943345.1/ijms-26-02766-g002.jpg) | `figures/ijms-26-02766-g002.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11943345.1/ijms-26-02766-g003.jpg) | `figures/ijms-26-02766-g003.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11943345.1/ijms-26-02766-g004a.jpg) | `figures/ijms-26-02766-g004a.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11943345.1/ijms-26-02766-g004b.jpg) | `figures/ijms-26-02766-g004b.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11943345.1/ijms-26-02766-g005a.jpg) | `figures/ijms-26-02766-g005a.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11943345.1/ijms-26-02766-g005b.jpg) | `figures/ijms-26-02766-g005b.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11943345.1/ijms-26-02766-g006.jpg) | `figures/ijms-26-02766-g006.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11943345.1/ijms-26-02766-g007.jpg) | `figures/ijms-26-02766-g007.jpg` | Save the named file. | source listed, live access untested | 1 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/PXD061023-record.json` | JSON | Direct export |
| `figures/captions.txt` | TXT | Extract from XML |
| `figures/ijms-26-02766-g001.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ijms-26-02766-g002.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ijms-26-02766-g003.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ijms-26-02766-g004a.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ijms-26-02766-g004b.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ijms-26-02766-g005a.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ijms-26-02766-g005b.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ijms-26-02766-g006.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ijms-26-02766-g007.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B001 --input downloads/B001 --out runs/B001
```

Expect `B001: 12/12 files ready`. Give your agent only `runs/B001/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
