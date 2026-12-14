# B043 · Study materials

Transcriptomic profiling of chlorogenic acid and taurine treatment in human skin cells provides insights into cellular senescence mechanisms

[Article](https://doi.org/10.3389/fmolb.2026.1748185) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**7 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B043/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE302932&targ=self&form=text&view=brief) | `records/GEO-GSE302932-project.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE302932&targ=gsm&form=text&view=brief) | `records/GEO-GSE302932-samples.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13047320/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13047320.1/fmolb-13-1748185-g001.jpg) | `figures/fmolb-13-1748185-g001.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13047320.1/fmolb-13-1748185-g002.jpg) | `figures/fmolb-13-1748185-g002.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13047320.1/fmolb-13-1748185-g003.jpg) | `figures/fmolb-13-1748185-g003.jpg` | Save the named file. | source listed, live access untested | 1 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/GEO-GSE302932-project.txt` | TXT | Direct export |
| `records/GEO-GSE302932-samples.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `figures/captions.txt` | TXT | Extract from XML |
| `figures/fmolb-13-1748185-g001.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/fmolb-13-1748185-g002.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/fmolb-13-1748185-g003.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B043 --input downloads/B043 --out runs/B043
```

Expect `B043: 7/7 files ready`. Give your agent only `runs/B043/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
