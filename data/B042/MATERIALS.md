# B042 · Study materials

Extracellular vesicles derived from induced pluripotent stem cells mediate anti-inflammatory effects in primary human macrophages

[Article](https://doi.org/10.1038/s41598-026-49621-w) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**12 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B042/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13346880/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD067567) | `records/PRIDE-PXD067567.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD067612) | `records/PRIDE-PXD067612.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13346880.1/41598_2026_49621_Fig1_HTML.jpg) | `figures/41598_2026_49621_Fig1_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13346880.1/41598_2026_49621_Fig2_HTML.jpg) | `figures/41598_2026_49621_Fig2_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13346880.1/41598_2026_49621_Fig3_HTML.jpg) | `figures/41598_2026_49621_Fig3_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13346880.1/41598_2026_49621_Fig4_HTML.jpg) | `figures/41598_2026_49621_Fig4_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13346880.1/41598_2026_49621_Fig5_HTML.jpg) | `figures/41598_2026_49621_Fig5_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13346880.1/41598_2026_49621_Fig6_HTML.jpg) | `figures/41598_2026_49621_Fig6_HTML.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13346880.1/41598_2026_49621_MOESM1_ESM.docx) | `raw/supplements/41598_2026_49621_MOESM1_ESM.docx` | Save the named file. | source listed, live access untested | 2 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/PRIDE-PXD067567.json` | JSON | Direct export |
| `records/PRIDE-PXD067612.json` | JSON | Direct export |
| `figures/41598_2026_49621_Fig1_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2026_49621_Fig2_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2026_49621_Fig3_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2026_49621_Fig4_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2026_49621_Fig5_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/41598_2026_49621_Fig6_HTML.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/captions.txt` | TXT | Extract from XML |
| `supplements/41598_2026_49621_MOESM1_ESM__refine/asset-image5.png` | PNG | Convert 41598_2026_49621_MOESM1_ESM.docx · office_member=word/media/image5.png, frame=0, tile_index=[0, 0] |
| `supplements/41598_2026_49621_MOESM1_ESM__refine/content.md` | MD | Convert 41598_2026_49621_MOESM1_ESM.docx |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B042 --input downloads/B042 --out runs/B042
```

Expect `B042: 12/12 files ready`. Give your agent only `runs/B042/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
