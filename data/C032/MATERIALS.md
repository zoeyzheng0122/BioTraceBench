# C032 · Study materials

Specific carbohydrate diet versus Mediterranean diet in adult patients with mild to moderate ulcerative colitis: a randomized controlled-feeding trial

[Article](https://doi.org/10.3389/fnut.2026.1838160) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**7 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C032/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13395713/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | manual access | 1 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT04398550) | `records/ClinicalTrials-NCT04398550.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13395713.1/fnut-13-1838160-g001.jpg) | `figures/fnut-13-1838160-g001.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13395713.1/fnut-13-1838160-g002.jpg) | `figures/fnut-13-1838160-g002.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13395713.1/Supplementary_file_1.docx) | `raw/supplements/Supplementary_file_1.docx` | Save the named file. | source listed, live access untested | 3 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/ClinicalTrials-NCT04398550.json` | JSON | Direct export |
| `figures/fnut-13-1838160-g001.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/fnut-13-1838160-g002.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `supplements/Supplementary_file_1__refine/asset-image1.png` | PNG | Convert Supplementary_file_1.docx · office_member=word/media/image1.png, frame=0, tile_index=[0, 0] |
| `supplements/Supplementary_file_1__refine/asset-image2.png` | PNG | Convert Supplementary_file_1.docx · office_member=word/media/image2.png, frame=0, tile_index=[0, 0] |
| `supplements/Supplementary_file_1__refine/content.md` | MD | Convert Supplementary_file_1.docx |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C032 --input downloads/C032 --out runs/C032
```

Expect `C032: 7/7 files ready`. Give your agent only `runs/C032/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
