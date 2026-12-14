# C003 · Study materials

Orelabrutinib versus chemoimmunotherapy in treatment-naïve chronic lymphocytic leukemia/small lymphocytic lymphoma: a randomized, phase 3 trial

[Article](https://doi.org/10.1038/s41392-026-02818-x) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**51 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C003/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13334029/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT04578613) | `records/ClinicalTrials-NCT04578613.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13334029.1/41392_2026_2818_Fig1_HTML.jpg) | `figures/41392_2026_2818_Fig1_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13334029.1/41392_2026_2818_Fig2_HTML.jpg) | `figures/41392_2026_2818_Fig2_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13334029.1/41392_2026_2818_Fig3_HTML.jpg) | `figures/41392_2026_2818_Fig3_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13334029.1/41392_2026_2818_MOESM1_ESM.docx) | `raw/supplements/41392_2026_2818_MOESM1_ESM.docx` | Save the named file. | source listed, live access untested | 40 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13334029.1/41392_2026_2818_MOESM2_ESM.docx) | `raw/supplements/41392_2026_2818_MOESM2_ESM.docx` | Save the named file. | source listed, live access untested | 3 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13334029.1/41392_2026_2818_MOESM3_ESM.docx) | `raw/supplements/41392_2026_2818_MOESM3_ESM.docx` | Save the named file. | source listed, live access untested | 2 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/ClinicalTrials-NCT04578613.json` | JSON | Direct export |
| `figures/41392_2026_2818_Fig1_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41392_2026_2818_Fig2_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41392_2026_2818_Fig3_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/captions.txt` | TXT | Extract from XML |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image1-tile-1-1.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image1.png, frame=0, tile_index=[0, 0] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image1-tile-1-2.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image1.png, frame=0, tile_index=[1, 0] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image1-tile-2-1.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image1.png, frame=0, tile_index=[0, 1] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image1-tile-2-2.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image1.png, frame=0, tile_index=[1, 1] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image2-tile-1-1.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image2.png, frame=0, tile_index=[0, 0] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image2-tile-1-2.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image2.png, frame=0, tile_index=[1, 0] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image2-tile-1-3.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image2.png, frame=0, tile_index=[2, 0] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image2-tile-2-1.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image2.png, frame=0, tile_index=[0, 1] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image2-tile-2-2.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image2.png, frame=0, tile_index=[1, 1] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image2-tile-2-3.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image2.png, frame=0, tile_index=[2, 1] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image2-tile-3-1.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image2.png, frame=0, tile_index=[0, 2] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image2-tile-3-2.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image2.png, frame=0, tile_index=[1, 2] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image2-tile-3-3.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image2.png, frame=0, tile_index=[2, 2] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image3-tile-1-1.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image3.png, frame=0, tile_index=[0, 0] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image3-tile-1-2.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image3.png, frame=0, tile_index=[1, 0] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image3-tile-2-1.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image3.png, frame=0, tile_index=[0, 1] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image3-tile-2-2.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image3.png, frame=0, tile_index=[1, 1] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image4-tile-1-1.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image4.png, frame=0, tile_index=[0, 0] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image4-tile-1-2.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image4.png, frame=0, tile_index=[1, 0] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image5-tile-1-1.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image5.png, frame=0, tile_index=[0, 0] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image5-tile-1-2.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image5.png, frame=0, tile_index=[1, 0] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image5-tile-1-3.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image5.png, frame=0, tile_index=[2, 0] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image5-tile-1-4.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image5.png, frame=0, tile_index=[3, 0] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image5-tile-2-1.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image5.png, frame=0, tile_index=[0, 1] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image5-tile-2-2.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image5.png, frame=0, tile_index=[1, 1] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image5-tile-2-3.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image5.png, frame=0, tile_index=[2, 1] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image5-tile-2-4.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image5.png, frame=0, tile_index=[3, 1] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image5-tile-3-1.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image5.png, frame=0, tile_index=[0, 2] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image5-tile-3-2.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image5.png, frame=0, tile_index=[1, 2] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image5-tile-3-3.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image5.png, frame=0, tile_index=[2, 2] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image5-tile-3-4.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image5.png, frame=0, tile_index=[3, 2] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image5-tile-4-1.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image5.png, frame=0, tile_index=[0, 3] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image5-tile-4-2.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image5.png, frame=0, tile_index=[1, 3] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image5-tile-4-3.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image5.png, frame=0, tile_index=[2, 3] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image5-tile-4-4.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image5.png, frame=0, tile_index=[3, 3] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image6-tile-1-1.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image6.png, frame=0, tile_index=[0, 0] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image6-tile-1-2.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image6.png, frame=0, tile_index=[1, 0] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image6-tile-2-1.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image6.png, frame=0, tile_index=[0, 1] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/asset-image6-tile-2-2.png` | PNG | Convert 41392_2026_2818_MOESM1_ESM.docx · office_member=word/media/image6.png, frame=0, tile_index=[1, 1] |
| `supplements/41392_2026_2818_MOESM1_ESM__refine/content.md` | MD | Convert 41392_2026_2818_MOESM1_ESM.docx |
| `supplements/41392_2026_2818_MOESM2_ESM__refine/asset-image1.png` | PNG | Convert 41392_2026_2818_MOESM2_ESM.docx · office_member=word/media/image1.png, frame=0, tile_index=[0, 0] |
| `supplements/41392_2026_2818_MOESM2_ESM__refine/asset-image2.png` | PNG | Convert 41392_2026_2818_MOESM2_ESM.docx · office_member=word/media/image2.png, frame=0, tile_index=[0, 0] |
| `supplements/41392_2026_2818_MOESM2_ESM__refine/content.md` | MD | Convert 41392_2026_2818_MOESM2_ESM.docx |
| `supplements/41392_2026_2818_MOESM3_ESM__refine/asset-image1.png` | PNG | Convert 41392_2026_2818_MOESM3_ESM.docx · office_member=word/media/image1.png, frame=0, tile_index=[0, 0] |
| `supplements/41392_2026_2818_MOESM3_ESM__refine/content.md` | MD | Convert 41392_2026_2818_MOESM3_ESM.docx |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C003 --input downloads/C003 --out runs/C003
```

Expect `C003: 51/51 files ready`. Give your agent only `runs/C003/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
