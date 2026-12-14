# B011 · Study materials

IVNS1ABP mutation drives cellular senescence in newly identified progeroid neuropathy

[Article](https://doi.org/10.1038/s41467-026-70756-x) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**20 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B011/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE270946&targ=self&form=text&view=brief) | `records/GEO-GSE270946-project.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE270946&targ=gsm&form=text&view=brief) | `records/GEO-GSE270946-samples.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13153415/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD053645) | `records/PRIDE-PXD053645.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13153415.1/41467_2026_70756_Fig1_HTML.jpg) | `figures/41467_2026_70756_Fig1_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13153415.1/41467_2026_70756_Fig2_HTML.jpg) | `figures/41467_2026_70756_Fig2_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13153415.1/41467_2026_70756_Fig3_HTML.jpg) | `figures/41467_2026_70756_Fig3_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13153415.1/41467_2026_70756_Fig4_HTML.jpg) | `figures/41467_2026_70756_Fig4_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13153415.1/41467_2026_70756_Fig5_HTML.jpg) | `figures/41467_2026_70756_Fig5_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13153415.1/41467_2026_70756_Fig6_HTML.jpg) | `figures/41467_2026_70756_Fig6_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13153415.1/41467_2026_70756_MOESM1_ESM.pdf) | `raw/supplements/41467_2026_70756_MOESM1_ESM.pdf` | Save the named file. | source listed, live access untested | 2 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13153415.1/41467_2026_70756_MOESM4_ESM.xlsx) | `raw/supplements/41467_2026_70756_MOESM4_ESM.xlsx` | Save the named file. | source listed, live access untested | 2 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13153415.1/41467_2026_70756_MOESM5_ESM.xlsx) | `raw/supplements/41467_2026_70756_MOESM5_ESM.xlsx` | Save the named file. | source listed, live access untested | 2 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13153415.1/41467_2026_70756_MOESM8_ESM.pdf) | `raw/supplements/41467_2026_70756_MOESM8_ESM.pdf` | Save the named file. | source listed, live access untested | 4 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/GEO-GSE270946-project.txt` | TXT | Direct export |
| `records/GEO-GSE270946-samples.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `records/PRIDE-PXD053645.json` | JSON | Direct export |
| `figures/41467_2026_70756_Fig1_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41467_2026_70756_Fig2_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41467_2026_70756_Fig3_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41467_2026_70756_Fig4_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41467_2026_70756_Fig5_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41467_2026_70756_Fig6_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `supplements/41467_2026_70756_MOESM1_ESM__refine/page-0001-region-01.png` | PNG | Convert 41467_2026_70756_MOESM1_ESM.pdf · page=1, tile_index=[0, 0] |
| `supplements/41467_2026_70756_MOESM1_ESM__refine/content.md` | MD | Convert 41467_2026_70756_MOESM1_ESM.pdf |
| `supplements/41467_2026_70756_MOESM4_ESM__refine/Sheet1.tsv` | TSV | Convert 41467_2026_70756_MOESM4_ESM.xlsx · worksheet=Sheet1 |
| `supplements/41467_2026_70756_MOESM4_ESM__refine/source-notes.md` | MD | Convert 41467_2026_70756_MOESM4_ESM.xlsx |
| `supplements/41467_2026_70756_MOESM5_ESM__refine/Sheet1.tsv` | TSV | Convert 41467_2026_70756_MOESM5_ESM.xlsx · worksheet=Sheet1 |
| `supplements/41467_2026_70756_MOESM5_ESM__refine/source-notes.md` | MD | Convert 41467_2026_70756_MOESM5_ESM.xlsx |
| `supplements/41467_2026_70756_MOESM8_ESM__refine/page-0001-region-01.png` | PNG | Convert 41467_2026_70756_MOESM8_ESM.pdf · page=1, tile_index=[0, 0] |
| `supplements/41467_2026_70756_MOESM8_ESM__refine/page-0002-region-01.png` | PNG | Convert 41467_2026_70756_MOESM8_ESM.pdf · page=2, tile_index=[0, 0] |
| `supplements/41467_2026_70756_MOESM8_ESM__refine/page-0003-region-01.png` | PNG | Convert 41467_2026_70756_MOESM8_ESM.pdf · page=3, tile_index=[0, 0] |
| `supplements/41467_2026_70756_MOESM8_ESM__refine/content.md` | MD | Convert 41467_2026_70756_MOESM8_ESM.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B011 --input downloads/B011 --out runs/B011
```

Expect `B011: 20/20 files ready`. Give your agent only `runs/B011/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
