# C001 · Study materials

Adjuvant icotinib for resected EGFR-mutated stage II–IIIA non-small-cell lung cancer (ICTAN, GASTO1002): a randomized comparison study

[Article](https://doi.org/10.1038/s41392-025-02358-w) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**48 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C001/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12391381/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | manual access | 1 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT01996098) | `records/ClinicalTrials-NCT01996098.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12391381.1/41392_2025_2358_Fig1_HTML.jpg) | `figures/41392_2025_2358_Fig1_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12391381.1/41392_2025_2358_Fig2_HTML.jpg) | `figures/41392_2025_2358_Fig2_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12391381.1/41392_2025_2358_Fig3_HTML.jpg) | `figures/41392_2025_2358_Fig3_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12391381.1/41392_2025_2358_Fig4_HTML.jpg) | `figures/41392_2025_2358_Fig4_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12391381.1/41392_2025_2358_MOESM1_ESM.docx) | `raw/supplements/41392_2025_2358_MOESM1_ESM.docx` | Save the named file. | source listed, live access untested | 39 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12391381/supplementaryFiles) | `raw/supplements/41392_2025_2358_MOESM2_ESM.docx` | Extract the named file from the archive. | source listed, live access untested | 2 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12391381.1/41392_2025_2358_MOESM3_ESM.docx) | `raw/supplements/41392_2025_2358_MOESM3_ESM.docx` | Save the named file. | source listed, live access untested | 1 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/ClinicalTrials-NCT01996098.json` | JSON | Direct export |
| `figures/41392_2025_2358_Fig1_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41392_2025_2358_Fig2_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41392_2025_2358_Fig3_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41392_2025_2358_Fig4_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image1-tile-1-1.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image1.png, frame=0, tile_index=[0, 0] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image1-tile-1-2.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image1.png, frame=0, tile_index=[1, 0] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image1-tile-1-3.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image1.png, frame=0, tile_index=[2, 0] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image1-tile-2-1.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image1.png, frame=0, tile_index=[0, 1] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image1-tile-2-2.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image1.png, frame=0, tile_index=[1, 1] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image1-tile-2-3.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image1.png, frame=0, tile_index=[2, 1] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image2-tile-1-1.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image2.png, frame=0, tile_index=[0, 0] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image2-tile-1-2.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image2.png, frame=0, tile_index=[1, 0] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image2-tile-1-3.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image2.png, frame=0, tile_index=[2, 0] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image2-tile-2-1.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image2.png, frame=0, tile_index=[0, 1] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image2-tile-2-2.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image2.png, frame=0, tile_index=[1, 1] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image2-tile-3-1.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image2.png, frame=0, tile_index=[0, 2] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image2-tile-3-2.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image2.png, frame=0, tile_index=[1, 2] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image2-tile-3-3.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image2.png, frame=0, tile_index=[2, 2] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image3-tile-1-1.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image3.png, frame=0, tile_index=[0, 0] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image3-tile-1-2.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image3.png, frame=0, tile_index=[1, 0] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image3-tile-1-3.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image3.png, frame=0, tile_index=[2, 0] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image3-tile-2-1.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image3.png, frame=0, tile_index=[0, 1] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image3-tile-2-2.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image3.png, frame=0, tile_index=[1, 1] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image3-tile-2-3.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image3.png, frame=0, tile_index=[2, 1] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image4-tile-1-1.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image4.png, frame=0, tile_index=[0, 0] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image4-tile-1-2.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image4.png, frame=0, tile_index=[1, 0] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image4-tile-1-3.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image4.png, frame=0, tile_index=[2, 0] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image4-tile-2-1.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image4.png, frame=0, tile_index=[0, 1] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image4-tile-2-2.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image4.png, frame=0, tile_index=[1, 1] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image4-tile-2-3.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image4.png, frame=0, tile_index=[2, 1] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image5-tile-1-1.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image5.png, frame=0, tile_index=[0, 0] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image5-tile-1-2.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image5.png, frame=0, tile_index=[1, 0] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image5-tile-1-3.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image5.png, frame=0, tile_index=[2, 0] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image5-tile-2-1.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image5.png, frame=0, tile_index=[0, 1] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image5-tile-2-2.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image5.png, frame=0, tile_index=[1, 1] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image5-tile-2-3.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image5.png, frame=0, tile_index=[2, 1] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image5-tile-3-1.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image5.png, frame=0, tile_index=[0, 2] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image5-tile-3-2.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image5.png, frame=0, tile_index=[1, 2] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image5-tile-3-3.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image5.png, frame=0, tile_index=[2, 2] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image5-tile-4-1.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image5.png, frame=0, tile_index=[0, 3] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image5-tile-4-2.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image5.png, frame=0, tile_index=[1, 3] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/asset-image5-tile-4-3.png` | PNG | Convert 41392_2025_2358_MOESM1_ESM.docx · office_member=word/media/image5.png, frame=0, tile_index=[2, 3] |
| `supplements/41392_2025_2358_MOESM1_ESM__refine/content.md` | MD | Convert 41392_2025_2358_MOESM1_ESM.docx |
| `supplements/41392_2025_2358_MOESM2_ESM__refine/asset-image1.png` | PNG | Convert 41392_2025_2358_MOESM2_ESM.docx · office_member=word/media/image1.wmf, frame=0, tile_index=[0, 0] |
| `supplements/41392_2025_2358_MOESM2_ESM__refine/content.md` | MD | Convert 41392_2025_2358_MOESM2_ESM.docx |
| `supplements/41392_2025_2358_MOESM3_ESM__refine/content.md` | MD | Convert 41392_2025_2358_MOESM3_ESM.docx |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C001 --input downloads/C001 --out runs/C001
```

Expect `C001: 48/48 files ready`. Give your agent only `runs/C001/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
