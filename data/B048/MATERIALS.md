# B048 · Study materials

Ex vivo- generated lymphoid progenitors encompass both T cell and innate lymphoid cell fates

[Article](https://doi.org/10.3389/fimmu.2025.1617707) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**10 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B048/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE292844&targ=self&form=text&view=brief) | `records/GEO-GSE292844-project.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE292844&targ=gsm&form=text&view=brief) | `records/GEO-GSE292844-samples.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12325321/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12325321.1/fimmu-16-1617707-g001.jpg) | `figures/fimmu-16-1617707-g001.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12325321.1/fimmu-16-1617707-g002.jpg) | `figures/fimmu-16-1617707-g002.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12325321.1/fimmu-16-1617707-g003.jpg) | `figures/fimmu-16-1617707-g003.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12325321.1/fimmu-16-1617707-g004.jpg) | `figures/fimmu-16-1617707-g004.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE292nnn/GSE292844/soft/GSE292844_family.soft.gz) | `records/GEO-GSE292844-family.soft.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/ena/portal/api/filereport?accession=PRJNA1241729&result=read_run&fields=run_accession%2Cexperiment_accession%2Csample_accession%2Csecondary_sample_accession%2Cstudy_accession%2Csample_alias%2Csample_title%2Clibrary_name%2Cinstrument_platform%2Cinstrument_model&format=tsv&download=false) | `records/ENA-PRJNA1241729-run-metadata.tsv` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/GEO-GSE292844-project.txt` | TXT | Direct export |
| `records/GEO-GSE292844-samples.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `figures/captions.txt` | TXT | Extract from XML |
| `figures/fimmu-16-1617707-g001.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/fimmu-16-1617707-g002.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/fimmu-16-1617707-g003.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/fimmu-16-1617707-g004.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `records/GEO-GSE292844-family.soft.txt` | TXT | Direct export |
| `records/ENA-PRJNA1241729-run-metadata.tsv` | TSV | Direct export |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B048 --input downloads/B048 --out runs/B048
```

Expect `B048: 10/10 files ready`. Give your agent only `runs/B048/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
