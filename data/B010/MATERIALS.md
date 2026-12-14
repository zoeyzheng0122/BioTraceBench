# B010 · Study materials

ATR regulates OCT4 phosphorylation and safeguards human naïve pluripotency

[Article](https://doi.org/10.1038/s41598-025-97829-z) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**19 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B010/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12045964.1/PMC12045964.1.xml?md5=a00f82e2efbd5830acf9aad5f5c670a4) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD030230) | `records/PXD030230-record.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD033619) | `records/PXD033619-record.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12045964.1/41598_2025_97829_Fig1_HTML.jpg) | `figures/41598_2025_97829_Fig1_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12045964.1/41598_2025_97829_Fig2_HTML.jpg) | `figures/41598_2025_97829_Fig2_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12045964.1/41598_2025_97829_Fig3_HTML.jpg) | `figures/41598_2025_97829_Fig3_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12045964.1/41598_2025_97829_Fig4_HTML.jpg) | `figures/41598_2025_97829_Fig4_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12045964.1/41598_2025_97829_Fig5_HTML.jpg) | `figures/41598_2025_97829_Fig5_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12045964.1/41598_2025_97829_Fig6_HTML.jpg) | `figures/41598_2025_97829_Fig6_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12045964.1/41598_2025_97829_MOESM4_ESM.xlsx) | `raw/supplements/41598_2025_97829_MOESM4_ESM.xlsx` | Save the named file. | source listed, live access untested | 9 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/PXD030230-record.json` | JSON | Direct export |
| `records/PXD033619-record.json` | JSON | Direct export |
| `figures/41598_2025_97829_Fig1_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_97829_Fig2_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_97829_Fig3_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_97829_Fig4_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_97829_Fig5_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2025_97829_Fig6_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/captions.txt` | TXT | Extract from XML |
| `supplements/41598_2025_97829_MOESM4_ESM__refine/Table_S2.tsv` | TSV | Convert 41598_2025_97829_MOESM4_ESM.xlsx · worksheet=Table S2 |
| `supplements/41598_2025_97829_MOESM4_ESM__refine/Table_S3.tsv` | TSV | Convert 41598_2025_97829_MOESM4_ESM.xlsx · worksheet=Table S3 |
| `supplements/41598_2025_97829_MOESM4_ESM__refine/Table_S4.tsv` | TSV | Convert 41598_2025_97829_MOESM4_ESM.xlsx · worksheet=Table S4 |
| `supplements/41598_2025_97829_MOESM4_ESM__refine/Table_S5.tsv` | TSV | Convert 41598_2025_97829_MOESM4_ESM.xlsx · worksheet=Table S5 |
| `supplements/41598_2025_97829_MOESM4_ESM__refine/Table_S6.tsv` | TSV | Convert 41598_2025_97829_MOESM4_ESM.xlsx · worksheet=Table S6 |
| `supplements/41598_2025_97829_MOESM4_ESM__refine/Table_S7.tsv` | TSV | Convert 41598_2025_97829_MOESM4_ESM.xlsx · worksheet=Table S7 |
| `supplements/41598_2025_97829_MOESM4_ESM__refine/Table_S8.tsv` | TSV | Convert 41598_2025_97829_MOESM4_ESM.xlsx · worksheet=Table S8 |
| `supplements/41598_2025_97829_MOESM4_ESM__refine/Table_S9.tsv` | TSV | Convert 41598_2025_97829_MOESM4_ESM.xlsx · worksheet=Table S9 |
| `supplements/41598_2025_97829_MOESM4_ESM__refine/source-notes.md` | MD | Convert 41598_2025_97829_MOESM4_ESM.xlsx |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B010 --input downloads/B010 --out runs/B010
```

Expect `B010: 19/19 files ready`. Give your agent only `runs/B010/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
