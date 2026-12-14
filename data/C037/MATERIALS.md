# C037 · Study materials

Subcutaneous versus intravenous ultra-low-dose rituximab in rheumatoid arthritis: a randomized controlled PK-PD non-inferiority trial

[Article](https://doi.org/10.1093/rheumatology/keag420) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**10 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C037/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13599780/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | manual access | 2 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13599780.1/keag420f1.webp) | `raw/figures/keag420f1.webp` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13599780.1/keag420f2.webp) | `raw/figures/keag420f2.webp` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13599780.1/keag420f3.webp) | `raw/figures/keag420f3.webp` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13599780.1/keag420f4.webp) | `raw/figures/keag420f4.webp` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://onderzoekmetmensen.nl/en/trial/52719) | `records/Registry-NL-OMON52719.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13599780.1/keag420_supplementary_data.docx) | `raw/supplements/keag420_supplementary_data.docx` | Save the named file. | source listed, live access untested | 3 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `figures/captions.txt` | TXT | Extract from XML |
| `figures/keag420f1.png` | PNG | Convert keag420f1.webp · frame=0, tile_index=[0, 0] |
| `figures/keag420f2.png` | PNG | Convert keag420f2.webp · frame=0, tile_index=[0, 0] |
| `figures/keag420f3.png` | PNG | Convert keag420f3.webp · frame=0, tile_index=[0, 0] |
| `figures/keag420f4.png` | PNG | Convert keag420f4.webp · frame=0, tile_index=[0, 0] |
| `records/Registry-NL-OMON52719.txt` | TXT | Direct export |
| `supplements/keag420_supplementary_data__refine/asset-image1.png` | PNG | Convert keag420_supplementary_data.docx · office_member=word/media/image1.png, frame=0, tile_index=[0, 0] |
| `supplements/keag420_supplementary_data__refine/asset-image2.png` | PNG | Convert keag420_supplementary_data.docx · office_member=word/media/image2.png, frame=0, tile_index=[0, 0] |
| `supplements/keag420_supplementary_data__refine/content.md` | MD | Convert keag420_supplementary_data.docx |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C037 --input downloads/C037 --out runs/C037
```

Expect `C037: 10/10 files ready`. Give your agent only `runs/C037/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
