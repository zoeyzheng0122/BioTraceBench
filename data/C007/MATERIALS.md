# C007 · Study materials

Electronic Patient-Reported Outcome Monitoring With Alert-Based Interventions in Metastatic Breast Cancer

[Article](https://doi.org/10.1001/jamaoncol.2026.2661) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**27 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C007/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13448833/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | manual access | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13448833/supplementaryFiles) | `figures/jamaoncol-e262661-g001.jpg` | Extract the named file from the archive. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13448833/supplementaryFiles) | `raw/figures/jamaoncol-e262661-g002.jpg` | Extract the named file from the archive. | source listed, live access untested | 4 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13448833/supplementaryFiles) | `figures/jamaoncol-e262661-g003.jpg` | Extract the named file from the archive. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13448833/supplementaryFiles) | `raw/figures/jamaoncol-e262661-g004.jpg` | Extract the named file from the archive. | source listed, live access untested | 2 |
| [Open source](https://drks.de/search/en/trial/DRKS00024015) | `records/Registry-DRKS00024015.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13448833/supplementaryFiles) | `raw/supplements/jamaoncol-e262661-s001.pdf` | Extract the named file from the archive. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13448833.1/jamaoncol-e262661-s002.pdf) | `raw/supplements/jamaoncol-e262661-s002.pdf` | Save the named file. | source listed, live access untested | 16 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `figures/jamaoncol-e262661-g001.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/jamaoncol-e262661-g002-tile-1-1.png` | PNG | Convert jamaoncol-e262661-g002.jpg · frame=0, tile_index=[0, 0] |
| `figures/jamaoncol-e262661-g002-tile-1-2.png` | PNG | Convert jamaoncol-e262661-g002.jpg · frame=0, tile_index=[1, 0] |
| `figures/jamaoncol-e262661-g002-tile-2-1.png` | PNG | Convert jamaoncol-e262661-g002.jpg · frame=0, tile_index=[0, 1] |
| `figures/jamaoncol-e262661-g002-tile-2-2.png` | PNG | Convert jamaoncol-e262661-g002.jpg · frame=0, tile_index=[1, 1] |
| `figures/jamaoncol-e262661-g003.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/jamaoncol-e262661-g004-tile-1-1.png` | PNG | Convert jamaoncol-e262661-g004.jpg · frame=0, tile_index=[0, 0] |
| `figures/jamaoncol-e262661-g004-tile-1-2.png` | PNG | Convert jamaoncol-e262661-g004.jpg · frame=0, tile_index=[1, 0] |
| `records/Registry-DRKS00024015.txt` | TXT | Direct export |
| `supplements/jamaoncol-e262661-s001__refine/content.md` | MD | Convert jamaoncol-e262661-s001.pdf |
| `supplements/jamaoncol-e262661-s002__refine/page-0010-region-01.png` | PNG | Convert jamaoncol-e262661-s002.pdf · page=10, tile_index=[0, 0] |
| `supplements/jamaoncol-e262661-s002__refine/page-0011-region-01.png` | PNG | Convert jamaoncol-e262661-s002.pdf · page=11, tile_index=[0, 0] |
| `supplements/jamaoncol-e262661-s002__refine/page-0012-region-01.png` | PNG | Convert jamaoncol-e262661-s002.pdf · page=12, tile_index=[0, 0] |
| `supplements/jamaoncol-e262661-s002__refine/page-0013-region-01.png` | PNG | Convert jamaoncol-e262661-s002.pdf · page=13, tile_index=[0, 0] |
| `supplements/jamaoncol-e262661-s002__refine/page-0014-region-01.png` | PNG | Convert jamaoncol-e262661-s002.pdf · page=14, tile_index=[0, 0] |
| `supplements/jamaoncol-e262661-s002__refine/page-0015-region-01.png` | PNG | Convert jamaoncol-e262661-s002.pdf · page=15, tile_index=[0, 0] |
| `supplements/jamaoncol-e262661-s002__refine/page-0020-region-01.png` | PNG | Convert jamaoncol-e262661-s002.pdf · page=20, tile_index=[0, 0] |
| `supplements/jamaoncol-e262661-s002__refine/page-0021-region-01.png` | PNG | Convert jamaoncol-e262661-s002.pdf · page=21, tile_index=[0, 0] |
| `supplements/jamaoncol-e262661-s002__refine/page-0021-region-02.png` | PNG | Convert jamaoncol-e262661-s002.pdf · page=21, tile_index=[0, 0] |
| `supplements/jamaoncol-e262661-s002__refine/page-0022-region-01.png` | PNG | Convert jamaoncol-e262661-s002.pdf · page=22, tile_index=[0, 0] |
| `supplements/jamaoncol-e262661-s002__refine/page-0023-region-01.png` | PNG | Convert jamaoncol-e262661-s002.pdf · page=23, tile_index=[0, 0] |
| `supplements/jamaoncol-e262661-s002__refine/page-0024-region-01.png` | PNG | Convert jamaoncol-e262661-s002.pdf · page=24, tile_index=[0, 0] |
| `supplements/jamaoncol-e262661-s002__refine/page-0024-region-02.png` | PNG | Convert jamaoncol-e262661-s002.pdf · page=24, tile_index=[0, 0] |
| `supplements/jamaoncol-e262661-s002__refine/page-0025-region-01.png` | PNG | Convert jamaoncol-e262661-s002.pdf · page=25, tile_index=[0, 0] |
| `supplements/jamaoncol-e262661-s002__refine/page-0026-region-01.png` | PNG | Convert jamaoncol-e262661-s002.pdf · page=26, tile_index=[0, 0] |
| `supplements/jamaoncol-e262661-s002__refine/content.md` | MD | Convert jamaoncol-e262661-s002.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C007 --input downloads/C007 --out runs/C007
```

Expect `C007: 27/27 files ready`. Give your agent only `runs/C007/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
