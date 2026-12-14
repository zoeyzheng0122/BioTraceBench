# C050 · Study materials

Bilateral hypoglossal nerve stimulation for obstructive sleep apnea: a nonrandomized clinical trial

[Article](https://doi.org/10.5664/jcsm.11822) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**12 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C050/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12582211/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 1 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT03868618) | `records/NCT03868618.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12582211.1/jcsm.11822f1.jpg) | `figures/jcsm.11822f1.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12582211.1/jcsm.11822f2.jpg) | `figures/jcsm.11822f2.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12582211.1/jcsm.11822.sm001.pdf) | `raw/supplements/jcsm.11822.sm001.pdf` | Save the named file. | source listed, live access untested | 8 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/NCT03868618.json` | JSON | Direct export |
| `figures/jcsm.11822f1.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/jcsm.11822f2.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `supplements/jcsm.11822.sm001__refine/page-0013-region-01.png` | PNG | Convert jcsm.11822.sm001.pdf · page=13, tile_index=[0, 0] |
| `supplements/jcsm.11822.sm001__refine/page-0014-region-01.png` | PNG | Convert jcsm.11822.sm001.pdf · page=14, tile_index=[0, 0] |
| `supplements/jcsm.11822.sm001__refine/page-0015-region-01.png` | PNG | Convert jcsm.11822.sm001.pdf · page=15, tile_index=[0, 0] |
| `supplements/jcsm.11822.sm001__refine/page-0016-region-01.png` | PNG | Convert jcsm.11822.sm001.pdf · page=16, tile_index=[0, 0] |
| `supplements/jcsm.11822.sm001__refine/page-0017-region-01.png` | PNG | Convert jcsm.11822.sm001.pdf · page=17, tile_index=[0, 0] |
| `supplements/jcsm.11822.sm001__refine/page-0018-region-01.png` | PNG | Convert jcsm.11822.sm001.pdf · page=18, tile_index=[0, 0] |
| `supplements/jcsm.11822.sm001__refine/page-0019-region-01.png` | PNG | Convert jcsm.11822.sm001.pdf · page=19, tile_index=[0, 0] |
| `supplements/jcsm.11822.sm001__refine/content.md` | MD | Convert jcsm.11822.sm001.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C050 --input downloads/C050 --out runs/C050
```

Expect `C050: 12/12 files ready`. Give your agent only `runs/C050/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
