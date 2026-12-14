# C049 · Study materials

The Effect of Digital Cognitive Behavioural Therapy for Insomnia in People With Co‐Morbid Insomnia and Sleep Apnoea (COMISA): A Pilot Randomised Controlled Trial

[Article](https://doi.org/10.1111/jsr.70114) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**4 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C049/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12856122/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12856122.1/JSR-35-e70114-g001.jpg) | `figures/JSR-35-e70114-g001.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://www.anzctr.org.au/Trial/Registration/TrialReview.aspx?ACTRN=12622001218785) | `records/Registry-ACTRN12622001218785.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12856122.1/JSR-35-e70114-s001.docx) | `raw/supplements/JSR-35-e70114-s001.docx` | Save the named file. | source listed, live access untested | 1 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `figures/JSR-35-e70114-g001.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `records/Registry-ACTRN12622001218785.txt` | TXT | Direct export |
| `supplements/JSR-35-e70114-s001__refine/content.md` | MD | Convert JSR-35-e70114-s001.docx |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C049 --input downloads/C049 --out runs/C049
```

Expect `C049: 4/4 files ready`. Give your agent only `runs/C049/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
