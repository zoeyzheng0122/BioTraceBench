# C025 · Study materials

Effect of temporomandibular joint exercises on mechanical low back pain: a preliminary randomized controlled study

[Article](https://doi.org/10.1186/s12891-026-09657-5) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**4 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C025/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13123181/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13123181.1/12891_2026_9657_Fig1_HTML.jpg) | `figures/12891_2026_9657_Fig1_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://trialsearch.who.int/Trial2.aspx?TrialID=CTRI/2020/11/028982) | `records/Registry-CTRI-2020-11-028982-WHO.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `figures/12891_2026_9657_Fig1_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/captions.txt` | TXT | Extract from XML |
| `records/Registry-CTRI-2020-11-028982-WHO.txt` | TXT | Direct export |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C025 --input downloads/C025 --out runs/C025
```

Expect `C025: 4/4 files ready`. Give your agent only `runs/C025/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
