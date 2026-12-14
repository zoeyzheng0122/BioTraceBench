# C011 · Study materials

App-based multimodal lifestyle-intervention for essential hypertension (HYPE): a decentralized randomised controlled trial

[Article](https://doi.org/10.3389/fdgth.2025.1672553) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**15 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C011/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12569480/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12569480.1/fdgth-07-1672553-g001.jpg) | `figures/fdgth-07-1672553-g001.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12569480.1/fdgth-07-1672553-g002.jpg) | `figures/fdgth-07-1672553-g002.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12569480.1/fdgth-07-1672553-g003.jpg) | `figures/fdgth-07-1672553-g003.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://drks.de/search/en/trial/DRKS00034348) | `records/Registry-DRKS00034348.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12569480.1/Datasheet1.pdf) | `raw/supplements/Datasheet1.pdf` | Save the named file. | source listed, live access untested | 10 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `figures/fdgth-07-1672553-g001.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/fdgth-07-1672553-g002.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/fdgth-07-1672553-g003.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `records/Registry-DRKS00034348.txt` | TXT | Direct export |
| `supplements/Datasheet1__refine/page-0001-region-01.png` | PNG | Convert Datasheet1.pdf · page=1, tile_index=[0, 0] |
| `supplements/Datasheet1__refine/page-0003-region-01.png` | PNG | Convert Datasheet1.pdf · page=3, tile_index=[0, 0] |
| `supplements/Datasheet1__refine/page-0006-region-01.png` | PNG | Convert Datasheet1.pdf · page=6, tile_index=[0, 0] |
| `supplements/Datasheet1__refine/page-0008-region-01.png` | PNG | Convert Datasheet1.pdf · page=8, tile_index=[0, 0] |
| `supplements/Datasheet1__refine/page-0009-region-01.png` | PNG | Convert Datasheet1.pdf · page=9, tile_index=[0, 0] |
| `supplements/Datasheet1__refine/page-0010-region-01.png` | PNG | Convert Datasheet1.pdf · page=10, tile_index=[0, 0] |
| `supplements/Datasheet1__refine/page-0013-region-02.png` | PNG | Convert Datasheet1.pdf · page=13, tile_index=[0, 0] |
| `supplements/Datasheet1__refine/page-0014-region-01.png` | PNG | Convert Datasheet1.pdf · page=14, tile_index=[0, 0] |
| `supplements/Datasheet1__refine/page-0015-region-01.png` | PNG | Convert Datasheet1.pdf · page=15, tile_index=[0, 0] |
| `supplements/Datasheet1__refine/content.md` | MD | Convert Datasheet1.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C011 --input downloads/C011 --out runs/C011
```

Expect `C011: 15/15 files ready`. Give your agent only `runs/C011/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
