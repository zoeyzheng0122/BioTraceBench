# B013 · Study materials

Anti-resonance in developmental signaling regulates cell fate decisions

[Article](https://doi.org/10.7554/eLife.107794) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**13 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B013/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12823063/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | manual access | 1 |
| [Open source](https://zenodo.org/api/records/17874586) | `records/Zenodo-17874586.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12823063.1/elife-107794-app2-fig1.jpg) | `figures/elife-107794-app2-fig1.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12823063.1/elife-107794-app3-fig1.jpg) | `figures/elife-107794-app3-fig1.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12823063.1/elife-107794-fig1-figsupp1.jpg) | `figures/elife-107794-fig1-figsupp1.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12823063.1/elife-107794-fig1.jpg) | `figures/elife-107794-fig1.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12823063.1/elife-107794-fig2-figsupp1.jpg) | `figures/elife-107794-fig2-figsupp1.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12823063.1/elife-107794-fig2.jpg) | `figures/elife-107794-fig2.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12823063.1/elife-107794-fig3-figsupp1.jpg) | `figures/elife-107794-fig3-figsupp1.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12823063.1/elife-107794-fig3.jpg) | `figures/elife-107794-fig3.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12823063.1/elife-107794-fig4.jpg) | `figures/elife-107794-fig4.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12823063.1/elife-107794-fig5-figsupp1.jpg) | `figures/elife-107794-fig5-figsupp1.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12823063.1/elife-107794-fig5.jpg) | `figures/elife-107794-fig5.jpg` | Save the named file. | source listed, live access untested | 1 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/Zenodo-17874586.json` | JSON | Direct export |
| `figures/elife-107794-app2-fig1.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/elife-107794-app3-fig1.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/elife-107794-fig1-figsupp1.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/elife-107794-fig1.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/elife-107794-fig2-figsupp1.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/elife-107794-fig2.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/elife-107794-fig3-figsupp1.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/elife-107794-fig3.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/elife-107794-fig4.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/elife-107794-fig5-figsupp1.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/elife-107794-fig5.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B013 --input downloads/B013 --out runs/B013
```

Expect `B013: 13/13 files ready`. Give your agent only `runs/B013/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
