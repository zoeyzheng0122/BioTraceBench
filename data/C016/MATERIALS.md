# C016 · Study materials

The NPR1 agonist antibody XXB750 in heart failure: a phase 2 randomized trial

[Article](https://doi.org/10.1038/s41591-026-04313-w) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**12 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C016/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13190253.1/PMC13190253.1.xml) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT06142383) | `records/ClinicalTrials-NCT06142383.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13190253.1/41591_2026_4313_Fig1_HTML.jpg) | `figures/41591_2026_4313_Fig1_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13190253.1/41591_2026_4313_Fig2_HTML.jpg) | `figures/41591_2026_4313_Fig2_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13190253.1/41591_2026_4313_Fig3_HTML.jpg) | `figures/41591_2026_4313_Fig3_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13190253.1/41591_2026_4313_Fig4_ESM.jpg) | `figures/41591_2026_4313_Fig4_ESM.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13190253.1/41591_2026_4313_MOESM1_ESM.pdf?md5=78e4f78bd626c7c7f4c3f9247cf68085) | `raw/supplements/41591_2026_4313_MOESM1_ESM.pdf` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13190253.1/41591_2026_4313_MOESM2_ESM.pdf) | `raw/supplements/41591_2026_4313_MOESM2_ESM.pdf` | Save the named file. | source listed, live access untested | 4 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/ClinicalTrials-NCT06142383.json` | JSON | Direct export |
| `figures/41591_2026_4313_Fig1_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41591_2026_4313_Fig2_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41591_2026_4313_Fig3_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41591_2026_4313_Fig4_ESM.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/captions.txt` | TXT | Extract from XML |
| `supplements/41591_2026_4313_MOESM1_ESM__refine/content.md` | MD | Convert 41591_2026_4313_MOESM1_ESM.pdf |
| `supplements/41591_2026_4313_MOESM2_ESM__refine/page-0001-region-01.png` | PNG | Convert 41591_2026_4313_MOESM2_ESM.pdf · page=1, tile_index=[0, 0] |
| `supplements/41591_2026_4313_MOESM2_ESM__refine/page-0002-region-01.png` | PNG | Convert 41591_2026_4313_MOESM2_ESM.pdf · page=2, tile_index=[0, 0] |
| `supplements/41591_2026_4313_MOESM2_ESM__refine/page-0003-region-01.png` | PNG | Convert 41591_2026_4313_MOESM2_ESM.pdf · page=3, tile_index=[0, 0] |
| `supplements/41591_2026_4313_MOESM2_ESM__refine/content.md` | MD | Convert 41591_2026_4313_MOESM2_ESM.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C016 --input downloads/C016 --out runs/C016
```

Expect `C016: 12/12 files ready`. Give your agent only `runs/C016/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
