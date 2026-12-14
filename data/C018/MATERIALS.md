# C018 · Study materials

Bimagrumab plus semaglutide alone or in combination for the treatment of obesity: a randomized phase 2 trial

[Article](https://doi.org/10.1038/s41591-026-04204-0) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**57 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C018/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13004672/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | manual access | 1 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT05616013) | `records/ClinicalTrials-NCT05616013.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13004672.1/41591_2026_4204_Fig10_ESM.jpg) | `figures/41591_2026_4204_Fig10_ESM.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13004672.1/41591_2026_4204_Fig1_HTML.jpg) | `figures/41591_2026_4204_Fig1_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13004672.1/41591_2026_4204_Fig2_HTML.jpg) | `figures/41591_2026_4204_Fig2_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13004672.1/41591_2026_4204_Fig3_HTML.jpg) | `figures/41591_2026_4204_Fig3_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13004672.1/41591_2026_4204_Fig4_ESM.jpg) | `figures/41591_2026_4204_Fig4_ESM.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13004672.1/41591_2026_4204_Fig5_ESM.jpg) | `figures/41591_2026_4204_Fig5_ESM.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13004672.1/41591_2026_4204_Fig6_ESM.jpg) | `figures/41591_2026_4204_Fig6_ESM.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13004672.1/41591_2026_4204_Fig7_ESM.jpg) | `figures/41591_2026_4204_Fig7_ESM.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13004672.1/41591_2026_4204_Fig8_ESM.jpg) | `figures/41591_2026_4204_Fig8_ESM.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13004672.1/41591_2026_4204_Fig9_ESM.jpg) | `figures/41591_2026_4204_Fig9_ESM.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13004672.1/41591_2026_4204_Tab1_ESM.jpg) | `figures/41591_2026_4204_Tab1_ESM.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13004672.1/41591_2026_4204_Tab2_ESM.jpg) | `figures/41591_2026_4204_Tab2_ESM.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13004672.1/41591_2026_4204_MOESM1_ESM.pdf) | `raw/supplements/41591_2026_4204_MOESM1_ESM.pdf` | Save the named file. | source listed, live access untested | 32 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13004672.1/41591_2026_4204_MOESM2_ESM.pdf) | `raw/supplements/41591_2026_4204_MOESM2_ESM.pdf` | Save the named file. | source listed, live access untested | 4 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13004672/supplementaryFiles) | `raw/supplements/41591_2026_4204_MOESM3_ESM.xlsx` | Extract the named file from the archive. | source listed, live access untested | 3 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13004672/supplementaryFiles) | `raw/supplements/41591_2026_4204_MOESM4_ESM.xlsx` | Extract the named file from the archive. | source listed, live access untested | 4 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/ClinicalTrials-NCT05616013.json` | JSON | Direct export |
| `figures/41591_2026_4204_Fig10_ESM.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41591_2026_4204_Fig1_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41591_2026_4204_Fig2_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41591_2026_4204_Fig3_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41591_2026_4204_Fig4_ESM.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41591_2026_4204_Fig5_ESM.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41591_2026_4204_Fig6_ESM.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41591_2026_4204_Fig7_ESM.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41591_2026_4204_Fig8_ESM.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41591_2026_4204_Fig9_ESM.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41591_2026_4204_Tab1_ESM.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41591_2026_4204_Tab2_ESM.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0001-region-01.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=1, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0003-region-01.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=3, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0004-region-01.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=4, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0005-region-01.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=5, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0006-region-01.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=6, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0006-region-02.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=6, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0007-region-01.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=7, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0008-region-01.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=8, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0018-region-01.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=18, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0019-region-01.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=19, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0021-region-01.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=21, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0033-region-01.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=33, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0038-region-01.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=38, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0041-region-01.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=41, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0044-region-01.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=44, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0048-region-01.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=48, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0048-region-02.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=48, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0050-region-01.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=50, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0066-region-01.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=66, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0067-region-01.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=67, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0105-region-01.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=105, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0117-region-01.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=117, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0118-region-01.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=118, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0119-region-01.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=119, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0165-region-01.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=165, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0175-region-01.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=175, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0176-region-01.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=176, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0177-region-01.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=177, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0179-region-01.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=179, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0180-region-01.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=180, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/page-0184-region-01.png` | PNG | Convert 41591_2026_4204_MOESM1_ESM.pdf · page=184, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM1_ESM__refine/content.md` | MD | Convert 41591_2026_4204_MOESM1_ESM.pdf |
| `supplements/41591_2026_4204_MOESM2_ESM__refine/page-0001-region-01.png` | PNG | Convert 41591_2026_4204_MOESM2_ESM.pdf · page=1, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM2_ESM__refine/page-0002-region-01.png` | PNG | Convert 41591_2026_4204_MOESM2_ESM.pdf · page=2, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM2_ESM__refine/page-0003-region-01.png` | PNG | Convert 41591_2026_4204_MOESM2_ESM.pdf · page=3, tile_index=[0, 0] |
| `supplements/41591_2026_4204_MOESM2_ESM__refine/content.md` | MD | Convert 41591_2026_4204_MOESM2_ESM.pdf |
| `supplements/41591_2026_4204_MOESM3_ESM__refine/Figure_2.tsv` | TSV | Convert 41591_2026_4204_MOESM3_ESM.xlsx · worksheet=Figure 2 |
| `supplements/41591_2026_4204_MOESM3_ESM__refine/Figure_3.tsv` | TSV | Convert 41591_2026_4204_MOESM3_ESM.xlsx · worksheet=Figure 3 |
| `supplements/41591_2026_4204_MOESM3_ESM__refine/source-notes.md` | MD | Convert 41591_2026_4204_MOESM3_ESM.xlsx |
| `supplements/41591_2026_4204_MOESM4_ESM__refine/Extended_Data_Figure_5.tsv` | TSV | Convert 41591_2026_4204_MOESM4_ESM.xlsx · worksheet=Extended Data Figure 5 |
| `supplements/41591_2026_4204_MOESM4_ESM__refine/Extended_Data_Figure_6.tsv` | TSV | Convert 41591_2026_4204_MOESM4_ESM.xlsx · worksheet=Extended Data Figure 6 |
| `supplements/41591_2026_4204_MOESM4_ESM__refine/Extended_Data_Figure_7.tsv` | TSV | Convert 41591_2026_4204_MOESM4_ESM.xlsx · worksheet=Extended Data Figure 7 |
| `supplements/41591_2026_4204_MOESM4_ESM__refine/source-notes.md` | MD | Convert 41591_2026_4204_MOESM4_ESM.xlsx |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C018 --input downloads/C018 --out runs/C018
```

Expect `C018: 57/57 files ready`. Give your agent only `runs/C018/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
