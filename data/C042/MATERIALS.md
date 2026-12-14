# C042 · Study materials

The Effects of Daridorexant on Patients With Comorbid Insomnia Disorder and Untreated Mild Obstructive Sleep Apnoea: A Post Hoc Subgroup Analysis of a Phase 3, Randomised Clinical Trial

[Article](https://doi.org/10.1111/jsr.70135) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**5 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C042/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12931678/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | manual access | 1 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT03545191) | `records/NCT03545191.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT03765294) | `records/registry-NCT03765294.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12931678.2/JSR-35-e70135-g001.jpg) | `figures/JSR-35-e70135-g001.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12931678.2/JSR-35-e70135-s001.docx) | `raw/supplements/JSR-35-e70135-s001.docx` | Save the named file. | source listed, live access untested | 1 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/NCT03545191.json` | JSON | Direct export |
| `records/registry-NCT03765294.json` | JSON | Direct export |
| `figures/JSR-35-e70135-g001.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `supplements/JSR-35-e70135-s001__refine/content.md` | MD | Convert JSR-35-e70135-s001.docx |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C042 --input downloads/C042 --out runs/C042
```

Expect `C042: 5/5 files ready`. Give your agent only `runs/C042/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
