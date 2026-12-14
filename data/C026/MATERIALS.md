# C026 · Study materials

Aquatic therapy compared to standard care for chronic low back pain: a randomized controlled trial

[Article](https://doi.org/10.1080/17581869.2026.2613633) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**4 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C026/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13248502/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 1 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT05823857) | `records/ClinicalTrials-NCT05823857.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13248502.1/IPMT_A_2613633_F0001_B.jpg) | `figures/IPMT_A_2613633_F0001_B.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13248502/supplementaryFiles) | `raw/supplements/IPMT_A_2613633_SM1793.docx` | Extract the named file from the archive. | source listed, live access untested | 1 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/ClinicalTrials-NCT05823857.json` | JSON | Direct export |
| `figures/IPMT_A_2613633_F0001_B.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `supplements/IPMT_A_2613633_SM1793__refine/content.md` | MD | Convert IPMT_A_2613633_SM1793.docx |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C026 --input downloads/C026 --out runs/C026
```

Expect `C026: 4/4 files ready`. Give your agent only `runs/C026/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
