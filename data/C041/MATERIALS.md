# C041 · Study materials

Longitudinal Outcomes of Bilateral and Unilateral Proximal Greater Occipital Nerve Pulsed Radiofrequency in Migraine: A Prospective Randomized Controlled Trial

[Article](https://doi.org/10.3390/medicina62081554) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**5 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C041/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13515407/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 1 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT06894121) | `records/ClinicalTrials-NCT06894121.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13515407.1/medicina-62-01554-g001.webp) | `raw/figures/medicina-62-01554-g001.webp` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13515407.1/medicina-62-01554-g002.webp) | `raw/figures/medicina-62-01554-g002.webp` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13515407.1/medicina-62-01554-g003.webp) | `raw/figures/medicina-62-01554-g003.webp` | Save the named file. | source listed, live access untested | 1 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/ClinicalTrials-NCT06894121.json` | JSON | Direct export |
| `figures/medicina-62-01554-g001.png` | PNG | Convert medicina-62-01554-g001.webp · frame=0, tile_index=[0, 0] |
| `figures/medicina-62-01554-g002.png` | PNG | Convert medicina-62-01554-g002.webp · frame=0, tile_index=[0, 0] |
| `figures/medicina-62-01554-g003.png` | PNG | Convert medicina-62-01554-g003.webp · frame=0, tile_index=[0, 0] |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C041 --input downloads/C041 --out runs/C041
```

Expect `C041: 5/5 files ready`. Give your agent only `runs/C041/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
