# C043 · Study materials

Cognition and obstructive sleep apnea in Parkinson’s disease: randomized controlled trial of positive airway pressure

[Article](https://doi.org/10.1093/sleep/zsaf038) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**14 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C043/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12246369/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 1 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT02209363) | `records/NCT02209363.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12246369.1/zsaf038_fig1.jpg) | `figures/zsaf038_fig1.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12246369.1/zsaf038_fig2.jpg) | `figures/zsaf038_fig2.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12246369.1/zsaf038_fig3.jpg) | `figures/zsaf038_fig3.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12246369.1/zsaf038_suppl_supplementary_materials.pdf) | `raw/supplements/zsaf038_suppl_supplementary_materials.pdf` | Save the named file. | source listed, live access untested | 9 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/NCT02209363.json` | JSON | Direct export |
| `figures/zsaf038_fig1.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/zsaf038_fig2.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/zsaf038_fig3.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `supplements/zsaf038_suppl_supplementary_materials__refine/page-0003-region-01.png` | PNG | Convert zsaf038_suppl_supplementary_materials.pdf · page=3, tile_index=[0, 0] |
| `supplements/zsaf038_suppl_supplementary_materials__refine/page-0004-region-01.png` | PNG | Convert zsaf038_suppl_supplementary_materials.pdf · page=4, tile_index=[0, 0] |
| `supplements/zsaf038_suppl_supplementary_materials__refine/page-0005-region-01.png` | PNG | Convert zsaf038_suppl_supplementary_materials.pdf · page=5, tile_index=[0, 0] |
| `supplements/zsaf038_suppl_supplementary_materials__refine/page-0006-region-01.png` | PNG | Convert zsaf038_suppl_supplementary_materials.pdf · page=6, tile_index=[0, 0] |
| `supplements/zsaf038_suppl_supplementary_materials__refine/page-0007-region-01.png` | PNG | Convert zsaf038_suppl_supplementary_materials.pdf · page=7, tile_index=[0, 0] |
| `supplements/zsaf038_suppl_supplementary_materials__refine/page-0008-region-01.png` | PNG | Convert zsaf038_suppl_supplementary_materials.pdf · page=8, tile_index=[0, 0] |
| `supplements/zsaf038_suppl_supplementary_materials__refine/page-0009-region-01.png` | PNG | Convert zsaf038_suppl_supplementary_materials.pdf · page=9, tile_index=[0, 0] |
| `supplements/zsaf038_suppl_supplementary_materials__refine/page-0010-region-01.png` | PNG | Convert zsaf038_suppl_supplementary_materials.pdf · page=10, tile_index=[0, 0] |
| `supplements/zsaf038_suppl_supplementary_materials__refine/content.md` | MD | Convert zsaf038_suppl_supplementary_materials.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C043 --input downloads/C043 --out runs/C043
```

Expect `C043: 14/14 files ready`. Give your agent only `runs/C043/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
