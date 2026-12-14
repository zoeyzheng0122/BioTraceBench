# C021 · Study materials

Physiotherapy informed by acceptance and commitment therapy for chronic low back pain: A randomized trial

[Article](https://doi.org/10.1142/S1013702526500022) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**8 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C021/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13092432/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 1 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT05512338) | `records/ClinicalTrials-NCT05512338.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13092432.1/hkpj-46-01-015-g001.jpg) | `figures/hkpj-46-01-015-g001.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13092432.1/hkpj-46-01-015-oid001.jpg) | `figures/hkpj-46-01-015-oid001.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13092432.1/hkpj-46-01-015-t001.jpg) | `figures/hkpj-46-01-015-t001.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13092432.1/hkpj-46-01-015-t002.jpg) | `figures/hkpj-46-01-015-t002.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13092432.1/hkpj-46-01-015-t003.jpg) | `figures/hkpj-46-01-015-t003.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13092432.1/hkpj-46-01-015-t004.jpg) | `figures/hkpj-46-01-015-t004.jpg` | Save the named file. | source listed, live access untested | 1 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/ClinicalTrials-NCT05512338.json` | JSON | Direct export |
| `figures/hkpj-46-01-015-g001.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/hkpj-46-01-015-oid001.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/hkpj-46-01-015-t001.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/hkpj-46-01-015-t002.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/hkpj-46-01-015-t003.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/hkpj-46-01-015-t004.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C021 --input downloads/C021 --out runs/C021
```

Expect `C021: 8/8 files ready`. Give your agent only `runs/C021/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
