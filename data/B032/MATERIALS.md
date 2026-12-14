# B032 · Study materials

A xeno-free human iPSC-derived prostate organoid platform for multilineage differentiation and genetic manipulation

[Article](https://doi.org/10.1016/j.crmeth.2026.101538) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**15 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B032/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/ena/portal/api/filereport?accession=PRJEB101277&result=read_run&fields=study_accession%2Csecondary_study_accession%2Csample_accession%2Cexperiment_accession%2Crun_accession%2Csample_title%2Cscientific_name%2Clibrary_strategy&format=json) | `records/PRJEB101277-record.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13615492/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | manual access | 2 |
| [Open source](https://www.ebi.ac.uk/ena/portal/api/filereport?accession=PRJEB101277&result=read_run&fields=study_accession%2Csecondary_study_accession%2Csample_accession%2Cexperiment_accession%2Crun_accession%2Csample_title%2Cscientific_name%2Clibrary_strategy&format=json) | `records/PRJEB101277-record.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://zenodo.org/api/records/20427357) | `records/Zenodo-20427357-record.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13615492.1/ga1.webp) | `raw/figures/ga1.webp` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13615492.1/gr1.webp) | `raw/figures/gr1.webp` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://zenodo.org/api/records/20427357) | `records/Zenodo-20427357-record.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13615492.1/mmc1.pdf) | `raw/supplements/mmc1.pdf` | Save the named file. | source listed, live access untested | 7 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/PRJEB101277-record.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `records/PRJEB101277-record.json` | JSON | Direct export |
| `records/Zenodo-20427357-record.json` | JSON | Direct export |
| `figures/captions.txt` | TXT | Extract from XML |
| `figures/ga1.png` | PNG | Convert ga1.webp · frame=0, tile_index=[0, 0] |
| `figures/gr1.png` | PNG | Convert gr1.webp · frame=0, tile_index=[0, 0] |
| `records/Zenodo-20427357-record.txt` | TXT | Direct export |
| `supplements/mmc1__refine/page-0002-region-01.png` | PNG | Convert mmc1.pdf · page=2, tile_index=[0, 0] |
| `supplements/mmc1__refine/page-0003-region-01.png` | PNG | Convert mmc1.pdf · page=3, tile_index=[0, 0] |
| `supplements/mmc1__refine/page-0004-region-01.png` | PNG | Convert mmc1.pdf · page=4, tile_index=[0, 0] |
| `supplements/mmc1__refine/page-0005-region-01.png` | PNG | Convert mmc1.pdf · page=5, tile_index=[0, 0] |
| `supplements/mmc1__refine/page-0006-region-01.png` | PNG | Convert mmc1.pdf · page=6, tile_index=[0, 0] |
| `supplements/mmc1__refine/page-0007-region-01.png` | PNG | Convert mmc1.pdf · page=7, tile_index=[0, 0] |
| `supplements/mmc1__refine/content.md` | MD | Convert mmc1.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B032 --input downloads/B032 --out runs/B032
```

Expect `B032: 15/15 files ready`. Give your agent only `runs/B032/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
