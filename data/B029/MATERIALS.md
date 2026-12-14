# B029 · Study materials

PTBP1 inhibition reprograms myogenesis to rescue impaired muscle regeneration in mdx mice through correcting E2A splicing

[Article](https://doi.org/10.1038/s41467-026-70669-9) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**43 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B029/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://api.figshare.com/v2/articles/29153381) | `records/Figshare-m9.figshare.29153381-record.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13121642/fullTextXML?format=xml) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://www.ebi.ac.uk/ena/portal/api/filereport?accession=PRJNA1337719&result=read_run&fields=study_accession,secondary_study_accession,sample_accession,experiment_accession,run_accession,sample_title,scientific_name,library_strategy&format=json) | `records/ENA-SRA-PRJNA1337719-runs.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://api.figshare.com/v2/articles/29153381) | `records/Figshare-m9.figshare.29153381-record.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13121642.1/41467_2026_70669_Fig10_HTML.jpg) | `figures/41467_2026_70669_Fig10_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13121642.1/41467_2026_70669_Fig1_HTML.jpg) | `figures/41467_2026_70669_Fig1_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13121642.1/41467_2026_70669_Fig2_HTML.jpg) | `figures/41467_2026_70669_Fig2_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13121642.1/41467_2026_70669_Fig3_HTML.jpg) | `figures/41467_2026_70669_Fig3_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13121642.1/41467_2026_70669_Fig4_HTML.jpg) | `figures/41467_2026_70669_Fig4_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13121642.1/41467_2026_70669_Fig5_HTML.jpg) | `figures/41467_2026_70669_Fig5_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13121642.1/41467_2026_70669_Fig6_HTML.jpg) | `figures/41467_2026_70669_Fig6_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13121642.1/41467_2026_70669_Fig7_HTML.jpg) | `figures/41467_2026_70669_Fig7_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13121642.1/41467_2026_70669_Fig8_HTML.jpg) | `figures/41467_2026_70669_Fig8_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13121642.1/41467_2026_70669_Fig9_HTML.jpg) | `figures/41467_2026_70669_Fig9_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/ena/portal/api/filereport?accession=PRJNA1337719&result=read_run&fields=study_accession,secondary_study_accession,sample_accession,experiment_accession,run_accession,sample_title,scientific_name,library_strategy&format=json) | `records/ENA-SRA-PRJNA1337719-runs.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE38417&targ=self&form=text&view=brief) | `records/GEO-GSE38417-project.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE38417&targ=gsm&form=text&view=brief) | `records/GEO-GSE38417-samples.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE79263&targ=self&form=text&view=brief) | `records/GEO-GSE79263-project.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE79263&targ=gsm&form=text&view=brief) | `records/GEO-GSE79263-samples.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13121642.1/41467_2026_70669_MOESM1_ESM.pdf?md5=aa96eaeef4c011cdf86c3cc931f2e769) | `raw/supplements/41467_2026_70669_MOESM1_ESM.pdf` | Save the named file. | source listed, live access untested | 17 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13121642.1/41467_2026_70669_MOESM2_ESM.pdf) | `raw/supplements/41467_2026_70669_MOESM2_ESM.pdf` | Save the named file. | source listed, live access untested | 6 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/Figshare-m9.figshare.29153381-record.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `records/ENA-SRA-PRJNA1337719-runs.json` | JSON | Direct export |
| `records/Figshare-m9.figshare.29153381-record.json` | JSON | Direct export |
| `figures/41467_2026_70669_Fig10_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41467_2026_70669_Fig1_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41467_2026_70669_Fig2_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41467_2026_70669_Fig3_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41467_2026_70669_Fig4_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41467_2026_70669_Fig5_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41467_2026_70669_Fig6_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41467_2026_70669_Fig7_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41467_2026_70669_Fig8_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41467_2026_70669_Fig9_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/captions.txt` | TXT | Extract from XML |
| `records/ENA-SRA-PRJNA1337719-runs.txt` | TXT | Direct export |
| `records/GEO-GSE38417-project.txt` | TXT | Direct export |
| `records/GEO-GSE38417-samples.txt` | TXT | Direct export |
| `records/GEO-GSE79263-project.txt` | TXT | Direct export |
| `records/GEO-GSE79263-samples.txt` | TXT | Direct export |
| `supplements/41467_2026_70669_MOESM1_ESM__refine/page-0001-region-01.png` | PNG | Convert 41467_2026_70669_MOESM1_ESM.pdf · page=1, tile_index=[0, 0] |
| `supplements/41467_2026_70669_MOESM1_ESM__refine/page-0006-region-01.png` | PNG | Convert 41467_2026_70669_MOESM1_ESM.pdf · page=6, tile_index=[0, 0] |
| `supplements/41467_2026_70669_MOESM1_ESM__refine/page-0006-region-02.png` | PNG | Convert 41467_2026_70669_MOESM1_ESM.pdf · page=6, tile_index=[0, 0] |
| `supplements/41467_2026_70669_MOESM1_ESM__refine/page-0007-region-01.png` | PNG | Convert 41467_2026_70669_MOESM1_ESM.pdf · page=7, tile_index=[0, 0] |
| `supplements/41467_2026_70669_MOESM1_ESM__refine/page-0007-region-02.png` | PNG | Convert 41467_2026_70669_MOESM1_ESM.pdf · page=7, tile_index=[0, 0] |
| `supplements/41467_2026_70669_MOESM1_ESM__refine/page-0008-region-01.png` | PNG | Convert 41467_2026_70669_MOESM1_ESM.pdf · page=8, tile_index=[0, 0] |
| `supplements/41467_2026_70669_MOESM1_ESM__refine/page-0008-region-02.png` | PNG | Convert 41467_2026_70669_MOESM1_ESM.pdf · page=8, tile_index=[0, 0] |
| `supplements/41467_2026_70669_MOESM1_ESM__refine/page-0009-region-01.png` | PNG | Convert 41467_2026_70669_MOESM1_ESM.pdf · page=9, tile_index=[0, 0] |
| `supplements/41467_2026_70669_MOESM1_ESM__refine/page-0009-region-02.png` | PNG | Convert 41467_2026_70669_MOESM1_ESM.pdf · page=9, tile_index=[0, 0] |
| `supplements/41467_2026_70669_MOESM1_ESM__refine/page-0009-region-03.png` | PNG | Convert 41467_2026_70669_MOESM1_ESM.pdf · page=9, tile_index=[0, 0] |
| `supplements/41467_2026_70669_MOESM1_ESM__refine/page-0010-region-01.png` | PNG | Convert 41467_2026_70669_MOESM1_ESM.pdf · page=10, tile_index=[0, 0] |
| `supplements/41467_2026_70669_MOESM1_ESM__refine/page-0010-region-02.png` | PNG | Convert 41467_2026_70669_MOESM1_ESM.pdf · page=10, tile_index=[0, 0] |
| `supplements/41467_2026_70669_MOESM1_ESM__refine/page-0011-region-01.png` | PNG | Convert 41467_2026_70669_MOESM1_ESM.pdf · page=11, tile_index=[0, 0] |
| `supplements/41467_2026_70669_MOESM1_ESM__refine/page-0011-region-02.png` | PNG | Convert 41467_2026_70669_MOESM1_ESM.pdf · page=11, tile_index=[0, 0] |
| `supplements/41467_2026_70669_MOESM1_ESM__refine/page-0012-region-01.png` | PNG | Convert 41467_2026_70669_MOESM1_ESM.pdf · page=12, tile_index=[0, 0] |
| `supplements/41467_2026_70669_MOESM1_ESM__refine/page-0012-region-02.png` | PNG | Convert 41467_2026_70669_MOESM1_ESM.pdf · page=12, tile_index=[0, 0] |
| `supplements/41467_2026_70669_MOESM1_ESM__refine/content.md` | MD | Convert 41467_2026_70669_MOESM1_ESM.pdf |
| `supplements/41467_2026_70669_MOESM2_ESM__refine/page-0001-region-01.png` | PNG | Convert 41467_2026_70669_MOESM2_ESM.pdf · page=1, tile_index=[0, 0] |
| `supplements/41467_2026_70669_MOESM2_ESM__refine/page-0002-region-01.png` | PNG | Convert 41467_2026_70669_MOESM2_ESM.pdf · page=2, tile_index=[0, 0] |
| `supplements/41467_2026_70669_MOESM2_ESM__refine/page-0003-region-01.png` | PNG | Convert 41467_2026_70669_MOESM2_ESM.pdf · page=3, tile_index=[0, 0] |
| `supplements/41467_2026_70669_MOESM2_ESM__refine/page-0004-region-01.png` | PNG | Convert 41467_2026_70669_MOESM2_ESM.pdf · page=4, tile_index=[0, 0] |
| `supplements/41467_2026_70669_MOESM2_ESM__refine/page-0005-region-01.png` | PNG | Convert 41467_2026_70669_MOESM2_ESM.pdf · page=5, tile_index=[0, 0] |
| `supplements/41467_2026_70669_MOESM2_ESM__refine/content.md` | MD | Convert 41467_2026_70669_MOESM2_ESM.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B029 --input downloads/B029 --out runs/B029
```

Expect `B029: 43/43 files ready`. Give your agent only `runs/B029/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
