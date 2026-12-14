# C045 · Study materials

Effects of lemborexant and zolpidem on sleep electroencephalography in older adults with insomnia: a randomized trial

[Article](https://doi.org/10.1093/sleepadvances/zpag017) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**19 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C045/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13116325/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 1 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT02783729) | `records/NCT02783729.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7a86/13116325/9bcf988e6e27/ineq01.gif) | `raw/figures/ineq01.gif` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/7a86/13116325/7a7910f0f859/ineq02.gif) | `raw/figures/ineq02.gif` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13116325.1/zpag017f1.jpg) | `figures/zpag017f1.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13116325.1/zpag017f2.jpg) | `figures/zpag017f2.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13116325.1/zpag017f3.jpg) | `figures/zpag017f3.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13116325.1/zpag017f4.jpg) | `figures/zpag017f4.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13116325.1/zpag017f5.jpg) | `figures/zpag017f5.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13116325.1/supplemental_2_13_26_zpag017.docx) | `raw/supplements/supplemental_2_13_26_zpag017.docx` | Save the named file. | source listed, live access untested | 10 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/NCT02783729.json` | JSON | Direct export |
| `figures/ineq01.png` | PNG | Convert ineq01.gif · frame=0, tile_index=[0, 0] |
| `figures/ineq02.png` | PNG | Convert ineq02.gif · frame=0, tile_index=[0, 0] |
| `figures/zpag017f1.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/zpag017f2.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/zpag017f3.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/zpag017f4.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/zpag017f5.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `supplements/supplemental_2_13_26_zpag017__refine/asset-image1.png` | PNG | Convert supplemental_2_13_26_zpag017.docx · office_member=word/media/image1.tiff, frame=0, tile_index=[0, 0] |
| `supplements/supplemental_2_13_26_zpag017__refine/asset-image2.png` | PNG | Convert supplemental_2_13_26_zpag017.docx · office_member=word/media/image2.tiff, frame=0, tile_index=[0, 0] |
| `supplements/supplemental_2_13_26_zpag017__refine/asset-image3.png` | PNG | Convert supplemental_2_13_26_zpag017.docx · office_member=word/media/image3.tiff, frame=0, tile_index=[0, 0] |
| `supplements/supplemental_2_13_26_zpag017__refine/asset-image4.png` | PNG | Convert supplemental_2_13_26_zpag017.docx · office_member=word/media/image4.tiff, frame=0, tile_index=[0, 0] |
| `supplements/supplemental_2_13_26_zpag017__refine/asset-image5.png` | PNG | Convert supplemental_2_13_26_zpag017.docx · office_member=word/media/image5.tiff, frame=0, tile_index=[0, 0] |
| `supplements/supplemental_2_13_26_zpag017__refine/asset-image6.png` | PNG | Convert supplemental_2_13_26_zpag017.docx · office_member=word/media/image6.tiff, frame=0, tile_index=[0, 0] |
| `supplements/supplemental_2_13_26_zpag017__refine/asset-image7.png` | PNG | Convert supplemental_2_13_26_zpag017.docx · office_member=word/media/image7.tiff, frame=0, tile_index=[0, 0] |
| `supplements/supplemental_2_13_26_zpag017__refine/asset-image8.png` | PNG | Convert supplemental_2_13_26_zpag017.docx · office_member=word/media/image8.tiff, frame=0, tile_index=[0, 0] |
| `supplements/supplemental_2_13_26_zpag017__refine/asset-image9.png` | PNG | Convert supplemental_2_13_26_zpag017.docx · office_member=word/media/image9.tiff, frame=0, tile_index=[0, 0] |
| `supplements/supplemental_2_13_26_zpag017__refine/content.md` | MD | Convert supplemental_2_13_26_zpag017.docx |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C045 --input downloads/C045 --out runs/C045
```

Expect `C045: 19/19 files ready`. Give your agent only `runs/C045/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
