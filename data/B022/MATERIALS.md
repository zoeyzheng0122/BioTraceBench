# B022 · Study materials

A multiomics analysis identifies retinol metabolism in fibroblasts as a key pathway in wound healing

[Article](https://doi.org/10.1172/jci.insight.194188) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**24 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B022/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12643503/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | manual access | 2 |
| [Open source](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD061167) | `records/PRIDE-PXD061167.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12643503.1/jciinsight-10-194188-g171.jpg) | `figures/jciinsight-10-194188-g171.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12643503.1/jciinsight-10-194188-g172.jpg) | `figures/jciinsight-10-194188-g172.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12643503.1/jciinsight-10-194188-g173.jpg) | `figures/jciinsight-10-194188-g173.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12643503.1/jciinsight-10-194188-g174.jpg) | `figures/jciinsight-10-194188-g174.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12643503.1/jciinsight-10-194188-g175.jpg) | `figures/jciinsight-10-194188-g175.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12643503.1/jciinsight-10-194188-g176.jpg) | `figures/jciinsight-10-194188-g176.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12643503.1/jciinsight-10-194188-s177.pdf?md5=8703fa93dfa1f78da1de9521642e4954) | `raw/supplements/jciinsight-10-194188-s177.pdf` | Save the named file. | source listed, live access untested | 13 |
| [Open source](https://www.ebi.ac.uk/pride/archive/projects/PXD061167) | `records/PRIDE-PXD061167-files.csv` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |
| [Open source](https://www.ebi.ac.uk/pride/archive/projects/PXD061167) | `records/PRIDE-PXD061167-files.json` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |

### Export notes

- Export the PRIDE file inventory as JSON and project those entries into the CSV below.
- **PRIDE-PXD061167-files.csv** · Export the columns in this order: `File Name,File Category,File Size (bytes),PRIDE File Accession,FTP Location`.

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/PRIDE-PXD061167.json` | JSON | Direct export |
| `figures/captions.txt` | TXT | Extract from XML |
| `figures/jciinsight-10-194188-g171.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/jciinsight-10-194188-g172.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/jciinsight-10-194188-g173.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/jciinsight-10-194188-g174.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/jciinsight-10-194188-g175.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/jciinsight-10-194188-g176.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `supplements/jciinsight-10-194188-s177__refine/page-0001-region-01-tile-1-1.png` | PNG | Convert jciinsight-10-194188-s177.pdf · page=1, tile_index=[0, 0] |
| `supplements/jciinsight-10-194188-s177__refine/page-0001-region-01-tile-2-1.png` | PNG | Convert jciinsight-10-194188-s177.pdf · page=1, tile_index=[0, 1] |
| `supplements/jciinsight-10-194188-s177__refine/page-0003-region-01.png` | PNG | Convert jciinsight-10-194188-s177.pdf · page=3, tile_index=[0, 0] |
| `supplements/jciinsight-10-194188-s177__refine/page-0005-region-01.png` | PNG | Convert jciinsight-10-194188-s177.pdf · page=5, tile_index=[0, 0] |
| `supplements/jciinsight-10-194188-s177__refine/page-0007-region-01.png` | PNG | Convert jciinsight-10-194188-s177.pdf · page=7, tile_index=[0, 0] |
| `supplements/jciinsight-10-194188-s177__refine/page-0009-region-01.png` | PNG | Convert jciinsight-10-194188-s177.pdf · page=9, tile_index=[0, 0] |
| `supplements/jciinsight-10-194188-s177__refine/page-0011-region-01.png` | PNG | Convert jciinsight-10-194188-s177.pdf · page=11, tile_index=[0, 0] |
| `supplements/jciinsight-10-194188-s177__refine/page-0014-region-01.png` | PNG | Convert jciinsight-10-194188-s177.pdf · page=14, tile_index=[0, 0] |
| `supplements/jciinsight-10-194188-s177__refine/page-0015-region-01.png` | PNG | Convert jciinsight-10-194188-s177.pdf · page=15, tile_index=[0, 0] |
| `supplements/jciinsight-10-194188-s177__refine/page-0016-region-01.png` | PNG | Convert jciinsight-10-194188-s177.pdf · page=16, tile_index=[0, 0] |
| `supplements/jciinsight-10-194188-s177__refine/page-0017-region-01.png` | PNG | Convert jciinsight-10-194188-s177.pdf · page=17, tile_index=[0, 0] |
| `supplements/jciinsight-10-194188-s177__refine/page-0024-region-01.png` | PNG | Convert jciinsight-10-194188-s177.pdf · page=24, tile_index=[0, 0] |
| `supplements/jciinsight-10-194188-s177__refine/content.md` | MD | Convert jciinsight-10-194188-s177.pdf |
| `records/PRIDE-PXD061167-files.csv` | CSV | Direct export |
| `records/PRIDE-PXD061167-files.json` | JSON | Direct export |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B022 --input downloads/B022 --out runs/B022
```

Expect `B022: 24/24 files ready`. Give your agent only `runs/B022/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
