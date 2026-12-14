# C031 · Study materials

Exploring possibilities towards PeRsonalIsed MEdicine in Rheumatoid Arthritis (PRIMERA): tailored modifications to standard treat-to-target management—a multicentre, randomised, open-label trial

[Article](https://doi.org/10.1136/rmdopen-2026-007217) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**32 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C031/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13504905/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13504905.1/rmdopen-12-3-g001.webp) | `raw/figures/rmdopen-12-3-g001.webp` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13504905.1/rmdopen-12-3-g002.webp) | `raw/figures/rmdopen-12-3-g002.webp` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13504905.1/rmdopen-12-3-g003.webp) | `raw/figures/rmdopen-12-3-g003.webp` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13504905.1/rmdopen-12-3-g004.webp) | `raw/figures/rmdopen-12-3-g004.webp` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://www.isrctn.com/ISRCTN16170070) | `records/Registry-ISRCTN16170070.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13504905.1/rmdopen-12-3-s001.pdf) | `raw/supplements/rmdopen-12-3-s001.pdf` | Save the named file. | source listed, live access untested | 26 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `figures/rmdopen-12-3-g001.png` | PNG | Convert rmdopen-12-3-g001.webp · frame=0, tile_index=[0, 0] |
| `figures/rmdopen-12-3-g002.png` | PNG | Convert rmdopen-12-3-g002.webp · frame=0, tile_index=[0, 0] |
| `figures/rmdopen-12-3-g003.png` | PNG | Convert rmdopen-12-3-g003.webp · frame=0, tile_index=[0, 0] |
| `figures/rmdopen-12-3-g004.png` | PNG | Convert rmdopen-12-3-g004.webp · frame=0, tile_index=[0, 0] |
| `records/Registry-ISRCTN16170070.txt` | TXT | Direct export |
| `supplements/rmdopen-12-3-s001__refine/page-0001-region-01.png` | PNG | Convert rmdopen-12-3-s001.pdf · page=1, tile_index=[0, 0] |
| `supplements/rmdopen-12-3-s001__refine/page-0002-region-01-tile-1-1.png` | PNG | Convert rmdopen-12-3-s001.pdf · page=2, tile_index=[0, 0] |
| `supplements/rmdopen-12-3-s001__refine/page-0002-region-01-tile-2-1.png` | PNG | Convert rmdopen-12-3-s001.pdf · page=2, tile_index=[0, 1] |
| `supplements/rmdopen-12-3-s001__refine/page-0003-region-01.png` | PNG | Convert rmdopen-12-3-s001.pdf · page=3, tile_index=[0, 0] |
| `supplements/rmdopen-12-3-s001__refine/page-0004-region-01.png` | PNG | Convert rmdopen-12-3-s001.pdf · page=4, tile_index=[0, 0] |
| `supplements/rmdopen-12-3-s001__refine/page-0005-region-01.png` | PNG | Convert rmdopen-12-3-s001.pdf · page=5, tile_index=[0, 0] |
| `supplements/rmdopen-12-3-s001__refine/page-0006-region-01.png` | PNG | Convert rmdopen-12-3-s001.pdf · page=6, tile_index=[0, 0] |
| `supplements/rmdopen-12-3-s001__refine/page-0007-region-01-tile-1-1.png` | PNG | Convert rmdopen-12-3-s001.pdf · page=7, tile_index=[0, 0] |
| `supplements/rmdopen-12-3-s001__refine/page-0007-region-01-tile-2-1.png` | PNG | Convert rmdopen-12-3-s001.pdf · page=7, tile_index=[0, 1] |
| `supplements/rmdopen-12-3-s001__refine/page-0008-region-01.png` | PNG | Convert rmdopen-12-3-s001.pdf · page=8, tile_index=[0, 0] |
| `supplements/rmdopen-12-3-s001__refine/page-0009-region-01-tile-1-1.png` | PNG | Convert rmdopen-12-3-s001.pdf · page=9, tile_index=[0, 0] |
| `supplements/rmdopen-12-3-s001__refine/page-0009-region-01-tile-2-1.png` | PNG | Convert rmdopen-12-3-s001.pdf · page=9, tile_index=[0, 1] |
| `supplements/rmdopen-12-3-s001__refine/page-0010-region-01-tile-1-1.png` | PNG | Convert rmdopen-12-3-s001.pdf · page=10, tile_index=[0, 0] |
| `supplements/rmdopen-12-3-s001__refine/page-0010-region-01-tile-2-1.png` | PNG | Convert rmdopen-12-3-s001.pdf · page=10, tile_index=[0, 1] |
| `supplements/rmdopen-12-3-s001__refine/page-0011-region-01-tile-1-1.png` | PNG | Convert rmdopen-12-3-s001.pdf · page=11, tile_index=[0, 0] |
| `supplements/rmdopen-12-3-s001__refine/page-0011-region-01-tile-2-1.png` | PNG | Convert rmdopen-12-3-s001.pdf · page=11, tile_index=[0, 1] |
| `supplements/rmdopen-12-3-s001__refine/page-0012-region-01-tile-1-1.png` | PNG | Convert rmdopen-12-3-s001.pdf · page=12, tile_index=[0, 0] |
| `supplements/rmdopen-12-3-s001__refine/page-0012-region-01-tile-2-1.png` | PNG | Convert rmdopen-12-3-s001.pdf · page=12, tile_index=[0, 1] |
| `supplements/rmdopen-12-3-s001__refine/page-0013-region-01.png` | PNG | Convert rmdopen-12-3-s001.pdf · page=13, tile_index=[0, 0] |
| `supplements/rmdopen-12-3-s001__refine/page-0014-region-01-tile-1-1.png` | PNG | Convert rmdopen-12-3-s001.pdf · page=14, tile_index=[0, 0] |
| `supplements/rmdopen-12-3-s001__refine/page-0014-region-01-tile-2-1.png` | PNG | Convert rmdopen-12-3-s001.pdf · page=14, tile_index=[0, 1] |
| `supplements/rmdopen-12-3-s001__refine/page-0015-region-01-tile-1-1.png` | PNG | Convert rmdopen-12-3-s001.pdf · page=15, tile_index=[0, 0] |
| `supplements/rmdopen-12-3-s001__refine/page-0015-region-01-tile-2-1.png` | PNG | Convert rmdopen-12-3-s001.pdf · page=15, tile_index=[0, 1] |
| `supplements/rmdopen-12-3-s001__refine/page-0016-region-01-tile-1-1.png` | PNG | Convert rmdopen-12-3-s001.pdf · page=16, tile_index=[0, 0] |
| `supplements/rmdopen-12-3-s001__refine/page-0016-region-01-tile-2-1.png` | PNG | Convert rmdopen-12-3-s001.pdf · page=16, tile_index=[0, 1] |
| `supplements/rmdopen-12-3-s001__refine/content.md` | MD | Convert rmdopen-12-3-s001.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C031 --input downloads/C031 --out runs/C031
```

Expect `C031: 32/32 files ready`. Give your agent only `runs/C031/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
