# B012 · Study materials

Stereotyped Subclones Revealed by High‐Density Single‐Cell Lineage Tracing Support Robust Development

[Article](https://doi.org/10.1002/advs.202406208) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**27 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B012/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/ena/portal/api/filereport?accession=PRJNA1099925&result=read_run&fields=study_accession,secondary_study_accession,sample_accession,secondary_sample_accession,experiment_accession,run_accession,scientific_name,sample_title,library_name,library_strategy,library_source,library_selection,instrument_platform,instrument_model&format=json) | `records/ENA-PRJNA1099925-runs.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12376543/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | manual access | 1 |
| [Open source](https://www.ebi.ac.uk/ena/portal/api/filereport?accession=PRJNA1099925&result=read_run&fields=study_accession,secondary_study_accession,sample_accession,secondary_sample_accession,experiment_accession,run_accession,scientific_name,sample_title,library_name,library_strategy,library_source,library_selection,instrument_platform,instrument_model&format=json) | `records/ENA-PRJNA1099925-runs.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12376543.1/ADVS-12-2406208-g001.jpg) | `figures/ADVS-12-2406208-g001.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12376543.1/ADVS-12-2406208-g002.jpg) | `figures/ADVS-12-2406208-g002.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12376543.1/ADVS-12-2406208-g003.jpg) | `figures/ADVS-12-2406208-g003.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12376543.1/ADVS-12-2406208-g004.jpg) | `figures/ADVS-12-2406208-g004.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12376543.1/ADVS-12-2406208-g005.jpg) | `figures/ADVS-12-2406208-g005.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12376543.1/ADVS-12-2406208-g006.jpg) | `figures/ADVS-12-2406208-g006.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12376543.1/ADVS-12-2406208-s002.pdf) | `raw/supplements/ADVS-12-2406208-s002.pdf` | Save the named file. | source listed, live access untested | 15 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12376543.1/ADVS-12-2406208-s003.xlsx) | `raw/supplements/ADVS-12-2406208-s003.xlsx` | Save the named file. | source listed, live access untested | 3 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/ENA-PRJNA1099925-runs.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `records/ENA-PRJNA1099925-runs.json` | JSON | Direct export |
| `figures/ADVS-12-2406208-g001.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ADVS-12-2406208-g002.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ADVS-12-2406208-g003.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ADVS-12-2406208-g004.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ADVS-12-2406208-g005.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/ADVS-12-2406208-g006.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `supplements/ADVS-12-2406208-s002__refine/page-0001-region-01.png` | PNG | Convert ADVS-12-2406208-s002.pdf · page=1, tile_index=[0, 0] |
| `supplements/ADVS-12-2406208-s002__refine/page-0007-region-01.png` | PNG | Convert ADVS-12-2406208-s002.pdf · page=7, tile_index=[0, 0] |
| `supplements/ADVS-12-2406208-s002__refine/page-0009-region-01-tile-1-1.png` | PNG | Convert ADVS-12-2406208-s002.pdf · page=9, tile_index=[0, 0] |
| `supplements/ADVS-12-2406208-s002__refine/page-0009-region-01-tile-2-1.png` | PNG | Convert ADVS-12-2406208-s002.pdf · page=9, tile_index=[0, 1] |
| `supplements/ADVS-12-2406208-s002__refine/page-0011-region-01.png` | PNG | Convert ADVS-12-2406208-s002.pdf · page=11, tile_index=[0, 0] |
| `supplements/ADVS-12-2406208-s002__refine/page-0013-region-01-tile-1-1.png` | PNG | Convert ADVS-12-2406208-s002.pdf · page=13, tile_index=[0, 0] |
| `supplements/ADVS-12-2406208-s002__refine/page-0013-region-01-tile-2-1.png` | PNG | Convert ADVS-12-2406208-s002.pdf · page=13, tile_index=[0, 1] |
| `supplements/ADVS-12-2406208-s002__refine/page-0015-region-01-tile-1-1.png` | PNG | Convert ADVS-12-2406208-s002.pdf · page=15, tile_index=[0, 0] |
| `supplements/ADVS-12-2406208-s002__refine/page-0015-region-01-tile-2-1.png` | PNG | Convert ADVS-12-2406208-s002.pdf · page=15, tile_index=[0, 1] |
| `supplements/ADVS-12-2406208-s002__refine/page-0017-region-01.png` | PNG | Convert ADVS-12-2406208-s002.pdf · page=17, tile_index=[0, 0] |
| `supplements/ADVS-12-2406208-s002__refine/page-0019-region-01-tile-1-1.png` | PNG | Convert ADVS-12-2406208-s002.pdf · page=19, tile_index=[0, 0] |
| `supplements/ADVS-12-2406208-s002__refine/page-0019-region-01-tile-2-1.png` | PNG | Convert ADVS-12-2406208-s002.pdf · page=19, tile_index=[0, 1] |
| `supplements/ADVS-12-2406208-s002__refine/page-0021-region-01.png` | PNG | Convert ADVS-12-2406208-s002.pdf · page=21, tile_index=[0, 0] |
| `supplements/ADVS-12-2406208-s002__refine/page-0023-region-01.png` | PNG | Convert ADVS-12-2406208-s002.pdf · page=23, tile_index=[0, 0] |
| `supplements/ADVS-12-2406208-s002__refine/content.md` | MD | Convert ADVS-12-2406208-s002.pdf |
| `supplements/ADVS-12-2406208-s003__refine/Table_S1.tsv` | TSV | Convert ADVS-12-2406208-s003.xlsx · worksheet=Table S1 |
| `supplements/ADVS-12-2406208-s003__refine/Table_S2.tsv` | TSV | Convert ADVS-12-2406208-s003.xlsx · worksheet=Table S2 |
| `supplements/ADVS-12-2406208-s003__refine/source-notes.md` | MD | Convert ADVS-12-2406208-s003.xlsx |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B012 --input downloads/B012 --out runs/B012
```

Expect `B012: 27/27 files ready`. Give your agent only `runs/B012/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
