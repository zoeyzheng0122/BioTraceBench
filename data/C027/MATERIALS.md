# C027 · Study materials

Testing a Personalized Approach to Chronic Low Back Pain: A Randomized Controlled Trial in Older Veterans

[Article](https://doi.org/10.1002/acr.25671) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**4 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C027/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13116040/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | manual access | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13116040.1/ACR-78-609-g001.jpg) | `figures/ACR-78-609-g001.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13116040.1/ACR-78-609-g002.jpg) | `figures/ACR-78-609-g002.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13116040.1/ACR-78-609-s001.docx) | `raw/supplements/ACR-78-609-s001.docx` | Save the named file. | source listed, live access untested | 1 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `figures/ACR-78-609-g001.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ACR-78-609-g002.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `supplements/ACR-78-609-s001__refine/content.md` | MD | Convert ACR-78-609-s001.docx |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C027 --input downloads/C027 --out runs/C027
```

Expect `C027: 4/4 files ready`. Give your agent only `runs/C027/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
