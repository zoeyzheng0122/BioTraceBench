# C028 · Study materials

Responsiveness of Outcome Measures in Chronic Non-Specific Low Back Pain: A Secondary Analysis of a Randomized Controlled Trial

[Article](https://doi.org/10.3390/jpm16070338) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**9 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C028/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13413393/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | manual access | 2 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13413393.1/jpm-16-00338-g001.jpg) | `figures/jpm-16-00338-g001.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13413393.1/jpm-16-00338-g002.jpg) | `figures/jpm-16-00338-g002.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13413393.1/jpm-16-00338-g003.jpg) | `figures/jpm-16-00338-g003.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13413393.1/jpm-16-00338-g004.jpg) | `figures/jpm-16-00338-g004.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13413393.1/jpm-16-00338-g005.jpg) | `figures/jpm-16-00338-g005.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13413393.1/jpm-16-00338-g006.jpg) | `figures/jpm-16-00338-g006.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13413393.1/jpm-16-00338-g007.jpg) | `figures/jpm-16-00338-g007.jpg` | Save the named file. | source listed, live access untested | 1 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `figures/captions.txt` | TXT | Extract from XML |
| `figures/jpm-16-00338-g001.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/jpm-16-00338-g002.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/jpm-16-00338-g003.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/jpm-16-00338-g004.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/jpm-16-00338-g005.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/jpm-16-00338-g006.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/jpm-16-00338-g007.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C028 --input downloads/C028 --out runs/C028
```

Expect `C028: 9/9 files ready`. Give your agent only `runs/C028/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
