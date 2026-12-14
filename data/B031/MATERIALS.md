# B031 · Study materials

9-cis-Retinoic Acid Improves Disease Modelling in iPSC-Derived Liver Organoids

[Article](https://doi.org/10.3390/cells14130983) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**24 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B031/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://zenodo.org/api/records/15095698) | `records/Zenodo-15095698-record.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12249327/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | manual access | 2 |
| [Open source](https://zenodo.org/api/records/15095698) | `records/Zenodo-15095698-record.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12249327.1/cells-14-00983-g001.jpg) | `figures/cells-14-00983-g001.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12249327.1/cells-14-00983-g002.jpg) | `figures/cells-14-00983-g002.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12249327.1/cells-14-00983-g003.jpg) | `figures/cells-14-00983-g003.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12249327.1/cells-14-00983-g004.jpg) | `figures/cells-14-00983-g004.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12249327.1/cells-14-00983-g005.jpg) | `figures/cells-14-00983-g005.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12249327.1/cells-14-00983-g006.jpg) | `figures/cells-14-00983-g006.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE292959&targ=self&form=text&view=brief) | `records/GEO-GSE292959-project.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE292959&targ=gsm&form=text&view=brief) | `records/GEO-GSE292959-samples.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12249327.1/cells-14-00983-s001.zip?md5=1b50b1cb4c10f8f0b33a79d1343b8197) | `raw/supplements/cells-3686757-supplementary.pdf` | Extract cells-3686757-supplementary.pdf from the archive. | source listed, live access untested | 10 |
| [Open source](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE292nnn/GSE292959/soft/GSE292959_family.soft.gz) | `records/GEO-GSE292959-family.soft.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/ena/portal/api/filereport?accession=PRJNA1242238&result=read_run&fields=run_accession%2Cexperiment_accession%2Csample_accession%2Csecondary_sample_accession%2Cstudy_accession%2Csample_alias%2Csample_title%2Clibrary_name%2Cinstrument_platform%2Cinstrument_model&format=tsv&download=false) | `records/ENA-PRJNA1242238-run-metadata.tsv` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/Zenodo-15095698-record.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `records/Zenodo-15095698-record.json` | JSON | Direct export |
| `figures/captions.txt` | TXT | Extract from XML |
| `figures/cells-14-00983-g001.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/cells-14-00983-g002.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/cells-14-00983-g003.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/cells-14-00983-g004.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/cells-14-00983-g005.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/cells-14-00983-g006.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `records/GEO-GSE292959-project.txt` | TXT | Direct export |
| `records/GEO-GSE292959-samples.txt` | TXT | Direct export |
| `supplements/cells-3686757-supplementary__refine/page-0001-region-01.png` | PNG | Convert cells-3686757-supplementary.pdf · page=1, tile_index=[0, 0] |
| `supplements/cells-3686757-supplementary__refine/page-0002-region-01.png` | PNG | Convert cells-3686757-supplementary.pdf · page=2, tile_index=[0, 0] |
| `supplements/cells-3686757-supplementary__refine/page-0002-region-02.png` | PNG | Convert cells-3686757-supplementary.pdf · page=2, tile_index=[0, 0] |
| `supplements/cells-3686757-supplementary__refine/page-0003-region-01.png` | PNG | Convert cells-3686757-supplementary.pdf · page=3, tile_index=[0, 0] |
| `supplements/cells-3686757-supplementary__refine/page-0004-region-01.png` | PNG | Convert cells-3686757-supplementary.pdf · page=4, tile_index=[0, 0] |
| `supplements/cells-3686757-supplementary__refine/page-0004-region-02.png` | PNG | Convert cells-3686757-supplementary.pdf · page=4, tile_index=[0, 0] |
| `supplements/cells-3686757-supplementary__refine/page-0005-region-01.png` | PNG | Convert cells-3686757-supplementary.pdf · page=5, tile_index=[0, 0] |
| `supplements/cells-3686757-supplementary__refine/page-0006-region-01.png` | PNG | Convert cells-3686757-supplementary.pdf · page=6, tile_index=[0, 0] |
| `supplements/cells-3686757-supplementary__refine/page-0006-region-02.png` | PNG | Convert cells-3686757-supplementary.pdf · page=6, tile_index=[0, 0] |
| `supplements/cells-3686757-supplementary__refine/content.md` | MD | Convert cells-3686757-supplementary.pdf |
| `records/GEO-GSE292959-family.soft.txt` | TXT | Direct export |
| `records/ENA-PRJNA1242238-run-metadata.tsv` | TSV | Direct export |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B031 --input downloads/B031 --out runs/B031
```

Expect `B031: 24/24 files ready`. Give your agent only `runs/B031/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
