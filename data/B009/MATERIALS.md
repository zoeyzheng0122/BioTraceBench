# B009 · Study materials

Imbalanced chromatin distribution in cellular senescence specifies paraspeckle dynamics

[Article](https://doi.org/10.1186/s13059-025-03757-6) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**21 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B009/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://api.figshare.com/v2/articles/29955509) | `records/Figshare-m9.figshare.29955509-record.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12406609/fullTextXML?format=xml) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://api.figshare.com/v2/articles/29955509) | `records/Figshare-m9.figshare.29955509-record.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12406609.1/13059_2025_3757_Fig1_HTML.jpg) | `figures/13059_2025_3757_Fig1_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12406609.1/13059_2025_3757_Fig2_HTML.jpg) | `figures/13059_2025_3757_Fig2_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12406609.1/13059_2025_3757_MOESM1_ESM.docx) | `raw/supplements/13059_2025_3757_MOESM1_ESM.docx` | Save the named file. | source listed, live access untested | 15 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/Figshare-m9.figshare.29955509-record.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `records/Figshare-m9.figshare.29955509-record.json` | JSON | Direct export |
| `figures/13059_2025_3757_Fig1_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/13059_2025_3757_Fig2_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/captions.txt` | TXT | Extract from XML |
| `supplements/13059_2025_3757_MOESM1_ESM__refine/asset-image1.png` | PNG | Convert 13059_2025_3757_MOESM1_ESM.docx · office_member=word/media/image1.png, frame=0, tile_index=[0, 0] |
| `supplements/13059_2025_3757_MOESM1_ESM__refine/asset-image2.png` | PNG | Convert 13059_2025_3757_MOESM1_ESM.docx · office_member=word/media/image2.png, frame=0, tile_index=[0, 0] |
| `supplements/13059_2025_3757_MOESM1_ESM__refine/asset-image3.png` | PNG | Convert 13059_2025_3757_MOESM1_ESM.docx · office_member=word/media/image3.png, frame=0, tile_index=[0, 0] |
| `supplements/13059_2025_3757_MOESM1_ESM__refine/asset-image4.png` | PNG | Convert 13059_2025_3757_MOESM1_ESM.docx · office_member=word/media/image4.png, frame=0, tile_index=[0, 0] |
| `supplements/13059_2025_3757_MOESM1_ESM__refine/asset-image5.png` | PNG | Convert 13059_2025_3757_MOESM1_ESM.docx · office_member=word/media/image5.png, frame=0, tile_index=[0, 0] |
| `supplements/13059_2025_3757_MOESM1_ESM__refine/asset-image6.png` | PNG | Convert 13059_2025_3757_MOESM1_ESM.docx · office_member=word/media/image6.png, frame=0, tile_index=[0, 0] |
| `supplements/13059_2025_3757_MOESM1_ESM__refine/asset-image7.png` | PNG | Convert 13059_2025_3757_MOESM1_ESM.docx · office_member=word/media/image7.png, frame=0, tile_index=[0, 0] |
| `supplements/13059_2025_3757_MOESM1_ESM__refine/asset-image8.png` | PNG | Convert 13059_2025_3757_MOESM1_ESM.docx · office_member=word/media/image8.png, frame=0, tile_index=[0, 0] |
| `supplements/13059_2025_3757_MOESM1_ESM__refine/asset-image9.png` | PNG | Convert 13059_2025_3757_MOESM1_ESM.docx · office_member=word/media/image9.png, frame=0, tile_index=[0, 0] |
| `supplements/13059_2025_3757_MOESM1_ESM__refine/asset-image10.png` | PNG | Convert 13059_2025_3757_MOESM1_ESM.docx · office_member=word/media/image10.png, frame=0, tile_index=[0, 0] |
| `supplements/13059_2025_3757_MOESM1_ESM__refine/asset-image11.png` | PNG | Convert 13059_2025_3757_MOESM1_ESM.docx · office_member=word/media/image11.png, frame=0, tile_index=[0, 0] |
| `supplements/13059_2025_3757_MOESM1_ESM__refine/asset-image12.png` | PNG | Convert 13059_2025_3757_MOESM1_ESM.docx · office_member=word/media/image12.png, frame=0, tile_index=[0, 0] |
| `supplements/13059_2025_3757_MOESM1_ESM__refine/asset-image13.png` | PNG | Convert 13059_2025_3757_MOESM1_ESM.docx · office_member=word/media/image13.png, frame=0, tile_index=[0, 0] |
| `supplements/13059_2025_3757_MOESM1_ESM__refine/asset-image14.png` | PNG | Convert 13059_2025_3757_MOESM1_ESM.docx · office_member=word/media/image14.png, frame=0, tile_index=[0, 0] |
| `supplements/13059_2025_3757_MOESM1_ESM__refine/content.md` | MD | Convert 13059_2025_3757_MOESM1_ESM.docx |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B009 --input downloads/B009 --out runs/B009
```

Expect `B009: 21/21 files ready`. Give your agent only `runs/B009/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
