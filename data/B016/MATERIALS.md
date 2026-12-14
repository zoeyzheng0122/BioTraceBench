# B016 · Study materials

PiR48444 inhibits MSC osteogenic differentiation and bone regeneration via targeting METTL7A/eIF4E-mediated BMP2 m6A methylation

[Article](https://doi.org/10.1038/s42003-026-09583-1) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**40 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B016/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://api.figshare.com/v2/articles/31042333) | `records/Figshare-m9.figshare.31042333-record.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12957337/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://api.figshare.com/v2/articles/31042333) | `records/Figshare-m9.figshare.31042333-record.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12957337.1/42003_2026_9583_Fig1_HTML.jpg) | `figures/42003_2026_9583_Fig1_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12957337.1/42003_2026_9583_Fig2_HTML.jpg) | `figures/42003_2026_9583_Fig2_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12957337.1/42003_2026_9583_Fig3_HTML.jpg) | `figures/42003_2026_9583_Fig3_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12957337.1/42003_2026_9583_Fig4_HTML.jpg) | `figures/42003_2026_9583_Fig4_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12957337.1/42003_2026_9583_Fig5_HTML.jpg) | `figures/42003_2026_9583_Fig5_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12957337.1/42003_2026_9583_Fig6_HTML.jpg) | `figures/42003_2026_9583_Fig6_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12957337.1/42003_2026_9583_Fig7_HTML.jpg) | `figures/42003_2026_9583_Fig7_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12957337.1/42003_2026_9583_Fig8_HTML.jpg) | `figures/42003_2026_9583_Fig8_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12957337.1/42003_2026_9583_MOESM2_ESM.pdf) | `raw/supplements/42003_2026_9583_MOESM2_ESM.pdf` | Save the named file. | source listed, live access untested | 23 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12957337.1/42003_2026_9583_MOESM3_ESM.pdf) | `raw/supplements/42003_2026_9583_MOESM3_ESM.pdf` | Save the named file. | source listed, live access untested | 5 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/Figshare-m9.figshare.31042333-record.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `records/Figshare-m9.figshare.31042333-record.json` | JSON | Direct export |
| `figures/42003_2026_9583_Fig1_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/42003_2026_9583_Fig2_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/42003_2026_9583_Fig3_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/42003_2026_9583_Fig4_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/42003_2026_9583_Fig5_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/42003_2026_9583_Fig6_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/42003_2026_9583_Fig7_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/42003_2026_9583_Fig8_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/captions.txt` | TXT | Extract from XML |
| `supplements/42003_2026_9583_MOESM2_ESM__refine/page-0002-region-01.png` | PNG | Convert 42003_2026_9583_MOESM2_ESM.pdf · page=2, tile_index=[0, 0] |
| `supplements/42003_2026_9583_MOESM2_ESM__refine/page-0003-region-01.png` | PNG | Convert 42003_2026_9583_MOESM2_ESM.pdf · page=3, tile_index=[0, 0] |
| `supplements/42003_2026_9583_MOESM2_ESM__refine/page-0004-region-01.png` | PNG | Convert 42003_2026_9583_MOESM2_ESM.pdf · page=4, tile_index=[0, 0] |
| `supplements/42003_2026_9583_MOESM2_ESM__refine/page-0005-region-01.png` | PNG | Convert 42003_2026_9583_MOESM2_ESM.pdf · page=5, tile_index=[0, 0] |
| `supplements/42003_2026_9583_MOESM2_ESM__refine/page-0006-region-01.png` | PNG | Convert 42003_2026_9583_MOESM2_ESM.pdf · page=6, tile_index=[0, 0] |
| `supplements/42003_2026_9583_MOESM2_ESM__refine/page-0007-region-01.png` | PNG | Convert 42003_2026_9583_MOESM2_ESM.pdf · page=7, tile_index=[0, 0] |
| `supplements/42003_2026_9583_MOESM2_ESM__refine/page-0008-region-01.png` | PNG | Convert 42003_2026_9583_MOESM2_ESM.pdf · page=8, tile_index=[0, 0] |
| `supplements/42003_2026_9583_MOESM2_ESM__refine/page-0009-region-01.png` | PNG | Convert 42003_2026_9583_MOESM2_ESM.pdf · page=9, tile_index=[0, 0] |
| `supplements/42003_2026_9583_MOESM2_ESM__refine/page-0010-region-01.png` | PNG | Convert 42003_2026_9583_MOESM2_ESM.pdf · page=10, tile_index=[0, 0] |
| `supplements/42003_2026_9583_MOESM2_ESM__refine/page-0011-region-01.png` | PNG | Convert 42003_2026_9583_MOESM2_ESM.pdf · page=11, tile_index=[0, 0] |
| `supplements/42003_2026_9583_MOESM2_ESM__refine/page-0012-region-01.png` | PNG | Convert 42003_2026_9583_MOESM2_ESM.pdf · page=12, tile_index=[0, 0] |
| `supplements/42003_2026_9583_MOESM2_ESM__refine/page-0013-region-01.png` | PNG | Convert 42003_2026_9583_MOESM2_ESM.pdf · page=13, tile_index=[0, 0] |
| `supplements/42003_2026_9583_MOESM2_ESM__refine/page-0014-region-01.png` | PNG | Convert 42003_2026_9583_MOESM2_ESM.pdf · page=14, tile_index=[0, 0] |
| `supplements/42003_2026_9583_MOESM2_ESM__refine/page-0015-region-01.png` | PNG | Convert 42003_2026_9583_MOESM2_ESM.pdf · page=15, tile_index=[0, 0] |
| `supplements/42003_2026_9583_MOESM2_ESM__refine/page-0016-region-01.png` | PNG | Convert 42003_2026_9583_MOESM2_ESM.pdf · page=16, tile_index=[0, 0] |
| `supplements/42003_2026_9583_MOESM2_ESM__refine/page-0017-region-01.png` | PNG | Convert 42003_2026_9583_MOESM2_ESM.pdf · page=17, tile_index=[0, 0] |
| `supplements/42003_2026_9583_MOESM2_ESM__refine/page-0018-region-01.png` | PNG | Convert 42003_2026_9583_MOESM2_ESM.pdf · page=18, tile_index=[0, 0] |
| `supplements/42003_2026_9583_MOESM2_ESM__refine/page-0019-region-01.png` | PNG | Convert 42003_2026_9583_MOESM2_ESM.pdf · page=19, tile_index=[0, 0] |
| `supplements/42003_2026_9583_MOESM2_ESM__refine/page-0020-region-01.png` | PNG | Convert 42003_2026_9583_MOESM2_ESM.pdf · page=20, tile_index=[0, 0] |
| `supplements/42003_2026_9583_MOESM2_ESM__refine/page-0021-region-01.png` | PNG | Convert 42003_2026_9583_MOESM2_ESM.pdf · page=21, tile_index=[0, 0] |
| `supplements/42003_2026_9583_MOESM2_ESM__refine/page-0022-region-01.png` | PNG | Convert 42003_2026_9583_MOESM2_ESM.pdf · page=22, tile_index=[0, 0] |
| `supplements/42003_2026_9583_MOESM2_ESM__refine/page-0023-region-01.png` | PNG | Convert 42003_2026_9583_MOESM2_ESM.pdf · page=23, tile_index=[0, 0] |
| `supplements/42003_2026_9583_MOESM2_ESM__refine/content.md` | MD | Convert 42003_2026_9583_MOESM2_ESM.pdf |
| `supplements/42003_2026_9583_MOESM3_ESM__refine/page-0001-region-01.png` | PNG | Convert 42003_2026_9583_MOESM3_ESM.pdf · page=1, tile_index=[0, 0] |
| `supplements/42003_2026_9583_MOESM3_ESM__refine/page-0002-region-01.png` | PNG | Convert 42003_2026_9583_MOESM3_ESM.pdf · page=2, tile_index=[0, 0] |
| `supplements/42003_2026_9583_MOESM3_ESM__refine/page-0003-region-01.png` | PNG | Convert 42003_2026_9583_MOESM3_ESM.pdf · page=3, tile_index=[0, 0] |
| `supplements/42003_2026_9583_MOESM3_ESM__refine/page-0004-region-01.png` | PNG | Convert 42003_2026_9583_MOESM3_ESM.pdf · page=4, tile_index=[0, 0] |
| `supplements/42003_2026_9583_MOESM3_ESM__refine/content.md` | MD | Convert 42003_2026_9583_MOESM3_ESM.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B016 --input downloads/B016 --out runs/B016
```

Expect `B016: 40/40 files ready`. Give your agent only `runs/B016/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
