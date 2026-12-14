# B045 · Study materials

SLAMF7 defines subsets of human effector CD8 T cells

[Article](https://doi.org/10.1038/s41598-024-80971-5) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**26 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B045/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE282172&targ=self&form=text&view=brief) | `records/GSE282172-project.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE282172&targ=gsm&form=text&view=brief) | `records/GSE282172-samples.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11680708.1/PMC11680708.1.xml) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11680708.1/41598_2024_80971_Fig1_HTML.jpg) | `figures/41598_2024_80971_Fig1_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11680708.1/41598_2024_80971_Fig2_HTML.jpg) | `figures/41598_2024_80971_Fig2_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11680708.1/41598_2024_80971_Fig3_HTML.jpg) | `figures/41598_2024_80971_Fig3_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11680708.1/41598_2024_80971_Fig4_HTML.jpg) | `figures/41598_2024_80971_Fig4_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11680708.1/41598_2024_80971_Fig5_HTML.jpg) | `figures/41598_2024_80971_Fig5_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC11680708.1/41598_2024_80971_MOESM1_ESM.pdf) | `raw/supplements/41598_2024_80971_MOESM1_ESM.pdf` | Save the named file. | source listed, live access untested | 13 |
| [Open source](https://www.ebi.ac.uk/ena/browser/api/xml/SAMN44795456) | `records/ENA-PRJNA1187529/SAMN44795456.xml` | Export the indicated record or selected fields in the target format. | manual access | 1 |
| [Open source](https://www.ebi.ac.uk/ena/browser/api/xml/SRX26753616) | `records/ENA-PRJNA1187529/SRX26753616.xml` | Export the indicated record or selected fields in the target format. | manual access | 1 |
| [Open source](https://www.ebi.ac.uk/ena/browser/view/PRJNA1187529) | `records/ENA-PRJNA1187529/ENA_source_annotations.csv` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |
| [Open source](https://www.ebi.ac.uk/ena/portal/api/filereport?accession=PRJNA1187529&result=read_run&fields=run_accession%2Cstudy_accession%2Csample_accession%2Csecondary_sample_accession%2Csample_alias%2Csample_title%2Cexperiment_accession%2Cexperiment_alias%2Cinstrument_model%2Clibrary_strategy%2Clibrary_layout%2Clibrary_name&format=json) | `records/ENA-PRJNA1187529/ena-run-annotations.json` | Export the indicated record or selected fields in the target format. | manual access | 1 |

### Export notes

- Export the ENA source annotations for the project in the folder name, with one row per run.
- **ENA_source_annotations.csv** · Export the columns in this order: `run_accession,study_accession,sample_accession,secondary_sample_accession,sample_alias,sample_title,experiment_accession,experiment_alias,instrument_model,library_strategy,library_layout,library_name`.

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/GSE282172-project.txt` | TXT | Direct export |
| `records/GSE282172-samples.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `figures/41598_2024_80971_Fig1_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2024_80971_Fig2_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2024_80971_Fig3_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2024_80971_Fig4_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2024_80971_Fig5_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/captions.txt` | TXT | Extract from XML |
| `supplements/41598_2024_80971_MOESM1_ESM__refine/page-0001-region-01.png` | PNG | Convert 41598_2024_80971_MOESM1_ESM.pdf · page=1, tile_index=[0, 0] |
| `supplements/41598_2024_80971_MOESM1_ESM__refine/page-0002-region-01-tile-1-1.png` | PNG | Convert 41598_2024_80971_MOESM1_ESM.pdf · page=2, tile_index=[0, 0] |
| `supplements/41598_2024_80971_MOESM1_ESM__refine/page-0002-region-01-tile-1-2.png` | PNG | Convert 41598_2024_80971_MOESM1_ESM.pdf · page=2, tile_index=[1, 0] |
| `supplements/41598_2024_80971_MOESM1_ESM__refine/page-0002-region-01-tile-2-1.png` | PNG | Convert 41598_2024_80971_MOESM1_ESM.pdf · page=2, tile_index=[0, 1] |
| `supplements/41598_2024_80971_MOESM1_ESM__refine/page-0002-region-01-tile-2-2.png` | PNG | Convert 41598_2024_80971_MOESM1_ESM.pdf · page=2, tile_index=[1, 1] |
| `supplements/41598_2024_80971_MOESM1_ESM__refine/page-0003-region-01.png` | PNG | Convert 41598_2024_80971_MOESM1_ESM.pdf · page=3, tile_index=[0, 0] |
| `supplements/41598_2024_80971_MOESM1_ESM__refine/page-0004-region-01-tile-1-1.png` | PNG | Convert 41598_2024_80971_MOESM1_ESM.pdf · page=4, tile_index=[0, 0] |
| `supplements/41598_2024_80971_MOESM1_ESM__refine/page-0004-region-01-tile-1-2.png` | PNG | Convert 41598_2024_80971_MOESM1_ESM.pdf · page=4, tile_index=[1, 0] |
| `supplements/41598_2024_80971_MOESM1_ESM__refine/page-0004-region-01-tile-2-1.png` | PNG | Convert 41598_2024_80971_MOESM1_ESM.pdf · page=4, tile_index=[0, 1] |
| `supplements/41598_2024_80971_MOESM1_ESM__refine/page-0004-region-01-tile-2-2.png` | PNG | Convert 41598_2024_80971_MOESM1_ESM.pdf · page=4, tile_index=[1, 1] |
| `supplements/41598_2024_80971_MOESM1_ESM__refine/page-0005-region-01.png` | PNG | Convert 41598_2024_80971_MOESM1_ESM.pdf · page=5, tile_index=[0, 0] |
| `supplements/41598_2024_80971_MOESM1_ESM__refine/page-0006-region-01.png` | PNG | Convert 41598_2024_80971_MOESM1_ESM.pdf · page=6, tile_index=[0, 0] |
| `supplements/41598_2024_80971_MOESM1_ESM__refine/content.md` | MD | Convert 41598_2024_80971_MOESM1_ESM.pdf |
| `records/ENA-PRJNA1187529/SAMN44795456.xml` | XML | Direct export |
| `records/ENA-PRJNA1187529/SRX26753616.xml` | XML | Direct export |
| `records/ENA-PRJNA1187529/ENA_source_annotations.csv` | CSV | Direct export |
| `records/ENA-PRJNA1187529/ena-run-annotations.json` | JSON | Direct export |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B045 --input downloads/B045 --out runs/B045
```

Expect `B045: 26/26 files ready`. Give your agent only `runs/B045/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
