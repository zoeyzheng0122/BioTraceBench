# C029 · Study materials

The feasibility of delivering and evaluating stratified care integrated with telehealth (‘Rapid Stratified Telehealth’) for patients with low back pain: a feasibility and pilot randomised controlled trial

[Article](https://doi.org/10.1007/s10067-026-07955-w) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**6 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C029/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13249632/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | manual access | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13249632.1/10067_2026_7955_Fig1_HTML.jpg) | `figures/10067_2026_7955_Fig1_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://www.anzctr.org.au/Trial/Registration/TrialReview.aspx?ACTRN=12621001104842) | `records/Registry-ACTRN12621001104842.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13249632.1/10067_2026_7955_MOESM4_ESM.pdf) | `raw/supplements/10067_2026_7955_MOESM4_ESM.pdf` | Save the named file. | source listed, live access untested | 3 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `figures/10067_2026_7955_Fig1_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `records/Registry-ACTRN12621001104842.txt` | TXT | Direct export |
| `supplements/10067_2026_7955_MOESM4_ESM__refine/page-0001-region-01.png` | PNG | Convert 10067_2026_7955_MOESM4_ESM.pdf · page=1, tile_index=[0, 0] |
| `supplements/10067_2026_7955_MOESM4_ESM__refine/page-0004-region-01.png` | PNG | Convert 10067_2026_7955_MOESM4_ESM.pdf · page=4, tile_index=[0, 0] |
| `supplements/10067_2026_7955_MOESM4_ESM__refine/content.md` | MD | Convert 10067_2026_7955_MOESM4_ESM.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C029 --input downloads/C029 --out runs/C029
```

Expect `C029: 6/6 files ready`. Give your agent only `runs/C029/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
