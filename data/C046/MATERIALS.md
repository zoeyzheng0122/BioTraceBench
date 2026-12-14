# C046 · Study materials

Time to diagnosis and treatment of obstructive sleep apnoea using mandibular jaw movement monitoring versus polysomnography: an open-label, multicentre, randomised, controlled trial

[Article](https://doi.org/10.1016/j.lanepe.2026.101637) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**35 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C046/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13147807/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | manual access | 1 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT05057975) | `records/NCT05057975.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13147807.1/gr1.jpg) | `figures/gr1.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13147807.1/gr2.jpg) | `figures/gr2.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13147807.1/gr3.jpg) | `figures/gr3.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13147807.1/mmc1.docx) | `raw/supplements/mmc1.docx` | Save the named file. | source listed, live access untested | 6 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13147807/supplementaryFiles) | `raw/supplements/mmc2.pdf` | Extract the named file from the archive. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13147807.1/mmc3.pdf) | `raw/supplements/mmc3.pdf` | Save the named file. | source listed, live access untested | 23 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/NCT05057975.json` | JSON | Direct export |
| `figures/gr1.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/gr2.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/gr3.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `supplements/mmc1__refine/asset-image1.png` | PNG | Convert mmc1.docx · office_member=word/media/image1.png, frame=0, tile_index=[0, 0] |
| `supplements/mmc1__refine/asset-image2.png` | PNG | Convert mmc1.docx · office_member=word/media/image2.png, frame=0, tile_index=[0, 0] |
| `supplements/mmc1__refine/asset-image3.png` | PNG | Convert mmc1.docx · office_member=word/media/image3.wmf, tile_index=[0, 0] |
| `supplements/mmc1__refine/asset-image4.png` | PNG | Convert mmc1.docx · office_member=word/media/image4.png, frame=0, tile_index=[0, 0] |
| `supplements/mmc1__refine/asset-image5.png` | PNG | Convert mmc1.docx · office_member=word/media/image5.png, frame=0, tile_index=[0, 0] |
| `supplements/mmc1__refine/content.md` | MD | Convert mmc1.docx |
| `supplements/mmc2__refine/content.md` | MD | Convert mmc2.pdf |
| `supplements/mmc3__refine/page-0001-region-01.png` | PNG | Convert mmc3.pdf · page=1, tile_index=[0, 0] |
| `supplements/mmc3__refine/page-0002-region-01.png` | PNG | Convert mmc3.pdf · page=2, tile_index=[0, 0] |
| `supplements/mmc3__refine/page-0003-region-01.png` | PNG | Convert mmc3.pdf · page=3, tile_index=[0, 0] |
| `supplements/mmc3__refine/page-0004-region-01.png` | PNG | Convert mmc3.pdf · page=4, tile_index=[0, 0] |
| `supplements/mmc3__refine/page-0005-region-01.png` | PNG | Convert mmc3.pdf · page=5, tile_index=[0, 0] |
| `supplements/mmc3__refine/page-0006-region-01.png` | PNG | Convert mmc3.pdf · page=6, tile_index=[0, 0] |
| `supplements/mmc3__refine/page-0007-region-01.png` | PNG | Convert mmc3.pdf · page=7, tile_index=[0, 0] |
| `supplements/mmc3__refine/page-0008-region-01.png` | PNG | Convert mmc3.pdf · page=8, tile_index=[0, 0] |
| `supplements/mmc3__refine/page-0009-region-01.png` | PNG | Convert mmc3.pdf · page=9, tile_index=[0, 0] |
| `supplements/mmc3__refine/page-0010-region-01.png` | PNG | Convert mmc3.pdf · page=10, tile_index=[0, 0] |
| `supplements/mmc3__refine/page-0011-region-01.png` | PNG | Convert mmc3.pdf · page=11, tile_index=[0, 0] |
| `supplements/mmc3__refine/page-0012-region-01.png` | PNG | Convert mmc3.pdf · page=12, tile_index=[0, 0] |
| `supplements/mmc3__refine/page-0013-region-01.png` | PNG | Convert mmc3.pdf · page=13, tile_index=[0, 0] |
| `supplements/mmc3__refine/page-0014-region-01.png` | PNG | Convert mmc3.pdf · page=14, tile_index=[0, 0] |
| `supplements/mmc3__refine/page-0015-region-01.png` | PNG | Convert mmc3.pdf · page=15, tile_index=[0, 0] |
| `supplements/mmc3__refine/page-0016-region-01.png` | PNG | Convert mmc3.pdf · page=16, tile_index=[0, 0] |
| `supplements/mmc3__refine/page-0017-region-01.png` | PNG | Convert mmc3.pdf · page=17, tile_index=[0, 0] |
| `supplements/mmc3__refine/page-0018-region-01.png` | PNG | Convert mmc3.pdf · page=18, tile_index=[0, 0] |
| `supplements/mmc3__refine/page-0019-region-01.png` | PNG | Convert mmc3.pdf · page=19, tile_index=[0, 0] |
| `supplements/mmc3__refine/page-0020-region-01.png` | PNG | Convert mmc3.pdf · page=20, tile_index=[0, 0] |
| `supplements/mmc3__refine/page-0021-region-01.png` | PNG | Convert mmc3.pdf · page=21, tile_index=[0, 0] |
| `supplements/mmc3__refine/page-0022-region-01.png` | PNG | Convert mmc3.pdf · page=22, tile_index=[0, 0] |
| `supplements/mmc3__refine/content.md` | MD | Convert mmc3.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C046 --input downloads/C046 --out runs/C046
```

Expect `C046: 35/35 files ready`. Give your agent only `runs/C046/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
