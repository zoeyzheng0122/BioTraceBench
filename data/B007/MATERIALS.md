# B007 · Study materials

Post-replicative chromatin accessibility predicts cell fate change

[Article](https://doi.org/10.1016/j.stemcr.2026.102821) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**16 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B007/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE296014&targ=self&form=text&view=brief) | `records/GEO-GSE296014-project.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE296014&targ=gsm&form=text&view=brief) | `records/GEO-GSE296014-samples.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12985388/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12985388.1/fx1.jpg) | `figures/fx1.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12985388.1/gr1.jpg) | `figures/gr1.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12985388.1/gr2.jpg) | `figures/gr2.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12985388.1/gr3.jpg) | `figures/gr3.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12985388.1/mmc1.pdf) | `raw/supplements/mmc1.pdf` | Save the named file. | source listed, live access untested | 8 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/GEO-GSE296014-project.txt` | TXT | Direct export |
| `records/GEO-GSE296014-samples.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `figures/captions.txt` | TXT | Extract from XML |
| `figures/fx1.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/gr1.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/gr2.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/gr3.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `supplements/mmc1__refine/page-0003-region-01.png` | PNG | Convert mmc1.pdf · page=3, tile_index=[0, 0] |
| `supplements/mmc1__refine/page-0005-region-01.png` | PNG | Convert mmc1.pdf · page=5, tile_index=[0, 0] |
| `supplements/mmc1__refine/page-0007-region-01.png` | PNG | Convert mmc1.pdf · page=7, tile_index=[0, 0] |
| `supplements/mmc1__refine/page-0014-region-01.png` | PNG | Convert mmc1.pdf · page=14, tile_index=[0, 0] |
| `supplements/mmc1__refine/page-0015-region-01.png` | PNG | Convert mmc1.pdf · page=15, tile_index=[0, 0] |
| `supplements/mmc1__refine/page-0016-region-01.png` | PNG | Convert mmc1.pdf · page=16, tile_index=[0, 0] |
| `supplements/mmc1__refine/page-0017-region-01.png` | PNG | Convert mmc1.pdf · page=17, tile_index=[0, 0] |
| `supplements/mmc1__refine/content.md` | MD | Convert mmc1.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B007 --input downloads/B007 --out runs/B007
```

Expect `B007: 16/16 files ready`. Give your agent only `runs/B007/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
