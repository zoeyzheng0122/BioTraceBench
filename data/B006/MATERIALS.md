# B006 · Study materials

Matrix stiffness induces midnolin-dependent lamin B1 degradation to control myoblast differentiation

[Article](https://doi.org/10.1038/s44319-026-00753-0) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**27 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B006/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13172543/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | manual access | 1 |
| [Open source](https://www.ebi.ac.uk/biostudies/api/v1/studies/S-SCDT-10_1038-S44319-026-00753-0) | `records/BioStudies-source-data.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13172543.1/44319_2026_753_Fig10_HTML.jpg) | `figures/44319_2026_753_Fig10_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13172543.1/44319_2026_753_Fig1_HTML.jpg) | `figures/44319_2026_753_Fig1_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13172543.1/44319_2026_753_Fig2_HTML.jpg) | `figures/44319_2026_753_Fig2_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13172543.1/44319_2026_753_Fig3_HTML.jpg) | `figures/44319_2026_753_Fig3_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13172543.1/44319_2026_753_Fig4_HTML.jpg) | `figures/44319_2026_753_Fig4_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13172543.1/44319_2026_753_Fig5_HTML.jpg) | `figures/44319_2026_753_Fig5_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13172543.1/44319_2026_753_Fig6_HTML.jpg) | `figures/44319_2026_753_Fig6_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13172543.1/44319_2026_753_Fig7_HTML.jpg) | `figures/44319_2026_753_Fig7_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13172543.1/44319_2026_753_Fig8_HTML.jpg) | `figures/44319_2026_753_Fig8_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13172543.1/44319_2026_753_Fig9_HTML.jpg) | `figures/44319_2026_753_Fig9_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13172543.1/44319_2026_753_Figa_HTML.jpg) | `figures/44319_2026_753_Figa_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13172543.1/44319_2026_753_Figb_HTML.jpg) | `figures/44319_2026_753_Figb_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE323368&targ=self&form=text&view=brief) | `records/GEO-GSE323368-project.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE323368&targ=gsm&form=text&view=brief) | `records/GEO-GSE323368-samples.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13172543.1/44319_2026_753_MOESM8_ESM.pdf) | `raw/supplements/44319_2026_753_MOESM8_ESM.pdf` | Save the named file. | source listed, live access untested | 11 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/BioStudies-source-data.json` | JSON | Direct export |
| `figures/44319_2026_753_Fig10_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/44319_2026_753_Fig1_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/44319_2026_753_Fig2_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/44319_2026_753_Fig3_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/44319_2026_753_Fig4_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/44319_2026_753_Fig5_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/44319_2026_753_Fig6_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/44319_2026_753_Fig7_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/44319_2026_753_Fig8_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/44319_2026_753_Fig9_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/44319_2026_753_Figa_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/44319_2026_753_Figb_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `records/GEO-GSE323368-project.txt` | TXT | Direct export |
| `records/GEO-GSE323368-samples.txt` | TXT | Direct export |
| `supplements/44319_2026_753_MOESM8_ESM__refine/page-0001-region-01.png` | PNG | Convert 44319_2026_753_MOESM8_ESM.pdf · page=1, tile_index=[0, 0] |
| `supplements/44319_2026_753_MOESM8_ESM__refine/page-0001-region-02.png` | PNG | Convert 44319_2026_753_MOESM8_ESM.pdf · page=1, tile_index=[0, 0] |
| `supplements/44319_2026_753_MOESM8_ESM__refine/page-0002-region-01.png` | PNG | Convert 44319_2026_753_MOESM8_ESM.pdf · page=2, tile_index=[0, 0] |
| `supplements/44319_2026_753_MOESM8_ESM__refine/page-0002-region-02.png` | PNG | Convert 44319_2026_753_MOESM8_ESM.pdf · page=2, tile_index=[0, 0] |
| `supplements/44319_2026_753_MOESM8_ESM__refine/page-0003-region-01.png` | PNG | Convert 44319_2026_753_MOESM8_ESM.pdf · page=3, tile_index=[0, 0] |
| `supplements/44319_2026_753_MOESM8_ESM__refine/page-0003-region-02.png` | PNG | Convert 44319_2026_753_MOESM8_ESM.pdf · page=3, tile_index=[0, 0] |
| `supplements/44319_2026_753_MOESM8_ESM__refine/page-0004-region-01.png` | PNG | Convert 44319_2026_753_MOESM8_ESM.pdf · page=4, tile_index=[0, 0] |
| `supplements/44319_2026_753_MOESM8_ESM__refine/page-0005-region-01.png` | PNG | Convert 44319_2026_753_MOESM8_ESM.pdf · page=5, tile_index=[0, 0] |
| `supplements/44319_2026_753_MOESM8_ESM__refine/page-0006-region-01.png` | PNG | Convert 44319_2026_753_MOESM8_ESM.pdf · page=6, tile_index=[0, 0] |
| `supplements/44319_2026_753_MOESM8_ESM__refine/page-0006-region-02.png` | PNG | Convert 44319_2026_753_MOESM8_ESM.pdf · page=6, tile_index=[0, 0] |
| `supplements/44319_2026_753_MOESM8_ESM__refine/content.md` | MD | Convert 44319_2026_753_MOESM8_ESM.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B006 --input downloads/B006 --out runs/B006
```

Expect `B006: 27/27 files ready`. Give your agent only `runs/B006/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
