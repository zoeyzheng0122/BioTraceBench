# C017 · Study materials

Improved health‐related quality of life with tirzepatide versus semaglutide in adults with obesity or overweight from the SURMOUNT‐5 trial

[Article](https://doi.org/10.1111/dom.70215) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**7 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C017/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12673425/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 1 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT05822830) | `records/ClinicalTrials-NCT05822830.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12673425.1/DOM-28-452-g001.jpg) | `figures/DOM-28-452-g001.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12673425.1/DOM-28-452-g002.jpg) | `figures/DOM-28-452-g002.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12673425.1/DOM-28-452-g003.jpg) | `figures/DOM-28-452-g003.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12673425.1/DOM-28-452-s001.docx) | `raw/supplements/DOM-28-452-s001.docx` | Save the named file. | source listed, live access untested | 2 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/ClinicalTrials-NCT05822830.json` | JSON | Direct export |
| `figures/DOM-28-452-g001.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/DOM-28-452-g002.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/DOM-28-452-g003.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `supplements/DOM-28-452-s001__refine/asset-image1.png` | PNG | Convert DOM-28-452-s001.docx · office_member=word/media/image1.png, frame=0, tile_index=[0, 0] |
| `supplements/DOM-28-452-s001__refine/content.md` | MD | Convert DOM-28-452-s001.docx |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C017 --input downloads/C017 --out runs/C017
```

Expect `C017: 7/7 files ready`. Give your agent only `runs/C017/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
