# C014 · Study materials

Semaglutide Injection in Indian Patients With Type 2 Diabetes Mellitus: A Randomised, Phase III, Active‐Controlled Study

[Article](https://doi.org/10.1111/dom.70891) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**9 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C014/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13341390/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://ctri.nic.in/Clinicaltrials/pmaindet2.php?EncHid=MTIwODUw&Enc=&userName=) | `records/CTRI-2025-02-080592.html` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13341390.1/DOM-28-7094-g001.jpg) | `figures/DOM-28-7094-g001.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13341390.1/DOM-28-7094-g002.jpg) | `figures/DOM-28-7094-g002.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13341390.1/DOM-28-7094-g003.jpg) | `figures/DOM-28-7094-g003.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13341390.1/DOM-28-7094-g004.jpg) | `figures/DOM-28-7094-g004.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://ctri.nic.in/Clinicaltrials/pmaindet2.php?EncHid=MTIwODUw&Enc=&userName=) | `records/CTRI-2025-02-080592.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13341390.1/DOM-28-7094-s001.docx) | `raw/supplements/DOM-28-7094-s001.docx` | Save the named file. | source listed, live access untested | 1 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/CTRI-2025-02-080592.html` | HTML | Direct export |
| `figures/DOM-28-7094-g001.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/DOM-28-7094-g002.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/DOM-28-7094-g003.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/DOM-28-7094-g004.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/captions.txt` | TXT | Extract from XML |
| `records/CTRI-2025-02-080592.txt` | TXT | Direct export |
| `supplements/DOM-28-7094-s001__refine/content.md` | MD | Convert DOM-28-7094-s001.docx |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C014 --input downloads/C014 --out runs/C014
```

Expect `C014: 9/9 files ready`. Give your agent only `runs/C014/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
