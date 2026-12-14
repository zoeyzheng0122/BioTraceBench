# C035 · Study materials

Baricitinib in moderate to severe rheumatoid arthritis: dose-dependent efficacy and safety in a randomized clinical trial in a developing country

[Article](https://doi.org/10.1186/s41927-026-00638-8) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**4 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C035/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13154524/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 1 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT05660655) | `records/ClinicalTrials-NCT05660655.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13154524.1/41927_2026_638_Fig1_HTML.jpg) | `figures/41927_2026_638_Fig1_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13154524.1/41927_2026_638_Fig2_HTML.jpg) | `figures/41927_2026_638_Fig2_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/ClinicalTrials-NCT05660655.json` | JSON | Direct export |
| `figures/41927_2026_638_Fig1_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41927_2026_638_Fig2_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C035 --input downloads/C035 --out runs/C035
```

Expect `C035: 4/4 files ready`. Give your agent only `runs/C035/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
