# B021 · Study materials

Hypothyroidism impairs skeletal muscle regeneration after injury by altering myogenic and nonmyogenic pathways

[Article](https://doi.org/10.1172/jci.insight.197761) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**32 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B021/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE311479&targ=self&form=text&view=brief) | `records/GEO-GSE311479-project.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE311479&targ=gsm&form=text&view=brief) | `records/GEO-GSE311479-samples.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13043096/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | manual access | 2 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13043096.1/jciinsight-11-197761-g168.jpg) | `figures/jciinsight-11-197761-g168.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13043096.1/jciinsight-11-197761-g169.jpg) | `figures/jciinsight-11-197761-g169.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13043096.1/jciinsight-11-197761-g170.jpg) | `figures/jciinsight-11-197761-g170.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13043096.1/jciinsight-11-197761-g171.jpg) | `figures/jciinsight-11-197761-g171.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13043096.1/jciinsight-11-197761-g172.jpg) | `figures/jciinsight-11-197761-g172.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13043096.1/jciinsight-11-197761-g173.jpg) | `figures/jciinsight-11-197761-g173.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13043096.1/jciinsight-11-197761-g174.jpg) | `figures/jciinsight-11-197761-g174.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13043096.1/jciinsight-11-197761-s176.pdf) | `raw/supplements/jciinsight-11-197761-s176.pdf` | Save the named file. | source listed, live access untested | 21 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/GEO-GSE311479-project.txt` | TXT | Direct export |
| `records/GEO-GSE311479-samples.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `figures/captions.txt` | TXT | Extract from XML |
| `figures/jciinsight-11-197761-g168.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/jciinsight-11-197761-g169.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/jciinsight-11-197761-g170.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/jciinsight-11-197761-g171.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/jciinsight-11-197761-g172.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/jciinsight-11-197761-g173.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/jciinsight-11-197761-g174.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `supplements/jciinsight-11-197761-s176__refine/page-0002-region-01.png` | PNG | Convert jciinsight-11-197761-s176.pdf · page=2, tile_index=[0, 0] |
| `supplements/jciinsight-11-197761-s176__refine/page-0003-region-01.png` | PNG | Convert jciinsight-11-197761-s176.pdf · page=3, tile_index=[0, 0] |
| `supplements/jciinsight-11-197761-s176__refine/page-0004-region-01.png` | PNG | Convert jciinsight-11-197761-s176.pdf · page=4, tile_index=[0, 0] |
| `supplements/jciinsight-11-197761-s176__refine/page-0005-region-01.png` | PNG | Convert jciinsight-11-197761-s176.pdf · page=5, tile_index=[0, 0] |
| `supplements/jciinsight-11-197761-s176__refine/page-0007-region-01.png` | PNG | Convert jciinsight-11-197761-s176.pdf · page=7, tile_index=[0, 0] |
| `supplements/jciinsight-11-197761-s176__refine/page-0008-region-01.png` | PNG | Convert jciinsight-11-197761-s176.pdf · page=8, tile_index=[0, 0] |
| `supplements/jciinsight-11-197761-s176__refine/page-0009-region-01.png` | PNG | Convert jciinsight-11-197761-s176.pdf · page=9, tile_index=[0, 0] |
| `supplements/jciinsight-11-197761-s176__refine/page-0010-region-01.png` | PNG | Convert jciinsight-11-197761-s176.pdf · page=10, tile_index=[0, 0] |
| `supplements/jciinsight-11-197761-s176__refine/page-0011-region-01.png` | PNG | Convert jciinsight-11-197761-s176.pdf · page=11, tile_index=[0, 0] |
| `supplements/jciinsight-11-197761-s176__refine/page-0012-region-01.png` | PNG | Convert jciinsight-11-197761-s176.pdf · page=12, tile_index=[0, 0] |
| `supplements/jciinsight-11-197761-s176__refine/page-0013-region-01.png` | PNG | Convert jciinsight-11-197761-s176.pdf · page=13, tile_index=[0, 0] |
| `supplements/jciinsight-11-197761-s176__refine/page-0014-region-01.png` | PNG | Convert jciinsight-11-197761-s176.pdf · page=14, tile_index=[0, 0] |
| `supplements/jciinsight-11-197761-s176__refine/page-0015-region-01.png` | PNG | Convert jciinsight-11-197761-s176.pdf · page=15, tile_index=[0, 0] |
| `supplements/jciinsight-11-197761-s176__refine/page-0016-region-01.png` | PNG | Convert jciinsight-11-197761-s176.pdf · page=16, tile_index=[0, 0] |
| `supplements/jciinsight-11-197761-s176__refine/page-0017-region-01.png` | PNG | Convert jciinsight-11-197761-s176.pdf · page=17, tile_index=[0, 0] |
| `supplements/jciinsight-11-197761-s176__refine/page-0018-region-01.png` | PNG | Convert jciinsight-11-197761-s176.pdf · page=18, tile_index=[0, 0] |
| `supplements/jciinsight-11-197761-s176__refine/page-0019-region-01.png` | PNG | Convert jciinsight-11-197761-s176.pdf · page=19, tile_index=[0, 0] |
| `supplements/jciinsight-11-197761-s176__refine/page-0020-region-01.png` | PNG | Convert jciinsight-11-197761-s176.pdf · page=20, tile_index=[0, 0] |
| `supplements/jciinsight-11-197761-s176__refine/page-0021-region-01.png` | PNG | Convert jciinsight-11-197761-s176.pdf · page=21, tile_index=[0, 0] |
| `supplements/jciinsight-11-197761-s176__refine/page-0022-region-01.png` | PNG | Convert jciinsight-11-197761-s176.pdf · page=22, tile_index=[0, 0] |
| `supplements/jciinsight-11-197761-s176__refine/content.md` | MD | Convert jciinsight-11-197761-s176.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B021 --input downloads/B021 --out runs/B021
```

Expect `B021: 32/32 files ready`. Give your agent only `runs/B021/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
