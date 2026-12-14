# C012 · Study materials

Tirzepatide in Adults With Type 1 Diabetes: A Phase 2 Randomized Placebo-Controlled Clinical Trial

[Article](https://doi.org/10.2337/dc25-2379) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**25 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

Use article text and figures only under terms covering the planned processing. See the [ADA policy](https://diabetesjournals.org/journals/pages/ai_content_licensing_policy_and_terms). The [supplementary files](https://doi.org/10.2337/figshare.30455297.v1) have separate [CC BY-NC-SA 4.0 terms](https://creativecommons.org/licenses/by-nc-sa/4.0/).

## 1. Collect the source files

Create `downloads/C012/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://doi.org/10.2337/dc25-2379) | `sources/article.xml` | Obtain the authorized article file or figure from the publisher. | manual access | 1 |
| [Open source](https://doi.org/10.2337/dc25-2379) | `figures/dc252379F0GA.jpg` | Obtain the authorized article file or figure from the publisher. | manual access | 1 |
| [Open source](https://doi.org/10.2337/dc25-2379) | `figures/dc252379f1.jpg` | Obtain the authorized article file or figure from the publisher. | manual access | 1 |
| [Open source](https://doi.org/10.2337/dc25-2379) | `figures/dc252379f2.jpg` | Obtain the authorized article file or figure from the publisher. | manual access | 1 |
| [Open source](https://www.anzctr.org.au/Trial/Registration/TrialReview.aspx?ACTRN=12624000111572) | `records/Registry-ACTRN12624000111572.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://ndownloader.figshare.com/files/59090435) | `raw/supplements/Supplementary_appendix_TIRTLE_diabetes_care.pdf` | Download this PDF from Figshare. | PDF downloaded and converted | 3 |
| [Open source](https://ndownloader.figshare.com/files/59090438) | `raw/supplements/TIRTLE_protocol_supplement.pdf` | Download this PDF from Figshare. | PDF downloaded and converted | 17 |

### Export notes

- Select the two PDF files in [Figshare](https://doi.org/10.2337/figshare.30455297.v1). For ACTRN12624000111572 save the complete public trial record as UTF-8 text. The two PDFs give two Markdown files and 18 PNG files.

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `figures/dc252379F0GA.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/dc252379f1.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/dc252379f2.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `records/Registry-ACTRN12624000111572.txt` | TXT | Direct export |
| `supplements/Supplementary_appendix_TIRTLE_diabetes_care__refine/page-0006-region-01.png` | PNG | Convert Supplementary_appendix_TIRTLE_diabetes_care.pdf · page=6, tile_index=[0, 0] |
| `supplements/Supplementary_appendix_TIRTLE_diabetes_care__refine/page-0007-region-01.png` | PNG | Convert Supplementary_appendix_TIRTLE_diabetes_care.pdf · page=7, tile_index=[0, 0] |
| `supplements/Supplementary_appendix_TIRTLE_diabetes_care__refine/content.md` | MD | Convert Supplementary_appendix_TIRTLE_diabetes_care.pdf |
| `supplements/TIRTLE_protocol_supplement__refine/page-0002-region-01.png` | PNG | Convert TIRTLE_protocol_supplement.pdf · page=2, tile_index=[0, 0] |
| `supplements/TIRTLE_protocol_supplement__refine/page-0002-region-02.png` | PNG | Convert TIRTLE_protocol_supplement.pdf · page=2, tile_index=[0, 0] |
| `supplements/TIRTLE_protocol_supplement__refine/page-0003-region-01.png` | PNG | Convert TIRTLE_protocol_supplement.pdf · page=3, tile_index=[0, 0] |
| `supplements/TIRTLE_protocol_supplement__refine/page-0004-region-01.png` | PNG | Convert TIRTLE_protocol_supplement.pdf · page=4, tile_index=[0, 0] |
| `supplements/TIRTLE_protocol_supplement__refine/page-0008-region-01.png` | PNG | Convert TIRTLE_protocol_supplement.pdf · page=8, tile_index=[0, 0] |
| `supplements/TIRTLE_protocol_supplement__refine/page-0008-region-02.png` | PNG | Convert TIRTLE_protocol_supplement.pdf · page=8, tile_index=[0, 0] |
| `supplements/TIRTLE_protocol_supplement__refine/page-0009-region-01.png` | PNG | Convert TIRTLE_protocol_supplement.pdf · page=9, tile_index=[0, 0] |
| `supplements/TIRTLE_protocol_supplement__refine/page-0010-region-01.png` | PNG | Convert TIRTLE_protocol_supplement.pdf · page=10, tile_index=[0, 0] |
| `supplements/TIRTLE_protocol_supplement__refine/page-0018-region-01.png` | PNG | Convert TIRTLE_protocol_supplement.pdf · page=18, tile_index=[0, 0] |
| `supplements/TIRTLE_protocol_supplement__refine/page-0020-region-01.png` | PNG | Convert TIRTLE_protocol_supplement.pdf · page=20, tile_index=[0, 0] |
| `supplements/TIRTLE_protocol_supplement__refine/page-0021-region-01.png` | PNG | Convert TIRTLE_protocol_supplement.pdf · page=21, tile_index=[0, 0] |
| `supplements/TIRTLE_protocol_supplement__refine/page-0026-region-01.png` | PNG | Convert TIRTLE_protocol_supplement.pdf · page=26, tile_index=[0, 0] |
| `supplements/TIRTLE_protocol_supplement__refine/page-0027-region-01.png` | PNG | Convert TIRTLE_protocol_supplement.pdf · page=27, tile_index=[0, 0] |
| `supplements/TIRTLE_protocol_supplement__refine/page-0036-region-01.png` | PNG | Convert TIRTLE_protocol_supplement.pdf · page=36, tile_index=[0, 0] |
| `supplements/TIRTLE_protocol_supplement__refine/page-0040-region-01.png` | PNG | Convert TIRTLE_protocol_supplement.pdf · page=40, tile_index=[0, 0] |
| `supplements/TIRTLE_protocol_supplement__refine/page-0042-region-01.png` | PNG | Convert TIRTLE_protocol_supplement.pdf · page=42, tile_index=[0, 0] |
| `supplements/TIRTLE_protocol_supplement__refine/content.md` | MD | Convert TIRTLE_protocol_supplement.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C012 --input downloads/C012 --out runs/C012
```

Expect `C012: 25/25 files ready`. Give your agent only `runs/C012/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
