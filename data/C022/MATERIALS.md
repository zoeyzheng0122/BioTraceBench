# C022 · Study materials

Evaluation of the Impact of a Smartphone App on Adherence to an Exercise Program in People With Chronic Low Back Pain: Randomized Controlled Trial

[Article](https://doi.org/10.2196/77736) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**10 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C022/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13268638/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 1 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT04264949) | `records/ClinicalTrials-NCT04264949.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13268638.1/mhealth-v14-e77736-g001.jpg) | `figures/mhealth-v14-e77736-g001.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13268638.1/mhealth-v14-e77736-g002.jpg) | `figures/mhealth-v14-e77736-g002.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13268638.1/mhealth-v14-e77736-g003.jpg) | `figures/mhealth-v14-e77736-g003.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13268638.1/mhealth-v14-e77736-g004.jpg) | `figures/mhealth-v14-e77736-g004.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13268638.1/mhealth-v14-e77736-s001.png) | `figures/mhealth-v14-e77736-s001.png` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13268638.1/mhealth-v14-e77736-s002.png) | `figures/mhealth-v14-e77736-s002.png` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13268638.1/mhealth-v14-e77736-s003.png) | `figures/mhealth-v14-e77736-s003.png` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13268638/supplementaryFiles) | `raw/supplements/mhealth-v14-e77736-s004.pdf` | Extract the named file from the archive. | source listed, live access untested | 1 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/ClinicalTrials-NCT04264949.json` | JSON | Direct export |
| `figures/mhealth-v14-e77736-g001.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/mhealth-v14-e77736-g002.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/mhealth-v14-e77736-g003.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/mhealth-v14-e77736-g004.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/mhealth-v14-e77736-s001.png` | PNG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/mhealth-v14-e77736-s002.png` | PNG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/mhealth-v14-e77736-s003.png` | PNG | Direct export · frame=0, tile_index=[0, 0] |
| `supplements/mhealth-v14-e77736-s004__refine/content.md` | MD | Convert mhealth-v14-e77736-s004.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C022 --input downloads/C022 --out runs/C022
```

Expect `C022: 10/10 files ready`. Give your agent only `runs/C022/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
