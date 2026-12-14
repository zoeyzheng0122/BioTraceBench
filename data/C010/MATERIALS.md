# C010 · Study materials

MONETTE: A Randomized Phase II Study of Ceralasertib plus Durvalumab or Ceralasertib Monotherapy in Patients with Advanced Melanoma Resistant to PD-(L)1 Inhibition Ceralasertib ± Durvalumab in PD-(L)1–Resistant Melanoma

[Article](https://doi.org/10.1158/1078-0432.CCR-25-3951) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**21 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C010/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13376886/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT05061134) | `records/ClinicalTrials-NCT05061134.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13376886.1/ccr-25-3951_f1.jpg) | `figures/ccr-25-3951_f1.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13376886.1/ccr-25-3951_f2.jpg) | `figures/ccr-25-3951_f2.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13376886.1/ccr-25-3951_f3.jpg) | `figures/ccr-25-3951_f3.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13376886.1/ccr-25-3951_figures_s1-s11_supps1-11.docx) | `raw/supplements/ccr-25-3951_figures_s1-s11_supps1-11.docx` | Save the named file. | source listed, live access untested | 13 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13376886.1/ccr-25-3951_supplementary_methods_1_suppsm_1.docx) | `raw/supplements/ccr-25-3951_supplementary_methods_1_suppsm_1.docx` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13376886.1/ccr-25-3951_tables_s1-s10_suppst1-10.docx) | `raw/supplements/ccr-25-3951_tables_s1-s10_suppst1-10.docx` | Save the named file. | source listed, live access untested | 1 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/ClinicalTrials-NCT05061134.json` | JSON | Direct export |
| `figures/captions.txt` | TXT | Extract from XML |
| `figures/ccr-25-3951_f1.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ccr-25-3951_f2.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ccr-25-3951_f3.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `supplements/ccr-25-3951_figures_s1-s11_supps1-11__refine/asset-image1.png` | PNG | Convert ccr-25-3951_figures_s1-s11_supps1-11.docx · office_member=word/media/image1.jpeg, frame=0, tile_index=[0, 0] |
| `supplements/ccr-25-3951_figures_s1-s11_supps1-11__refine/asset-image2.png` | PNG | Convert ccr-25-3951_figures_s1-s11_supps1-11.docx · office_member=word/media/image2.jpeg, frame=0, tile_index=[0, 0] |
| `supplements/ccr-25-3951_figures_s1-s11_supps1-11__refine/asset-image3.png` | PNG | Convert ccr-25-3951_figures_s1-s11_supps1-11.docx · office_member=word/media/image3.jpeg, frame=0, tile_index=[0, 0] |
| `supplements/ccr-25-3951_figures_s1-s11_supps1-11__refine/asset-image4.png` | PNG | Convert ccr-25-3951_figures_s1-s11_supps1-11.docx · office_member=word/media/image4.jpeg, frame=0, tile_index=[0, 0] |
| `supplements/ccr-25-3951_figures_s1-s11_supps1-11__refine/asset-image5.png` | PNG | Convert ccr-25-3951_figures_s1-s11_supps1-11.docx · office_member=word/media/image5.jpeg, frame=0, tile_index=[0, 0] |
| `supplements/ccr-25-3951_figures_s1-s11_supps1-11__refine/asset-image6.png` | PNG | Convert ccr-25-3951_figures_s1-s11_supps1-11.docx · office_member=word/media/image6.png, frame=0, tile_index=[0, 0] |
| `supplements/ccr-25-3951_figures_s1-s11_supps1-11__refine/asset-image7.png` | PNG | Convert ccr-25-3951_figures_s1-s11_supps1-11.docx · office_member=word/media/image7.jpeg, frame=0, tile_index=[0, 0] |
| `supplements/ccr-25-3951_figures_s1-s11_supps1-11__refine/asset-image8.png` | PNG | Convert ccr-25-3951_figures_s1-s11_supps1-11.docx · office_member=word/media/image8.jpeg, frame=0, tile_index=[0, 0] |
| `supplements/ccr-25-3951_figures_s1-s11_supps1-11__refine/asset-image9.png` | PNG | Convert ccr-25-3951_figures_s1-s11_supps1-11.docx · office_member=word/media/image9.jpeg, frame=0, tile_index=[0, 0] |
| `supplements/ccr-25-3951_figures_s1-s11_supps1-11__refine/asset-image10.png` | PNG | Convert ccr-25-3951_figures_s1-s11_supps1-11.docx · office_member=word/media/image10.jpeg, frame=0, tile_index=[0, 0] |
| `supplements/ccr-25-3951_figures_s1-s11_supps1-11__refine/asset-image11.png` | PNG | Convert ccr-25-3951_figures_s1-s11_supps1-11.docx · office_member=word/media/image11.png, frame=0, tile_index=[0, 0] |
| `supplements/ccr-25-3951_figures_s1-s11_supps1-11__refine/asset-image12.png` | PNG | Convert ccr-25-3951_figures_s1-s11_supps1-11.docx · office_member=word/media/image12.png, frame=0, tile_index=[0, 0] |
| `supplements/ccr-25-3951_figures_s1-s11_supps1-11__refine/content.md` | MD | Convert ccr-25-3951_figures_s1-s11_supps1-11.docx |
| `supplements/ccr-25-3951_supplementary_methods_1_suppsm_1__refine/content.md` | MD | Convert ccr-25-3951_supplementary_methods_1_suppsm_1.docx |
| `supplements/ccr-25-3951_tables_s1-s10_suppst1-10__refine/content.md` | MD | Convert ccr-25-3951_tables_s1-s10_suppst1-10.docx |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C010 --input downloads/C010 --out runs/C010
```

Expect `C010: 21/21 files ready`. Give your agent only `runs/C010/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
