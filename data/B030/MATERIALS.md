# B030 · Study materials

Regional diversity of cranial skeletal stem cells governs bone morphogenetic protein-2 mediated bone regeneration

[Article](https://doi.org/10.1038/s41467-026-76286-w) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**30 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B030/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://api.figshare.com/v2/articles/31968258) | `records/Figshare-m9.figshare.31968258-record.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13542091/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | manual access | 2 |
| [Open source](https://api.figshare.com/v2/articles/31968258) | `records/Figshare-m9.figshare.31968258-record.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13542091.1/41467_2026_76286_Fig2_HTML.webp) | `raw/figures/41467_2026_76286_Fig2_HTML.webp` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13542091.1/41467_2026_76286_Fig4_HTML.webp) | `raw/figures/41467_2026_76286_Fig4_HTML.webp` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13542091.1/41467_2026_76286_MOESM1_ESM.pdf?md5=1a9837ac255438e9df8b7fa055b14c08) | `raw/supplements/41467_2026_76286_MOESM1_ESM.pdf` | Save the named file. | source listed, live access untested | 18 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13542091.1/41467_2026_76286_MOESM2_ESM.pdf) | `raw/supplements/41467_2026_76286_MOESM2_ESM.pdf` | Save the named file. | source listed, live access untested | 6 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/Figshare-m9.figshare.31968258-record.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `records/Figshare-m9.figshare.31968258-record.json` | JSON | Direct export |
| `figures/41467_2026_76286_Fig2_HTML.png` | PNG | Convert 41467_2026_76286_Fig2_HTML.webp · frame=0, tile_index=[0, 0] |
| `figures/41467_2026_76286_Fig4_HTML.png` | PNG | Convert 41467_2026_76286_Fig4_HTML.webp · frame=0, tile_index=[0, 0] |
| `figures/captions.txt` | TXT | Extract from XML |
| `supplements/41467_2026_76286_MOESM1_ESM__refine/page-0001-region-01-tile-1-1.png` | PNG | Convert 41467_2026_76286_MOESM1_ESM.pdf · page=1, tile_index=[0, 0] |
| `supplements/41467_2026_76286_MOESM1_ESM__refine/page-0001-region-01-tile-2-1.png` | PNG | Convert 41467_2026_76286_MOESM1_ESM.pdf · page=1, tile_index=[0, 1] |
| `supplements/41467_2026_76286_MOESM1_ESM__refine/page-0002-region-01.png` | PNG | Convert 41467_2026_76286_MOESM1_ESM.pdf · page=2, tile_index=[0, 0] |
| `supplements/41467_2026_76286_MOESM1_ESM__refine/page-0003-region-01.png` | PNG | Convert 41467_2026_76286_MOESM1_ESM.pdf · page=3, tile_index=[0, 0] |
| `supplements/41467_2026_76286_MOESM1_ESM__refine/page-0004-region-01.png` | PNG | Convert 41467_2026_76286_MOESM1_ESM.pdf · page=4, tile_index=[0, 0] |
| `supplements/41467_2026_76286_MOESM1_ESM__refine/page-0005-region-01.png` | PNG | Convert 41467_2026_76286_MOESM1_ESM.pdf · page=5, tile_index=[0, 0] |
| `supplements/41467_2026_76286_MOESM1_ESM__refine/page-0005-region-02.png` | PNG | Convert 41467_2026_76286_MOESM1_ESM.pdf · page=5, tile_index=[0, 0] |
| `supplements/41467_2026_76286_MOESM1_ESM__refine/page-0005-region-03.png` | PNG | Convert 41467_2026_76286_MOESM1_ESM.pdf · page=5, tile_index=[0, 0] |
| `supplements/41467_2026_76286_MOESM1_ESM__refine/page-0005-region-04.png` | PNG | Convert 41467_2026_76286_MOESM1_ESM.pdf · page=5, tile_index=[0, 0] |
| `supplements/41467_2026_76286_MOESM1_ESM__refine/page-0005-region-05.png` | PNG | Convert 41467_2026_76286_MOESM1_ESM.pdf · page=5, tile_index=[0, 0] |
| `supplements/41467_2026_76286_MOESM1_ESM__refine/page-0006-region-01.png` | PNG | Convert 41467_2026_76286_MOESM1_ESM.pdf · page=6, tile_index=[0, 0] |
| `supplements/41467_2026_76286_MOESM1_ESM__refine/page-0007-region-01.png` | PNG | Convert 41467_2026_76286_MOESM1_ESM.pdf · page=7, tile_index=[0, 0] |
| `supplements/41467_2026_76286_MOESM1_ESM__refine/page-0008-region-01.png` | PNG | Convert 41467_2026_76286_MOESM1_ESM.pdf · page=8, tile_index=[0, 0] |
| `supplements/41467_2026_76286_MOESM1_ESM__refine/page-0008-region-02.png` | PNG | Convert 41467_2026_76286_MOESM1_ESM.pdf · page=8, tile_index=[0, 0] |
| `supplements/41467_2026_76286_MOESM1_ESM__refine/page-0008-region-03.png` | PNG | Convert 41467_2026_76286_MOESM1_ESM.pdf · page=8, tile_index=[0, 0] |
| `supplements/41467_2026_76286_MOESM1_ESM__refine/page-0008-region-04.png` | PNG | Convert 41467_2026_76286_MOESM1_ESM.pdf · page=8, tile_index=[0, 0] |
| `supplements/41467_2026_76286_MOESM1_ESM__refine/page-0009-region-01.png` | PNG | Convert 41467_2026_76286_MOESM1_ESM.pdf · page=9, tile_index=[0, 0] |
| `supplements/41467_2026_76286_MOESM1_ESM__refine/content.md` | MD | Convert 41467_2026_76286_MOESM1_ESM.pdf |
| `supplements/41467_2026_76286_MOESM2_ESM__refine/page-0001-region-01-tile-1-1.png` | PNG | Convert 41467_2026_76286_MOESM2_ESM.pdf · page=1, tile_index=[0, 0] |
| `supplements/41467_2026_76286_MOESM2_ESM__refine/page-0001-region-01-tile-2-1.png` | PNG | Convert 41467_2026_76286_MOESM2_ESM.pdf · page=1, tile_index=[0, 1] |
| `supplements/41467_2026_76286_MOESM2_ESM__refine/page-0002-region-01-tile-1-1.png` | PNG | Convert 41467_2026_76286_MOESM2_ESM.pdf · page=2, tile_index=[0, 0] |
| `supplements/41467_2026_76286_MOESM2_ESM__refine/page-0003-region-01-tile-1-1.png` | PNG | Convert 41467_2026_76286_MOESM2_ESM.pdf · page=3, tile_index=[0, 0] |
| `supplements/41467_2026_76286_MOESM2_ESM__refine/page-0004-region-01-tile-1-1.png` | PNG | Convert 41467_2026_76286_MOESM2_ESM.pdf · page=4, tile_index=[0, 0] |
| `supplements/41467_2026_76286_MOESM2_ESM__refine/content.md` | MD | Convert 41467_2026_76286_MOESM2_ESM.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B030 --input downloads/B030 --out runs/B030
```

Expect `B030: 30/30 files ready`. Give your agent only `runs/B030/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
