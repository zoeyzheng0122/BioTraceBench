# C015 · Study materials

Semaglutide Effects on Insulin Sensitivity and β-Cell Function in Patients With Schizophrenia, Prediabetes, and Obesity Treated With Second-Generation Antipsychotics: Findings From the HISTORI Trial, a 30-Week Randomized, Placebo-Controlled Trial With Semaglutide 1.0 mg Weekly

[Article](https://doi.org/10.2337/dc25-2041) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**12 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

Use article text and figures only under terms covering the planned processing. See the [ADA policy](https://diabetesjournals.org/journals/pages/ai_content_licensing_policy_and_terms). The [supplementary files](https://doi.org/10.2337/figshare.31298458.v1) have separate [CC BY-NC-SA 4.0 terms](https://creativecommons.org/licenses/by-nc-sa/4.0/).

## 1. Collect the source files

Create `downloads/C015/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://doi.org/10.2337/dc25-2041) | `sources/article.xml` | Obtain the authorized article file or figure from the publisher. | manual access | 2 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT05193578) | `records/ClinicalTrials-NCT05193578.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://doi.org/10.2337/dc25-2041) | `figures/dc252041f1.jpg` | Obtain the authorized article file or figure from the publisher. | manual access | 1 |
| [Open source](https://doi.org/10.2337/dc25-2041) | `figures/dc252041f2.jpg` | Obtain the authorized article file or figure from the publisher. | manual access | 1 |
| [Open source](https://doi.org/10.2337/dc25-2041) | `figures/dc252041fGA.jpg` | Obtain the authorized article file or figure from the publisher. | manual access | 1 |
| [Open source](https://ndownloader.figshare.com/files/61754779) | `raw/supplements/Supplementary_-_Diabetes_Care_21.08.25.pdf` | Download this PDF from Figshare. | PDF downloaded and converted | 6 |

### Export notes

- Select file 61754779 from [Figshare](https://doi.org/10.2337/figshare.31298458.v1), excluding the CONSORT checklist. Download NCT05193578 as JSON. Convert the PDF to one Markdown file and five PNG files.

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/ClinicalTrials-NCT05193578.json` | JSON | Direct export |
| `figures/captions.txt` | TXT | Extract from XML |
| `figures/dc252041f1.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/dc252041f2.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/dc252041fGA.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `supplements/Supplementary_-_Diabetes_Care_21.08.25__refine/page-0001-region-01-tile-1-1.png` | PNG | Convert Supplementary_-_Diabetes_Care_21.08.25.pdf · page=1, tile_index=[0, 0] |
| `supplements/Supplementary_-_Diabetes_Care_21.08.25__refine/page-0001-region-01-tile-2-1.png` | PNG | Convert Supplementary_-_Diabetes_Care_21.08.25.pdf · page=1, tile_index=[0, 1] |
| `supplements/Supplementary_-_Diabetes_Care_21.08.25__refine/page-0002-region-01.png` | PNG | Convert Supplementary_-_Diabetes_Care_21.08.25.pdf · page=2, tile_index=[0, 0] |
| `supplements/Supplementary_-_Diabetes_Care_21.08.25__refine/page-0003-region-01.png` | PNG | Convert Supplementary_-_Diabetes_Care_21.08.25.pdf · page=3, tile_index=[0, 0] |
| `supplements/Supplementary_-_Diabetes_Care_21.08.25__refine/page-0004-region-01.png` | PNG | Convert Supplementary_-_Diabetes_Care_21.08.25.pdf · page=4, tile_index=[0, 0] |
| `supplements/Supplementary_-_Diabetes_Care_21.08.25__refine/content.md` | MD | Convert Supplementary_-_Diabetes_Care_21.08.25.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C015 --input downloads/C015 --out runs/C015
```

Expect `C015: 12/12 files ready`. Give your agent only `runs/C015/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
