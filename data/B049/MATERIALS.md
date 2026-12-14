# B049 · Study materials

Matrix Stiffness Induces Endothelial Network Senescence

[Article](https://doi.org/10.1002/advs.76304) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**22 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B049/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://zenodo.org/api/records/20017381) | `records/Zenodo-20017381.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13337105/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | manual access | 1 |
| [Open source](https://api.datacite.org/dois/10.7924/r4r535) | `records/DOI-r4r535.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://zenodo.org/api/records/20017381) | `records/Zenodo-20017381.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://zenodo.org/api/records/20804465) | `records/Zenodo-20804465.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13337105.2/ADVS-13-e76304-g002.webp) | `raw/figures/ADVS-13-e76304-g002.webp` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13337105.2/ADVS-13-e76304-g003.webp) | `raw/figures/ADVS-13-e76304-g003.webp` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13337105.2/ADVS-13-e76304-g004.webp) | `raw/figures/ADVS-13-e76304-g004.webp` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13337105.2/ADVS-13-e76304-g005.webp) | `raw/figures/ADVS-13-e76304-g005.webp` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://api.datacite.org/dois/10.7924/r4r535) | `records/DOI-r4r535.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://zenodo.org/api/records/20804465) | `records/Zenodo-20804465.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13337105.2/ADVS-13-e76304-s001.pdf) | `raw/supplements/ADVS-13-e76304-s001.pdf` | Save the named file. | source listed, live access untested | 11 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/Zenodo-20017381.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `records/DOI-r4r535.json` | JSON | Direct export |
| `records/Zenodo-20017381.json` | JSON | Direct export |
| `records/Zenodo-20804465.json` | JSON | Direct export |
| `figures/ADVS-13-e76304-g002.png` | PNG | Convert ADVS-13-e76304-g002.webp · frame=0, tile_index=[0, 0] |
| `figures/ADVS-13-e76304-g003.png` | PNG | Convert ADVS-13-e76304-g003.webp · frame=0, tile_index=[0, 0] |
| `figures/ADVS-13-e76304-g004.png` | PNG | Convert ADVS-13-e76304-g004.webp · frame=0, tile_index=[0, 0] |
| `figures/ADVS-13-e76304-g005.png` | PNG | Convert ADVS-13-e76304-g005.webp · frame=0, tile_index=[0, 0] |
| `records/DOI-r4r535.txt` | TXT | Direct export |
| `records/Zenodo-20804465.txt` | TXT | Direct export |
| `supplements/ADVS-13-e76304-s001__refine/page-0002-region-01.png` | PNG | Convert ADVS-13-e76304-s001.pdf · page=2, tile_index=[0, 0] |
| `supplements/ADVS-13-e76304-s001__refine/page-0003-region-01.png` | PNG | Convert ADVS-13-e76304-s001.pdf · page=3, tile_index=[0, 0] |
| `supplements/ADVS-13-e76304-s001__refine/page-0005-region-01.png` | PNG | Convert ADVS-13-e76304-s001.pdf · page=5, tile_index=[0, 0] |
| `supplements/ADVS-13-e76304-s001__refine/page-0006-region-01.png` | PNG | Convert ADVS-13-e76304-s001.pdf · page=6, tile_index=[0, 0] |
| `supplements/ADVS-13-e76304-s001__refine/page-0007-region-01.png` | PNG | Convert ADVS-13-e76304-s001.pdf · page=7, tile_index=[0, 0] |
| `supplements/ADVS-13-e76304-s001__refine/page-0008-region-01.png` | PNG | Convert ADVS-13-e76304-s001.pdf · page=8, tile_index=[0, 0] |
| `supplements/ADVS-13-e76304-s001__refine/page-0010-region-01.png` | PNG | Convert ADVS-13-e76304-s001.pdf · page=10, tile_index=[0, 0] |
| `supplements/ADVS-13-e76304-s001__refine/page-0012-region-01.png` | PNG | Convert ADVS-13-e76304-s001.pdf · page=12, tile_index=[0, 0] |
| `supplements/ADVS-13-e76304-s001__refine/page-0013-region-01.png` | PNG | Convert ADVS-13-e76304-s001.pdf · page=13, tile_index=[0, 0] |
| `supplements/ADVS-13-e76304-s001__refine/page-0017-region-01.png` | PNG | Convert ADVS-13-e76304-s001.pdf · page=17, tile_index=[0, 0] |
| `supplements/ADVS-13-e76304-s001__refine/content.md` | MD | Convert ADVS-13-e76304-s001.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B049 --input downloads/B049 --out runs/B049
```

Expect `B049: 22/22 files ready`. Give your agent only `runs/B049/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
