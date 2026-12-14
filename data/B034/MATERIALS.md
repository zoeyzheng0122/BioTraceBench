# B034 · Study materials

Human gastric extracellular matrix hydrogels maintain organoid growth and reduce gene expression associated with stemness and inflammation

[Article](https://doi.org/10.1088/1748-605X/ae943e) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**21 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B034/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE303526&targ=self&form=text&view=brief) | `records/GEO-GSE303526-project.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE303526&targ=gsm&form=text&view=brief) | `records/GEO-GSE303526-samples.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13478677/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | manual access | 2 |
| [Open source](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD081816) | `records/PRIDE-PXD081816-record.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13478677.1/PMC13478677.1.pdf?md5=1ea691b5a702fb0759224886bdb1f4b1) | `figures/Figure6-PDF-page12.png` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13478677.1/bmmae943ef1.jpg) | `raw/figures/bmmae943ef1.jpg` | Save the named file. | source listed, live access untested | 2 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13478677.1/bmmae943ef1_hr.jpg) | `figures/bmmae943ef1_hr.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13478677.1/bmmae943ef1_lr.jpg) | `figures/bmmae943ef1_lr.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13478677.1/bmmae943ef3.jpg) | `raw/figures/bmmae943ef3.jpg` | Save the named file. | source listed, live access untested | 4 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13478677.1/bmmae943ef3_hr.jpg) | `figures/bmmae943ef3_hr.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13478677.1/bmmae943ef3_lr.jpg) | `figures/bmmae943ef3_lr.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13478677.1/bmmae943ef4_hr.jpg) | `figures/bmmae943ef4_hr.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13478677.1/bmmae943ef5_hr.jpg) | `figures/bmmae943ef5_hr.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13478677.1/bmmae943ef7_hr.jpg) | `figures/bmmae943ef7_hr.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13478677.1/bmmae943ef8_hr.jpg) | `figures/bmmae943ef8_hr.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13478677.1/bmmae943ef9_hr.jpg) | `figures/bmmae943ef9_hr.jpg` | Save the named file. | source listed, live access untested | 1 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/GEO-GSE303526-project.txt` | TXT | Direct export |
| `records/GEO-GSE303526-samples.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `records/PRIDE-PXD081816-record.json` | JSON | Direct export |
| `figures/Figure6-PDF-page12.png` | PNG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/bmmae943ef1-tile-1-1.png` | PNG | Convert bmmae943ef1.jpg · frame=0, tile_index=[0, 0] |
| `figures/bmmae943ef1-tile-1-2.png` | PNG | Convert bmmae943ef1.jpg · frame=0, tile_index=[1, 0] |
| `figures/bmmae943ef1_hr.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/bmmae943ef1_lr.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/bmmae943ef3-tile-1-1.png` | PNG | Convert bmmae943ef3.jpg · frame=0, tile_index=[0, 0] |
| `figures/bmmae943ef3-tile-1-2.png` | PNG | Convert bmmae943ef3.jpg · frame=0, tile_index=[1, 0] |
| `figures/bmmae943ef3-tile-2-1.png` | PNG | Convert bmmae943ef3.jpg · frame=0, tile_index=[0, 1] |
| `figures/bmmae943ef3-tile-2-2.png` | PNG | Convert bmmae943ef3.jpg · frame=0, tile_index=[1, 1] |
| `figures/bmmae943ef3_hr.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/bmmae943ef3_lr.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/bmmae943ef4_hr.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/bmmae943ef5_hr.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/bmmae943ef7_hr.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/bmmae943ef8_hr.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/bmmae943ef9_hr.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/captions.txt` | TXT | Extract from XML |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B034 --input downloads/B034 --out runs/B034
```

Expect `B034: 21/21 files ready`. Give your agent only `runs/B034/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
