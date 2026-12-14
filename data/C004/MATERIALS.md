# C004 · Study materials

BRUIN CLL-313: Randomized Phase III Trial of Pirtobrutinib Versus Bendamustine Plus Rituximab in Untreated Patients With Chronic Lymphocytic Leukemia/Small Lymphocytic Lymphoma

[Article](https://doi.org/10.1200/JCO-25-02380) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**32 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C004/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12904224/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 1 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT05023980) | `records/ClinicalTrials-NCT05023980.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12904224.1/jco-44-466-g001.jpg) | `raw/figures/jco-44-466-g001.jpg` | Save the named file. | source listed, live access untested | 6 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12904224.1/jco-44-466-g002.jpg) | `raw/figures/jco-44-466-g002.jpg` | Save the named file. | source listed, live access untested | 6 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12904224.1/jco-44-466-g003.jpg) | `raw/figures/jco-44-466-g003.jpg` | Save the named file. | source listed, live access untested | 4 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12904224.1/jco-44-466-g004.jpg) | `raw/figures/jco-44-466-g004.jpg` | Save the named file. | source listed, live access untested | 4 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12904224.1/jco-44-466-g005.jpg) | `raw/figures/jco-44-466-g005.jpg` | Save the named file. | source listed, live access untested | 9 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12904224/supplementaryFiles) | `raw/supplements/jco-44-466-s002.pdf` | Extract the named file from the archive. | source listed, live access untested | 1 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/ClinicalTrials-NCT05023980.json` | JSON | Direct export |
| `figures/jco-44-466-g001-tile-1-1.png` | PNG | Convert jco-44-466-g001.jpg · frame=0, tile_index=[0, 0] |
| `figures/jco-44-466-g001-tile-1-2.png` | PNG | Convert jco-44-466-g001.jpg · frame=0, tile_index=[1, 0] |
| `figures/jco-44-466-g001-tile-1-3.png` | PNG | Convert jco-44-466-g001.jpg · frame=0, tile_index=[2, 0] |
| `figures/jco-44-466-g001-tile-2-1.png` | PNG | Convert jco-44-466-g001.jpg · frame=0, tile_index=[0, 1] |
| `figures/jco-44-466-g001-tile-2-2.png` | PNG | Convert jco-44-466-g001.jpg · frame=0, tile_index=[1, 1] |
| `figures/jco-44-466-g001-tile-2-3.png` | PNG | Convert jco-44-466-g001.jpg · frame=0, tile_index=[2, 1] |
| `figures/jco-44-466-g002-tile-1-1.png` | PNG | Convert jco-44-466-g002.jpg · frame=0, tile_index=[0, 0] |
| `figures/jco-44-466-g002-tile-1-2.png` | PNG | Convert jco-44-466-g002.jpg · frame=0, tile_index=[1, 0] |
| `figures/jco-44-466-g002-tile-2-1.png` | PNG | Convert jco-44-466-g002.jpg · frame=0, tile_index=[0, 1] |
| `figures/jco-44-466-g002-tile-2-2.png` | PNG | Convert jco-44-466-g002.jpg · frame=0, tile_index=[1, 1] |
| `figures/jco-44-466-g002-tile-3-1.png` | PNG | Convert jco-44-466-g002.jpg · frame=0, tile_index=[0, 2] |
| `figures/jco-44-466-g002-tile-3-2.png` | PNG | Convert jco-44-466-g002.jpg · frame=0, tile_index=[1, 2] |
| `figures/jco-44-466-g003-tile-1-1.png` | PNG | Convert jco-44-466-g003.jpg · frame=0, tile_index=[0, 0] |
| `figures/jco-44-466-g003-tile-1-2.png` | PNG | Convert jco-44-466-g003.jpg · frame=0, tile_index=[1, 0] |
| `figures/jco-44-466-g003-tile-2-1.png` | PNG | Convert jco-44-466-g003.jpg · frame=0, tile_index=[0, 1] |
| `figures/jco-44-466-g003-tile-2-2.png` | PNG | Convert jco-44-466-g003.jpg · frame=0, tile_index=[1, 1] |
| `figures/jco-44-466-g004-tile-1-1.png` | PNG | Convert jco-44-466-g004.jpg · frame=0, tile_index=[0, 0] |
| `figures/jco-44-466-g004-tile-1-2.png` | PNG | Convert jco-44-466-g004.jpg · frame=0, tile_index=[1, 0] |
| `figures/jco-44-466-g004-tile-2-1.png` | PNG | Convert jco-44-466-g004.jpg · frame=0, tile_index=[0, 1] |
| `figures/jco-44-466-g004-tile-2-2.png` | PNG | Convert jco-44-466-g004.jpg · frame=0, tile_index=[1, 1] |
| `figures/jco-44-466-g005-tile-1-1.png` | PNG | Convert jco-44-466-g005.jpg · frame=0, tile_index=[0, 0] |
| `figures/jco-44-466-g005-tile-1-2.png` | PNG | Convert jco-44-466-g005.jpg · frame=0, tile_index=[1, 0] |
| `figures/jco-44-466-g005-tile-1-3.png` | PNG | Convert jco-44-466-g005.jpg · frame=0, tile_index=[2, 0] |
| `figures/jco-44-466-g005-tile-2-1.png` | PNG | Convert jco-44-466-g005.jpg · frame=0, tile_index=[0, 1] |
| `figures/jco-44-466-g005-tile-2-2.png` | PNG | Convert jco-44-466-g005.jpg · frame=0, tile_index=[1, 1] |
| `figures/jco-44-466-g005-tile-2-3.png` | PNG | Convert jco-44-466-g005.jpg · frame=0, tile_index=[2, 1] |
| `figures/jco-44-466-g005-tile-3-1.png` | PNG | Convert jco-44-466-g005.jpg · frame=0, tile_index=[0, 2] |
| `figures/jco-44-466-g005-tile-3-2.png` | PNG | Convert jco-44-466-g005.jpg · frame=0, tile_index=[1, 2] |
| `figures/jco-44-466-g005-tile-3-3.png` | PNG | Convert jco-44-466-g005.jpg · frame=0, tile_index=[2, 2] |
| `supplements/jco-44-466-s002__refine/content.md` | MD | Convert jco-44-466-s002.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C004 --input downloads/C004 --out runs/C004
```

Expect `C004: 32/32 files ready`. Give your agent only `runs/C004/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
