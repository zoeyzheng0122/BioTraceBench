# B038 · Study materials

Long-term daily light exposure boosts human retinal organoid differentiation

[Article](https://doi.org/10.1038/s42003-026-10216-w) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**66 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B038/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13470357/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD065849) | `records/PRIDE-PXD065849.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13470357.1/42003_2026_10216_Fig1_HTML.jpg) | `figures/42003_2026_10216_Fig1_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13470357.1/42003_2026_10216_Fig2_HTML.jpg) | `figures/42003_2026_10216_Fig2_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13470357.1/42003_2026_10216_Fig3_HTML.jpg) | `figures/42003_2026_10216_Fig3_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13470357.1/42003_2026_10216_Fig4_HTML.jpg) | `figures/42003_2026_10216_Fig4_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13470357.1/42003_2026_10216_Fig5_HTML.jpg) | `figures/42003_2026_10216_Fig5_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13470357.1/42003_2026_10216_MOESM1_ESM.pdf) | `raw/supplements/42003_2026_10216_MOESM1_ESM.pdf` | Save the named file. | source listed, live access untested | 20 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13470357.1/42003_2026_10216_MOESM3_ESM.xlsx) | `raw/supplements/42003_2026_10216_MOESM3_ESM.xlsx` | Save the named file. | source listed, live access untested | 25 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13470357.1/42003_2026_10216_MOESM4_ESM.pdf) | `raw/supplements/42003_2026_10216_MOESM4_ESM.pdf` | Save the named file. | source listed, live access untested | 4 |
| [Open source](https://www.ebi.ac.uk/pride/archive/projects/PXD065849) | `records/PRIDE-PXD065849-native-acquisition-labels.csv` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |
| [Open source](https://www.ebi.ac.uk/pride/archive/projects/PXD065849) | `records/PRIDE-PXD065849-files.csv` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |
| [Open source](https://www.ebi.ac.uk/pride/archive/projects/PXD065849) | `records/PRIDE-PXD065849-zip-contents.csv` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |
| [Open source](https://www.ebi.ac.uk/pride/archive/projects/PXD065849) | `records/PRIDE-PXD065849-zip-contents.json` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |
| [Open source](https://www.ebi.ac.uk/pride/archive/projects/PXD065849) | `records/PRIDE-PXD065849-sample-labels.txt` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |
| [Open source](https://www.ebi.ac.uk/pride/archive/projects/PXD065849) | `records/PRIDE-PXD065849-files.json` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |
| [Open source](https://www.ebi.ac.uk/pride/archive/projects/PXD065849) | `records/PRIDE-PXD065849-processing-metadata/metadata.csv` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |
| [Open source](https://www.ebi.ac.uk/pride/archive/projects/PXD065849) | `records/PRIDE-PXD065849-processing-metadata/spectronaut-reprocessing-launcher.referencediaprocessing.csv` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |
| [Open source](https://www.ebi.ac.uk/pride/archive/projects/PXD065849) | `records/PRIDE-PXD065849-processing-metadata/summary-results.mbrgroupmapping.csv` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |
| [Open source](https://www.ebi.ac.uk/pride/archive/projects/PXD065849) | `records/PRIDE-PXD065849-processing-metadata/summary-results.results.csv` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |

### Export notes

- Export the PRIDE file inventory and the member list of the processing archive in JSON and CSV. Use the native directory labels and the processing metadata in that archive. For the two summary tables select the indicated columns from the corresponding Parquet files and export as CSV.
- **PRIDE-PXD065849-native-acquisition-labels.csv** · Export the columns in this order: `Native Acquisition Directory,Native Processed Sample Name`.
- **PRIDE-PXD065849-files.csv** · Export the columns in this order: `File Name,File Category,File Size (bytes),PRIDE File Accession,FTP Location`.
- **PRIDE-PXD065849-zip-contents.csv** · Export the columns in this order: `Archive,Member Name,Uncompressed Size (bytes)`.
- **metadata.csv** · Export the columns in this order: `name,caller_system_operation,processing_run_uuid`.
- **spectronaut-reprocessing-launcher.referencediaprocessing.csv** · Export the columns in this order: `sample_name,s3_bucket,processing_run_uuid,task_name,task_domain,task_data_domain,task_data_extension,s3_key,s3_reference`.
- **summary-results.mbrgroupmapping.csv** · Export the columns in this order: `sample_name,group_uuid`.
- **summary-results.results.csv** · Export the columns in this order: `processing_run_uuid,sample_name,protein_groups,protein_fdr,peptides,peptide_fdr,precursors,precursor_fdr,sequences,psm,psm_fdr`.

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/PRIDE-PXD065849.json` | JSON | Direct export |
| `figures/42003_2026_10216_Fig1_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/42003_2026_10216_Fig2_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/42003_2026_10216_Fig3_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/42003_2026_10216_Fig4_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/42003_2026_10216_Fig5_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `supplements/42003_2026_10216_MOESM1_ESM__refine/page-0001-region-01.png` | PNG | Convert 42003_2026_10216_MOESM1_ESM.pdf · page=1, tile_index=[0, 0] |
| `supplements/42003_2026_10216_MOESM1_ESM__refine/page-0002-region-01.png` | PNG | Convert 42003_2026_10216_MOESM1_ESM.pdf · page=2, tile_index=[0, 0] |
| `supplements/42003_2026_10216_MOESM1_ESM__refine/page-0004-region-01.png` | PNG | Convert 42003_2026_10216_MOESM1_ESM.pdf · page=4, tile_index=[0, 0] |
| `supplements/42003_2026_10216_MOESM1_ESM__refine/page-0005-region-01.png` | PNG | Convert 42003_2026_10216_MOESM1_ESM.pdf · page=5, tile_index=[0, 0] |
| `supplements/42003_2026_10216_MOESM1_ESM__refine/page-0006-region-01.png` | PNG | Convert 42003_2026_10216_MOESM1_ESM.pdf · page=6, tile_index=[0, 0] |
| `supplements/42003_2026_10216_MOESM1_ESM__refine/page-0007-region-01.png` | PNG | Convert 42003_2026_10216_MOESM1_ESM.pdf · page=7, tile_index=[0, 0] |
| `supplements/42003_2026_10216_MOESM1_ESM__refine/page-0009-region-01.png` | PNG | Convert 42003_2026_10216_MOESM1_ESM.pdf · page=9, tile_index=[0, 0] |
| `supplements/42003_2026_10216_MOESM1_ESM__refine/page-0010-region-01.png` | PNG | Convert 42003_2026_10216_MOESM1_ESM.pdf · page=10, tile_index=[0, 0] |
| `supplements/42003_2026_10216_MOESM1_ESM__refine/page-0012-region-01.png` | PNG | Convert 42003_2026_10216_MOESM1_ESM.pdf · page=12, tile_index=[0, 0] |
| `supplements/42003_2026_10216_MOESM1_ESM__refine/page-0013-region-01.png` | PNG | Convert 42003_2026_10216_MOESM1_ESM.pdf · page=13, tile_index=[0, 0] |
| `supplements/42003_2026_10216_MOESM1_ESM__refine/page-0014-region-01.png` | PNG | Convert 42003_2026_10216_MOESM1_ESM.pdf · page=14, tile_index=[0, 0] |
| `supplements/42003_2026_10216_MOESM1_ESM__refine/page-0015-region-01.png` | PNG | Convert 42003_2026_10216_MOESM1_ESM.pdf · page=15, tile_index=[0, 0] |
| `supplements/42003_2026_10216_MOESM1_ESM__refine/page-0016-region-01.png` | PNG | Convert 42003_2026_10216_MOESM1_ESM.pdf · page=16, tile_index=[0, 0] |
| `supplements/42003_2026_10216_MOESM1_ESM__refine/page-0017-region-01.png` | PNG | Convert 42003_2026_10216_MOESM1_ESM.pdf · page=17, tile_index=[0, 0] |
| `supplements/42003_2026_10216_MOESM1_ESM__refine/page-0018-region-01.png` | PNG | Convert 42003_2026_10216_MOESM1_ESM.pdf · page=18, tile_index=[0, 0] |
| `supplements/42003_2026_10216_MOESM1_ESM__refine/page-0019-region-01.png` | PNG | Convert 42003_2026_10216_MOESM1_ESM.pdf · page=19, tile_index=[0, 0] |
| `supplements/42003_2026_10216_MOESM1_ESM__refine/page-0020-region-01.png` | PNG | Convert 42003_2026_10216_MOESM1_ESM.pdf · page=20, tile_index=[0, 0] |
| `supplements/42003_2026_10216_MOESM1_ESM__refine/page-0021-region-01-tile-1-1.png` | PNG | Convert 42003_2026_10216_MOESM1_ESM.pdf · page=21, tile_index=[0, 0] |
| `supplements/42003_2026_10216_MOESM1_ESM__refine/page-0021-region-01-tile-2-1.png` | PNG | Convert 42003_2026_10216_MOESM1_ESM.pdf · page=21, tile_index=[0, 1] |
| `supplements/42003_2026_10216_MOESM1_ESM__refine/content.md` | MD | Convert 42003_2026_10216_MOESM1_ESM.pdf |
| `supplements/42003_2026_10216_MOESM3_ESM__refine/Fig_1e.tsv` | TSV | Convert 42003_2026_10216_MOESM3_ESM.xlsx · worksheet=Fig 1e |
| `supplements/42003_2026_10216_MOESM3_ESM__refine/Fig_2b.tsv` | TSV | Convert 42003_2026_10216_MOESM3_ESM.xlsx · worksheet=Fig 2b |
| `supplements/42003_2026_10216_MOESM3_ESM__refine/Fig_2d.tsv` | TSV | Convert 42003_2026_10216_MOESM3_ESM.xlsx · worksheet=Fig 2d |
| `supplements/42003_2026_10216_MOESM3_ESM__refine/Fig_2e.tsv` | TSV | Convert 42003_2026_10216_MOESM3_ESM.xlsx · worksheet=Fig 2e |
| `supplements/42003_2026_10216_MOESM3_ESM__refine/Fig_3a.tsv` | TSV | Convert 42003_2026_10216_MOESM3_ESM.xlsx · worksheet=Fig 3a |
| `supplements/42003_2026_10216_MOESM3_ESM__refine/Fig_3b.tsv` | TSV | Convert 42003_2026_10216_MOESM3_ESM.xlsx · worksheet=Fig 3b |
| `supplements/42003_2026_10216_MOESM3_ESM__refine/Fig_3c.tsv` | TSV | Convert 42003_2026_10216_MOESM3_ESM.xlsx · worksheet=Fig 3c |
| `supplements/42003_2026_10216_MOESM3_ESM__refine/Fig_4a.tsv` | TSV | Convert 42003_2026_10216_MOESM3_ESM.xlsx · worksheet=Fig 4a |
| `supplements/42003_2026_10216_MOESM3_ESM__refine/Fig_4b.tsv` | TSV | Convert 42003_2026_10216_MOESM3_ESM.xlsx · worksheet=Fig 4b |
| `supplements/42003_2026_10216_MOESM3_ESM__refine/Fig_5a-c.tsv` | TSV | Convert 42003_2026_10216_MOESM3_ESM.xlsx · worksheet=Fig 5a-c |
| `supplements/42003_2026_10216_MOESM3_ESM__refine/Fig_5d.tsv` | TSV | Convert 42003_2026_10216_MOESM3_ESM.xlsx · worksheet=Fig 5d |
| `supplements/42003_2026_10216_MOESM3_ESM__refine/Sup._Fig_1.tsv` | TSV | Convert 42003_2026_10216_MOESM3_ESM.xlsx · worksheet=Sup. Fig 1 |
| `supplements/42003_2026_10216_MOESM3_ESM__refine/Sup._Figure_3a.tsv` | TSV | Convert 42003_2026_10216_MOESM3_ESM.xlsx · worksheet=Sup. Figure 3a |
| `supplements/42003_2026_10216_MOESM3_ESM__refine/Sup._Fig_3b.tsv` | TSV | Convert 42003_2026_10216_MOESM3_ESM.xlsx · worksheet=Sup. Fig 3b |
| `supplements/42003_2026_10216_MOESM3_ESM__refine/Sup._Fig_4.tsv` | TSV | Convert 42003_2026_10216_MOESM3_ESM.xlsx · worksheet=Sup. Fig 4 |
| `supplements/42003_2026_10216_MOESM3_ESM__refine/Sup._Fig_5b.tsv` | TSV | Convert 42003_2026_10216_MOESM3_ESM.xlsx · worksheet=Sup. Fig 5b |
| `supplements/42003_2026_10216_MOESM3_ESM__refine/Sup._Fig_5c.tsv` | TSV | Convert 42003_2026_10216_MOESM3_ESM.xlsx · worksheet=Sup. Fig 5c |
| `supplements/42003_2026_10216_MOESM3_ESM__refine/Sup._Fig_6.tsv` | TSV | Convert 42003_2026_10216_MOESM3_ESM.xlsx · worksheet=Sup. Fig 6 |
| `supplements/42003_2026_10216_MOESM3_ESM__refine/Sup._Fig_9.tsv` | TSV | Convert 42003_2026_10216_MOESM3_ESM.xlsx · worksheet=Sup. Fig 9 |
| `supplements/42003_2026_10216_MOESM3_ESM__refine/Sup._Fig_10.tsv` | TSV | Convert 42003_2026_10216_MOESM3_ESM.xlsx · worksheet=Sup. Fig 10 |
| `supplements/42003_2026_10216_MOESM3_ESM__refine/Sup._Fig_11.tsv` | TSV | Convert 42003_2026_10216_MOESM3_ESM.xlsx · worksheet=Sup. Fig 11 |
| `supplements/42003_2026_10216_MOESM3_ESM__refine/Sup._Fig_12.tsv` | TSV | Convert 42003_2026_10216_MOESM3_ESM.xlsx · worksheet=Sup. Fig 12 |
| `supplements/42003_2026_10216_MOESM3_ESM__refine/Sup._Fig_13.tsv` | TSV | Convert 42003_2026_10216_MOESM3_ESM.xlsx · worksheet=Sup. Fig 13 |
| `supplements/42003_2026_10216_MOESM3_ESM__refine/Sup._Fig_14.tsv` | TSV | Convert 42003_2026_10216_MOESM3_ESM.xlsx · worksheet=Sup. Fig 14 |
| `supplements/42003_2026_10216_MOESM3_ESM__refine/source-notes.md` | MD | Convert 42003_2026_10216_MOESM3_ESM.xlsx |
| `supplements/42003_2026_10216_MOESM4_ESM__refine/page-0001-region-01.png` | PNG | Convert 42003_2026_10216_MOESM4_ESM.pdf · page=1, tile_index=[0, 0] |
| `supplements/42003_2026_10216_MOESM4_ESM__refine/page-0002-region-01.png` | PNG | Convert 42003_2026_10216_MOESM4_ESM.pdf · page=2, tile_index=[0, 0] |
| `supplements/42003_2026_10216_MOESM4_ESM__refine/page-0003-region-01.png` | PNG | Convert 42003_2026_10216_MOESM4_ESM.pdf · page=3, tile_index=[0, 0] |
| `supplements/42003_2026_10216_MOESM4_ESM__refine/content.md` | MD | Convert 42003_2026_10216_MOESM4_ESM.pdf |
| `records/PRIDE-PXD065849-native-acquisition-labels.csv` | CSV | Direct export |
| `records/PRIDE-PXD065849-files.csv` | CSV | Direct export |
| `records/PRIDE-PXD065849-zip-contents.csv` | CSV | Direct export |
| `records/PRIDE-PXD065849-zip-contents.json` | JSON | Direct export |
| `records/PRIDE-PXD065849-sample-labels.txt` | TXT | Direct export |
| `records/PRIDE-PXD065849-files.json` | JSON | Direct export |
| `records/PRIDE-PXD065849-processing-metadata/metadata.csv` | CSV | Direct export |
| `records/PRIDE-PXD065849-processing-metadata/spectronaut-reprocessing-launcher.referencediaprocessing.csv` | CSV | Direct export |
| `records/PRIDE-PXD065849-processing-metadata/summary-results.mbrgroupmapping.csv` | CSV | Direct export |
| `records/PRIDE-PXD065849-processing-metadata/summary-results.results.csv` | CSV | Direct export |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B038 --input downloads/B038 --out runs/B038
```

Expect `B038: 66/66 files ready`. Give your agent only `runs/B038/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
