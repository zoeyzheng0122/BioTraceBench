# C030 · Study materials

Physiotherapy with integrated virtual reality for patients with severe chronic low back pain: cluster-randomized controlled trial (VARIETY)

[Article](https://doi.org/10.1186/s12891-026-09873-z) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**4 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C030/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13281433/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 1 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT05701891) | `records/ClinicalTrials-NCT05701891.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13281433.1/12891_2026_9873_Fig1_HTML.jpg) | `figures/12891_2026_9873_Fig1_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13281433.1/12891_2026_9873_Fig2_HTML.jpg) | `figures/12891_2026_9873_Fig2_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/ClinicalTrials-NCT05701891.json` | JSON | Direct export |
| `figures/12891_2026_9873_Fig1_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/12891_2026_9873_Fig2_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C030 --input downloads/C030 --out runs/C030
```

Expect `C030: 4/4 files ready`. Give your agent only `runs/C030/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
