# B028 · Study materials

Loss of calcium‐dependent phospholipase A2 contributes to multi‐omic changes in mouse denervated skeletal muscle

[Article](https://doi.org/10.14814/phy2.70906) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**15 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B028/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://api.figshare.com/v2/articles/32125855) | `records/Figshare-32125855.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13239658/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | manual access | 2 |
| [Open source](https://api.figshare.com/v2/articles/32125855) | `records/Figshare-32125855.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13239658.1/PHY2-14-e70906-g001.jpg) | `figures/PHY2-14-e70906-g001.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13239658.1/PHY2-14-e70906-g002.jpg) | `figures/PHY2-14-e70906-g002.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13239658.1/PHY2-14-e70906-g003.jpg) | `figures/PHY2-14-e70906-g003.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13239658.1/PHY2-14-e70906-g004.jpg) | `figures/PHY2-14-e70906-g004.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13239658.1/PHY2-14-e70906-g005.jpg) | `figures/PHY2-14-e70906-g005.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13239658.1/PHY2-14-e70906-g006.jpg) | `figures/PHY2-14-e70906-g006.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13239658.1/PHY2-14-e70906-g007.jpg) | `figures/PHY2-14-e70906-g007.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13239658.1/PHY2-14-e70906-g008.jpg) | `figures/PHY2-14-e70906-g008.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13239658.1/PHY2-14-e70906-g009.jpg) | `figures/PHY2-14-e70906-g009.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13239658.1/PHY2-14-e70906-g010.jpg) | `figures/PHY2-14-e70906-g010.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13239658.1/PHY2-14-e70906-g011.jpg) | `figures/PHY2-14-e70906-g011.jpg` | Save the named file. | source listed, live access untested | 1 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/Figshare-32125855.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `records/Figshare-32125855.json` | JSON | Direct export |
| `figures/PHY2-14-e70906-g001.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/PHY2-14-e70906-g002.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/PHY2-14-e70906-g003.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/PHY2-14-e70906-g004.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/PHY2-14-e70906-g005.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/PHY2-14-e70906-g006.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/PHY2-14-e70906-g007.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/PHY2-14-e70906-g008.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/PHY2-14-e70906-g009.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/PHY2-14-e70906-g010.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/PHY2-14-e70906-g011.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/captions.txt` | TXT | Extract from XML |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B028 --input downloads/B028 --out runs/B028
```

Expect `B028: 15/15 files ready`. Give your agent only `runs/B028/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
