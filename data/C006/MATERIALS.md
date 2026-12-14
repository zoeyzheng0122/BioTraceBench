# C006 · Study materials

Effects of a Psycho‐Behavioural Intervention on Cancer‐Related Fatigue Among Patients With Colorectal Cancer: A Pilot Randomised Controlled Trial

[Article](https://doi.org/10.1002/pon.70570) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**6 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C006/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13451782/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13451782.1/PON-35-e70570-g001.jpg) | `figures/PON-35-e70570-g001.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13451782.1/PON-35-e70570-g002.jpg) | `figures/PON-35-e70570-g002.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://www.chictr.org.cn/hvshowproject.html?id=278746&v=1.0) | `records/ChiCTR2500104303.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13451782.1/PON-35-e70570-s001.docx) | `raw/supplements/PON-35-e70570-s001.docx` | Save the named file. | source listed, live access untested | 1 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `figures/PON-35-e70570-g001.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/PON-35-e70570-g002.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/captions.txt` | TXT | Extract from XML |
| `records/ChiCTR2500104303.txt` | TXT | Direct export |
| `supplements/PON-35-e70570-s001__refine/content.md` | MD | Convert PON-35-e70570-s001.docx |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C006 --input downloads/C006 --out runs/C006
```

Expect `C006: 6/6 files ready`. Give your agent only `runs/C006/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
