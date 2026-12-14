# C005 · Study materials

Polatuzumab Vedotin Plus Rituximab, Gemcitabine, and Oxaliplatin in Relapsed or Refractory Diffuse Large B-Cell Lymphoma: Results From the Phase III, Randomized POLARGO Trial

[Article](https://doi.org/10.1200/JCO-25-02849) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**9 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C005/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13528845/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 1 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT04182204) | `records/ClinicalTrials-NCT04182204.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13528845.1/jco-44-2435-g001.webp) | `raw/figures/jco-44-2435-g001.webp` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13528845.1/jco-44-2435-g002.webp) | `raw/figures/jco-44-2435-g002.webp` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13528845.1/jco-44-2435-s002.pdf) | `raw/supplements/jco-44-2435-s002.pdf` | Save the named file. | source listed, live access untested | 3 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13528845/supplementaryFiles) | `raw/supplements/jco-44-2435-s003.pdf` | Extract the named file from the archive. | source listed, live access untested | 2 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/ClinicalTrials-NCT04182204.json` | JSON | Direct export |
| `figures/jco-44-2435-g001.png` | PNG | Convert jco-44-2435-g001.webp · frame=0, tile_index=[0, 0] |
| `figures/jco-44-2435-g002.png` | PNG | Convert jco-44-2435-g002.webp · frame=0, tile_index=[0, 0] |
| `supplements/jco-44-2435-s002__refine/page-0017-region-01.png` | PNG | Convert jco-44-2435-s002.pdf · page=17, tile_index=[0, 0] |
| `supplements/jco-44-2435-s002__refine/page-0024-region-01.png` | PNG | Convert jco-44-2435-s002.pdf · page=24, tile_index=[0, 0] |
| `supplements/jco-44-2435-s002__refine/content.md` | MD | Convert jco-44-2435-s002.pdf |
| `supplements/jco-44-2435-s003__refine/content.md` | MD | Convert jco-44-2435-s003.pdf |
| `supplements/jco-44-2435-s003__refine/Protocol_MO40598_Version_8_Redacted.pdf/content.md` | MD | Convert jco-44-2435-s003.pdf · attachment=Protocol MO40598, Version 8_Redacted.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C005 --input downloads/C005 --out runs/C005
```

Expect `C005: 9/9 files ready`. Give your agent only `runs/C005/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
