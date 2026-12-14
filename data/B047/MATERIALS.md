# B047 · Study materials

Matrix Stiffness Governs Fibroblasts’ Regulation of Gingival Immune Homeostasis

[Article](https://doi.org/10.1002/adma.202520717) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**32 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B047/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://api.datacite.org/dois/10.5061/dryad.xksn02vw6) | `records/DOI-dryad.xksn02vw6.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://datadryad.org/dataset/doi:10.5061/dryad.xksn02vw6) | `records/Dryad-landing.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12983442/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | manual access | 1 |
| [Open source](https://api.datacite.org/dois/10.5061/dryad.xksn02vw6) | `records/DOI-dryad.xksn02vw6.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://datadryad.org/dataset/doi:10.5061/dryad.xksn02vw6) | `records/Dryad-landing.html` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12983442.1/ADMA-38-e20717-g001.jpg) | `figures/ADMA-38-e20717-g001.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12983442.1/ADMA-38-e20717-g002.jpg) | `figures/ADMA-38-e20717-g002.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12983442.1/ADMA-38-e20717-g003.jpg) | `figures/ADMA-38-e20717-g003.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12983442.1/ADMA-38-e20717-g004.jpg) | `figures/ADMA-38-e20717-g004.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12983442.1/ADMA-38-e20717-g005.jpg) | `figures/ADMA-38-e20717-g005.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12983442.1/ADMA-38-e20717-g006.jpg) | `figures/ADMA-38-e20717-g006.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12983442.1/ADMA-38-e20717-g007.jpg) | `figures/ADMA-38-e20717-g007.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12983442.1/ADMA-38-e20717-g008.jpg) | `figures/ADMA-38-e20717-g008.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12983442.1/ADMA-38-e20717-g009.jpg) | `figures/ADMA-38-e20717-g009.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12983442.1/ADMA-38-e20717-s001.pdf) | `raw/supplements/ADMA-38-e20717-s001.pdf` | Save the named file. | source listed, live access untested | 16 |
| [Open source](https://doi.org/10.5061/dryad.xksn02vw6) | `records/Dryad-xksn02vw6/dryad-file-metadata.json` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |
| [Open source](https://doi.org/10.5061/dryad.xksn02vw6) | `records/Dryad-xksn02vw6/README.md` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |

### Export notes

- Export the Dryad file metadata as JSON. Save the README from the landing page as Markdown.

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/DOI-dryad.xksn02vw6.txt` | TXT | Direct export |
| `records/Dryad-landing.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `records/DOI-dryad.xksn02vw6.json` | JSON | Direct export |
| `records/Dryad-landing.html` | HTML | Direct export |
| `figures/ADMA-38-e20717-g001.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ADMA-38-e20717-g002.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ADMA-38-e20717-g003.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ADMA-38-e20717-g004.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ADMA-38-e20717-g005.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ADMA-38-e20717-g006.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ADMA-38-e20717-g007.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ADMA-38-e20717-g008.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ADMA-38-e20717-g009.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `supplements/ADMA-38-e20717-s001__refine/page-0001-region-01.png` | PNG | Convert ADMA-38-e20717-s001.pdf · page=1, tile_index=[0, 0] |
| `supplements/ADMA-38-e20717-s001__refine/page-0007-region-01-tile-1-1.png` | PNG | Convert ADMA-38-e20717-s001.pdf · page=7, tile_index=[0, 0] |
| `supplements/ADMA-38-e20717-s001__refine/page-0007-region-01-tile-1-2.png` | PNG | Convert ADMA-38-e20717-s001.pdf · page=7, tile_index=[1, 0] |
| `supplements/ADMA-38-e20717-s001__refine/page-0007-region-01-tile-2-1.png` | PNG | Convert ADMA-38-e20717-s001.pdf · page=7, tile_index=[0, 1] |
| `supplements/ADMA-38-e20717-s001__refine/page-0007-region-01-tile-2-2.png` | PNG | Convert ADMA-38-e20717-s001.pdf · page=7, tile_index=[1, 1] |
| `supplements/ADMA-38-e20717-s001__refine/page-0008-region-01.png` | PNG | Convert ADMA-38-e20717-s001.pdf · page=8, tile_index=[0, 0] |
| `supplements/ADMA-38-e20717-s001__refine/page-0009-region-01.png` | PNG | Convert ADMA-38-e20717-s001.pdf · page=9, tile_index=[0, 0] |
| `supplements/ADMA-38-e20717-s001__refine/page-0010-region-01.png` | PNG | Convert ADMA-38-e20717-s001.pdf · page=10, tile_index=[0, 0] |
| `supplements/ADMA-38-e20717-s001__refine/page-0011-region-01.png` | PNG | Convert ADMA-38-e20717-s001.pdf · page=11, tile_index=[0, 0] |
| `supplements/ADMA-38-e20717-s001__refine/page-0012-region-01.png` | PNG | Convert ADMA-38-e20717-s001.pdf · page=12, tile_index=[0, 0] |
| `supplements/ADMA-38-e20717-s001__refine/page-0013-region-01.png` | PNG | Convert ADMA-38-e20717-s001.pdf · page=13, tile_index=[0, 0] |
| `supplements/ADMA-38-e20717-s001__refine/page-0013-region-02.png` | PNG | Convert ADMA-38-e20717-s001.pdf · page=13, tile_index=[0, 0] |
| `supplements/ADMA-38-e20717-s001__refine/page-0014-region-01.png` | PNG | Convert ADMA-38-e20717-s001.pdf · page=14, tile_index=[0, 0] |
| `supplements/ADMA-38-e20717-s001__refine/page-0015-region-01.png` | PNG | Convert ADMA-38-e20717-s001.pdf · page=15, tile_index=[0, 0] |
| `supplements/ADMA-38-e20717-s001__refine/page-0016-region-01.png` | PNG | Convert ADMA-38-e20717-s001.pdf · page=16, tile_index=[0, 0] |
| `supplements/ADMA-38-e20717-s001__refine/content.md` | MD | Convert ADMA-38-e20717-s001.pdf |
| `records/Dryad-xksn02vw6/dryad-file-metadata.json` | JSON | Direct export |
| `records/Dryad-xksn02vw6/README.md` | MD | Direct export |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B047 --input downloads/B047 --out runs/B047
```

Expect `B047: 32/32 files ready`. Give your agent only `runs/B047/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
