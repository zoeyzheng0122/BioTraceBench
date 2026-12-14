# C008 · Study materials

Patient-reported outcomes with trastuzumab deruxtecan in hormone receptor-positive, HER2-low or HER2-ultralow metastatic breast cancer: results from the randomized DESTINY-Breast06 trial

[Article](https://doi.org/10.1016/j.esmoop.2025.105082) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**81 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C008/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12167881/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 1 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT04494425) | `records/NCT04494425.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12167881.1/gr1.jpg) | `figures/gr1.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12167881.1/gr2.jpg) | `figures/gr2.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12167881.1/gr3.jpg) | `figures/gr3.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12167881.1/gr4.jpg) | `figures/gr4.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12167881.1/mmc1.docx) | `raw/supplements/mmc1.docx` | Save the named file. | source listed, live access untested | 75 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/NCT04494425.json` | JSON | Direct export |
| `figures/gr1.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/gr2.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/gr3.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/gr4.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `supplements/mmc1__refine/asset-image1.png` | PNG | Convert mmc1.docx · office_member=word/media/image1.png, frame=0, tile_index=[0, 0] |
| `supplements/mmc1__refine/asset-image2-tile-1-1.png` | PNG | Convert mmc1.docx · office_member=word/media/image2.png, frame=0, tile_index=[0, 0] |
| `supplements/mmc1__refine/asset-image2-tile-1-2.png` | PNG | Convert mmc1.docx · office_member=word/media/image2.png, frame=0, tile_index=[1, 0] |
| `supplements/mmc1__refine/asset-image2-tile-1-3.png` | PNG | Convert mmc1.docx · office_member=word/media/image2.png, frame=0, tile_index=[2, 0] |
| `supplements/mmc1__refine/asset-image2-tile-1-4.png` | PNG | Convert mmc1.docx · office_member=word/media/image2.png, frame=0, tile_index=[3, 0] |
| `supplements/mmc1__refine/asset-image2-tile-1-5.png` | PNG | Convert mmc1.docx · office_member=word/media/image2.png, frame=0, tile_index=[4, 0] |
| `supplements/mmc1__refine/asset-image2-tile-2-1.png` | PNG | Convert mmc1.docx · office_member=word/media/image2.png, frame=0, tile_index=[0, 1] |
| `supplements/mmc1__refine/asset-image2-tile-2-2.png` | PNG | Convert mmc1.docx · office_member=word/media/image2.png, frame=0, tile_index=[1, 1] |
| `supplements/mmc1__refine/asset-image2-tile-2-3.png` | PNG | Convert mmc1.docx · office_member=word/media/image2.png, frame=0, tile_index=[2, 1] |
| `supplements/mmc1__refine/asset-image2-tile-2-4.png` | PNG | Convert mmc1.docx · office_member=word/media/image2.png, frame=0, tile_index=[3, 1] |
| `supplements/mmc1__refine/asset-image2-tile-2-5.png` | PNG | Convert mmc1.docx · office_member=word/media/image2.png, frame=0, tile_index=[4, 1] |
| `supplements/mmc1__refine/asset-image2-tile-3-1.png` | PNG | Convert mmc1.docx · office_member=word/media/image2.png, frame=0, tile_index=[0, 2] |
| `supplements/mmc1__refine/asset-image2-tile-3-2.png` | PNG | Convert mmc1.docx · office_member=word/media/image2.png, frame=0, tile_index=[1, 2] |
| `supplements/mmc1__refine/asset-image2-tile-3-3.png` | PNG | Convert mmc1.docx · office_member=word/media/image2.png, frame=0, tile_index=[2, 2] |
| `supplements/mmc1__refine/asset-image2-tile-3-4.png` | PNG | Convert mmc1.docx · office_member=word/media/image2.png, frame=0, tile_index=[3, 2] |
| `supplements/mmc1__refine/asset-image2-tile-3-5.png` | PNG | Convert mmc1.docx · office_member=word/media/image2.png, frame=0, tile_index=[4, 2] |
| `supplements/mmc1__refine/asset-image2-tile-4-1.png` | PNG | Convert mmc1.docx · office_member=word/media/image2.png, frame=0, tile_index=[0, 3] |
| `supplements/mmc1__refine/asset-image2-tile-4-2.png` | PNG | Convert mmc1.docx · office_member=word/media/image2.png, frame=0, tile_index=[1, 3] |
| `supplements/mmc1__refine/asset-image2-tile-4-3.png` | PNG | Convert mmc1.docx · office_member=word/media/image2.png, frame=0, tile_index=[2, 3] |
| `supplements/mmc1__refine/asset-image2-tile-4-4.png` | PNG | Convert mmc1.docx · office_member=word/media/image2.png, frame=0, tile_index=[3, 3] |
| `supplements/mmc1__refine/asset-image2-tile-4-5.png` | PNG | Convert mmc1.docx · office_member=word/media/image2.png, frame=0, tile_index=[4, 3] |
| `supplements/mmc1__refine/asset-image2-tile-5-1.png` | PNG | Convert mmc1.docx · office_member=word/media/image2.png, frame=0, tile_index=[0, 4] |
| `supplements/mmc1__refine/asset-image2-tile-5-2.png` | PNG | Convert mmc1.docx · office_member=word/media/image2.png, frame=0, tile_index=[1, 4] |
| `supplements/mmc1__refine/asset-image2-tile-5-3.png` | PNG | Convert mmc1.docx · office_member=word/media/image2.png, frame=0, tile_index=[2, 4] |
| `supplements/mmc1__refine/asset-image2-tile-5-4.png` | PNG | Convert mmc1.docx · office_member=word/media/image2.png, frame=0, tile_index=[3, 4] |
| `supplements/mmc1__refine/asset-image2-tile-5-5.png` | PNG | Convert mmc1.docx · office_member=word/media/image2.png, frame=0, tile_index=[4, 4] |
| `supplements/mmc1__refine/asset-image3-tile-1-1.png` | PNG | Convert mmc1.docx · office_member=word/media/image3.png, frame=0, tile_index=[0, 0] |
| `supplements/mmc1__refine/asset-image3-tile-1-2.png` | PNG | Convert mmc1.docx · office_member=word/media/image3.png, frame=0, tile_index=[1, 0] |
| `supplements/mmc1__refine/asset-image3-tile-1-3.png` | PNG | Convert mmc1.docx · office_member=word/media/image3.png, frame=0, tile_index=[2, 0] |
| `supplements/mmc1__refine/asset-image3-tile-1-4.png` | PNG | Convert mmc1.docx · office_member=word/media/image3.png, frame=0, tile_index=[3, 0] |
| `supplements/mmc1__refine/asset-image3-tile-2-1.png` | PNG | Convert mmc1.docx · office_member=word/media/image3.png, frame=0, tile_index=[0, 1] |
| `supplements/mmc1__refine/asset-image3-tile-2-2.png` | PNG | Convert mmc1.docx · office_member=word/media/image3.png, frame=0, tile_index=[1, 1] |
| `supplements/mmc1__refine/asset-image3-tile-2-3.png` | PNG | Convert mmc1.docx · office_member=word/media/image3.png, frame=0, tile_index=[2, 1] |
| `supplements/mmc1__refine/asset-image3-tile-2-4.png` | PNG | Convert mmc1.docx · office_member=word/media/image3.png, frame=0, tile_index=[3, 1] |
| `supplements/mmc1__refine/asset-image3-tile-3-1.png` | PNG | Convert mmc1.docx · office_member=word/media/image3.png, frame=0, tile_index=[0, 2] |
| `supplements/mmc1__refine/asset-image3-tile-3-2.png` | PNG | Convert mmc1.docx · office_member=word/media/image3.png, frame=0, tile_index=[1, 2] |
| `supplements/mmc1__refine/asset-image3-tile-3-3.png` | PNG | Convert mmc1.docx · office_member=word/media/image3.png, frame=0, tile_index=[2, 2] |
| `supplements/mmc1__refine/asset-image3-tile-3-4.png` | PNG | Convert mmc1.docx · office_member=word/media/image3.png, frame=0, tile_index=[3, 2] |
| `supplements/mmc1__refine/asset-image3-tile-4-1.png` | PNG | Convert mmc1.docx · office_member=word/media/image3.png, frame=0, tile_index=[0, 3] |
| `supplements/mmc1__refine/asset-image3-tile-4-2.png` | PNG | Convert mmc1.docx · office_member=word/media/image3.png, frame=0, tile_index=[1, 3] |
| `supplements/mmc1__refine/asset-image3-tile-4-3.png` | PNG | Convert mmc1.docx · office_member=word/media/image3.png, frame=0, tile_index=[2, 3] |
| `supplements/mmc1__refine/asset-image3-tile-4-4.png` | PNG | Convert mmc1.docx · office_member=word/media/image3.png, frame=0, tile_index=[3, 3] |
| `supplements/mmc1__refine/asset-image3-tile-5-1.png` | PNG | Convert mmc1.docx · office_member=word/media/image3.png, frame=0, tile_index=[0, 4] |
| `supplements/mmc1__refine/asset-image3-tile-5-2.png` | PNG | Convert mmc1.docx · office_member=word/media/image3.png, frame=0, tile_index=[1, 4] |
| `supplements/mmc1__refine/asset-image3-tile-5-3.png` | PNG | Convert mmc1.docx · office_member=word/media/image3.png, frame=0, tile_index=[2, 4] |
| `supplements/mmc1__refine/asset-image3-tile-5-4.png` | PNG | Convert mmc1.docx · office_member=word/media/image3.png, frame=0, tile_index=[3, 4] |
| `supplements/mmc1__refine/asset-image4-tile-1-1.png` | PNG | Convert mmc1.docx · office_member=word/media/image4.png, frame=0, tile_index=[0, 0] |
| `supplements/mmc1__refine/asset-image4-tile-1-2.png` | PNG | Convert mmc1.docx · office_member=word/media/image4.png, frame=0, tile_index=[1, 0] |
| `supplements/mmc1__refine/asset-image4-tile-1-3.png` | PNG | Convert mmc1.docx · office_member=word/media/image4.png, frame=0, tile_index=[2, 0] |
| `supplements/mmc1__refine/asset-image4-tile-1-4.png` | PNG | Convert mmc1.docx · office_member=word/media/image4.png, frame=0, tile_index=[3, 0] |
| `supplements/mmc1__refine/asset-image4-tile-1-5.png` | PNG | Convert mmc1.docx · office_member=word/media/image4.png, frame=0, tile_index=[4, 0] |
| `supplements/mmc1__refine/asset-image4-tile-2-1.png` | PNG | Convert mmc1.docx · office_member=word/media/image4.png, frame=0, tile_index=[0, 1] |
| `supplements/mmc1__refine/asset-image4-tile-2-2.png` | PNG | Convert mmc1.docx · office_member=word/media/image4.png, frame=0, tile_index=[1, 1] |
| `supplements/mmc1__refine/asset-image4-tile-2-3.png` | PNG | Convert mmc1.docx · office_member=word/media/image4.png, frame=0, tile_index=[2, 1] |
| `supplements/mmc1__refine/asset-image4-tile-2-4.png` | PNG | Convert mmc1.docx · office_member=word/media/image4.png, frame=0, tile_index=[3, 1] |
| `supplements/mmc1__refine/asset-image4-tile-2-5.png` | PNG | Convert mmc1.docx · office_member=word/media/image4.png, frame=0, tile_index=[4, 1] |
| `supplements/mmc1__refine/asset-image4-tile-3-1.png` | PNG | Convert mmc1.docx · office_member=word/media/image4.png, frame=0, tile_index=[0, 2] |
| `supplements/mmc1__refine/asset-image4-tile-3-2.png` | PNG | Convert mmc1.docx · office_member=word/media/image4.png, frame=0, tile_index=[1, 2] |
| `supplements/mmc1__refine/asset-image4-tile-3-3.png` | PNG | Convert mmc1.docx · office_member=word/media/image4.png, frame=0, tile_index=[2, 2] |
| `supplements/mmc1__refine/asset-image4-tile-3-4.png` | PNG | Convert mmc1.docx · office_member=word/media/image4.png, frame=0, tile_index=[3, 2] |
| `supplements/mmc1__refine/asset-image4-tile-3-5.png` | PNG | Convert mmc1.docx · office_member=word/media/image4.png, frame=0, tile_index=[4, 2] |
| `supplements/mmc1__refine/asset-image4-tile-4-1.png` | PNG | Convert mmc1.docx · office_member=word/media/image4.png, frame=0, tile_index=[0, 3] |
| `supplements/mmc1__refine/asset-image4-tile-4-2.png` | PNG | Convert mmc1.docx · office_member=word/media/image4.png, frame=0, tile_index=[1, 3] |
| `supplements/mmc1__refine/asset-image4-tile-4-3.png` | PNG | Convert mmc1.docx · office_member=word/media/image4.png, frame=0, tile_index=[2, 3] |
| `supplements/mmc1__refine/asset-image4-tile-4-4.png` | PNG | Convert mmc1.docx · office_member=word/media/image4.png, frame=0, tile_index=[3, 3] |
| `supplements/mmc1__refine/asset-image4-tile-4-5.png` | PNG | Convert mmc1.docx · office_member=word/media/image4.png, frame=0, tile_index=[4, 3] |
| `supplements/mmc1__refine/asset-image4-tile-5-1.png` | PNG | Convert mmc1.docx · office_member=word/media/image4.png, frame=0, tile_index=[0, 4] |
| `supplements/mmc1__refine/asset-image4-tile-5-2.png` | PNG | Convert mmc1.docx · office_member=word/media/image4.png, frame=0, tile_index=[1, 4] |
| `supplements/mmc1__refine/asset-image4-tile-5-3.png` | PNG | Convert mmc1.docx · office_member=word/media/image4.png, frame=0, tile_index=[2, 4] |
| `supplements/mmc1__refine/asset-image4-tile-5-4.png` | PNG | Convert mmc1.docx · office_member=word/media/image4.png, frame=0, tile_index=[3, 4] |
| `supplements/mmc1__refine/asset-image4-tile-5-5.png` | PNG | Convert mmc1.docx · office_member=word/media/image4.png, frame=0, tile_index=[4, 4] |
| `supplements/mmc1__refine/asset-image5.png` | PNG | Convert mmc1.docx · office_member=word/media/image5.png, frame=0, tile_index=[0, 0] |
| `supplements/mmc1__refine/asset-image6.png` | PNG | Convert mmc1.docx · office_member=word/media/image6.png, frame=0, tile_index=[0, 0] |
| `supplements/mmc1__refine/asset-image7.png` | PNG | Convert mmc1.docx · office_member=word/media/image7.png, frame=0, tile_index=[0, 0] |
| `supplements/mmc1__refine/content.md` | MD | Convert mmc1.docx |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C008 --input downloads/C008 --out runs/C008
```

Expect `C008: 81/81 files ready`. Give your agent only `runs/C008/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
