# B040 · Study materials

Free-floating long-term vascularized mesenchymal organoids

[Article](https://doi.org/10.1016/j.isci.2025.114548) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**28 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B040/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://zenodo.org/api/records/17956129) | `records/Zenodo-17956129-record.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12818071/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://zenodo.org/api/records/17956129) | `records/Zenodo-17956129-record.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12818071.1/fx1.jpg) | `figures/fx1.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12818071.1/gr1.jpg) | `figures/gr1.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12818071.1/gr2.jpg) | `figures/gr2.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12818071.1/gr3.jpg) | `figures/gr3.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12818071.1/gr4.jpg) | `figures/gr4.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12818071.1/gr5.jpg) | `figures/gr5.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12818071.1/gr6.jpg) | `figures/gr6.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12818071.1/gr7.jpg) | `figures/gr7.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE297680&targ=self&form=text&view=brief) | `records/GEO-GSE297680-project.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE297680&targ=gsm&form=text&view=brief) | `records/GEO-GSE297680-samples.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE297746&targ=self&form=text&view=brief) | `records/GEO-GSE297746-project.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE297746&targ=gsm&form=text&view=brief) | `records/GEO-GSE297746-samples.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12818071.1/mmc1.pdf) | `raw/supplements/mmc1.pdf` | Save the named file. | source listed, live access untested | 12 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/Zenodo-17956129-record.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `records/Zenodo-17956129-record.json` | JSON | Direct export |
| `figures/captions.txt` | TXT | Extract from XML |
| `figures/fx1.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/gr1.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/gr2.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/gr3.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/gr4.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/gr5.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/gr6.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/gr7.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `records/GEO-GSE297680-project.txt` | TXT | Direct export |
| `records/GEO-GSE297680-samples.txt` | TXT | Direct export |
| `records/GEO-GSE297746-project.txt` | TXT | Direct export |
| `records/GEO-GSE297746-samples.txt` | TXT | Direct export |
| `supplements/mmc1__refine/page-0002-region-01.png` | PNG | Convert mmc1.pdf · page=2, tile_index=[0, 0] |
| `supplements/mmc1__refine/page-0003-region-01.png` | PNG | Convert mmc1.pdf · page=3, tile_index=[0, 0] |
| `supplements/mmc1__refine/page-0005-region-01.png` | PNG | Convert mmc1.pdf · page=5, tile_index=[0, 0] |
| `supplements/mmc1__refine/page-0006-region-01.png` | PNG | Convert mmc1.pdf · page=6, tile_index=[0, 0] |
| `supplements/mmc1__refine/page-0007-region-01.png` | PNG | Convert mmc1.pdf · page=7, tile_index=[0, 0] |
| `supplements/mmc1__refine/page-0008-region-01.png` | PNG | Convert mmc1.pdf · page=8, tile_index=[0, 0] |
| `supplements/mmc1__refine/page-0010-region-01.png` | PNG | Convert mmc1.pdf · page=10, tile_index=[0, 0] |
| `supplements/mmc1__refine/page-0011-region-01.png` | PNG | Convert mmc1.pdf · page=11, tile_index=[0, 0] |
| `supplements/mmc1__refine/page-0012-region-01.png` | PNG | Convert mmc1.pdf · page=12, tile_index=[0, 0] |
| `supplements/mmc1__refine/page-0013-region-01.png` | PNG | Convert mmc1.pdf · page=13, tile_index=[0, 0] |
| `supplements/mmc1__refine/page-0015-region-01.png` | PNG | Convert mmc1.pdf · page=15, tile_index=[0, 0] |
| `supplements/mmc1__refine/content.md` | MD | Convert mmc1.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B040 --input downloads/B040 --out runs/B040
```

Expect `B040: 28/28 files ready`. Give your agent only `runs/B040/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
