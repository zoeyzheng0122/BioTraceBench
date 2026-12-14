# B033 · Study materials

Human meibomian gland organoids to study epithelial homeostasis and dysfunction

[Article](https://doi.org/10.1093/procel/pwaf095) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**21 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B033/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/ena/portal/api/filereport?accession=SRP497138&result=read_run&fields=study_accession,secondary_study_accession,sample_accession,secondary_sample_accession,experiment_accession,run_accession,scientific_name,sample_title,library_name,library_strategy,library_source,library_selection,instrument_platform,instrument_model&format=json) | `records/ENA-SRP497138-runs.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13429463/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | manual access | 1 |
| [Open source](https://www.ebi.ac.uk/ena/portal/api/filereport?accession=SRP497138&result=read_run&fields=study_accession,secondary_study_accession,sample_accession,secondary_sample_accession,experiment_accession,run_accession,scientific_name,sample_title,library_name,library_strategy,library_source,library_selection,instrument_platform,instrument_model&format=json) | `records/ENA-SRP497138-runs.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13429463.1/pwaf095f1.jpg) | `figures/pwaf095f1.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13429463.1/pwaf095f2.jpg) | `figures/pwaf095f2.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13429463.1/pwaf095f3.jpg) | `figures/pwaf095f3.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13429463.1/pwaf095f4.jpg) | `figures/pwaf095f4.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13429463.1/pwaf095f5.jpg) | `figures/pwaf095f5.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13429463.1/pwaf095f6.jpg) | `figures/pwaf095f6.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://doi.org/10.1093/procel/pwaf095) | `raw/supplements/Supplementary figures-Yu-June 3 2025-220 ppi.docx` | Select the named attachment on the article page. | manual access | 10 |
| [Open source](https://www.ncbi.nlm.nih.gov/sra/?term=SRP497138) | `records/SRA-SRP497138-human-scRNA-sample-attributes.txt` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |
| [Open source](https://www.ncbi.nlm.nih.gov/sra/?term=SRP497138) | `records/SRA-SRP497138-human-scRNA-sample-attributes.xml` | Manual export. Use the source metadata and the format notes below. | manual access | 1 |

### Export notes

- In SRA, export the human sample attributes for SRP497138 as XML and readable text. For the Word supplement follow the article link and select the attachment named in the table.

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/ENA-SRP497138-runs.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `records/ENA-SRP497138-runs.json` | JSON | Direct export |
| `figures/pwaf095f1.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/pwaf095f2.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/pwaf095f3.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/pwaf095f4.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/pwaf095f5.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/pwaf095f6.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `supplements/Supplementary_figures-Yu-June_3_2025-220_ppi__refine/asset-image1.png` | PNG | Convert Supplementary figures-Yu-June 3 2025-220 ppi.docx · office_member=word/media/image1.tiff, frame=0, tile_index=[0, 0] |
| `supplements/Supplementary_figures-Yu-June_3_2025-220_ppi__refine/asset-image2.png` | PNG | Convert Supplementary figures-Yu-June 3 2025-220 ppi.docx · office_member=word/media/image2.tiff, frame=0, tile_index=[0, 0] |
| `supplements/Supplementary_figures-Yu-June_3_2025-220_ppi__refine/asset-image3.png` | PNG | Convert Supplementary figures-Yu-June 3 2025-220 ppi.docx · office_member=word/media/image3.tiff, frame=0, tile_index=[0, 0] |
| `supplements/Supplementary_figures-Yu-June_3_2025-220_ppi__refine/asset-image4.png` | PNG | Convert Supplementary figures-Yu-June 3 2025-220 ppi.docx · office_member=word/media/image4.tiff, frame=0, tile_index=[0, 0] |
| `supplements/Supplementary_figures-Yu-June_3_2025-220_ppi__refine/asset-image5.png` | PNG | Convert Supplementary figures-Yu-June 3 2025-220 ppi.docx · office_member=word/media/image5.tiff, frame=0, tile_index=[0, 0] |
| `supplements/Supplementary_figures-Yu-June_3_2025-220_ppi__refine/asset-image6.png` | PNG | Convert Supplementary figures-Yu-June 3 2025-220 ppi.docx · office_member=word/media/image6.tiff, frame=0, tile_index=[0, 0] |
| `supplements/Supplementary_figures-Yu-June_3_2025-220_ppi__refine/asset-image7.png` | PNG | Convert Supplementary figures-Yu-June 3 2025-220 ppi.docx · office_member=word/media/image7.tiff, frame=0, tile_index=[0, 0] |
| `supplements/Supplementary_figures-Yu-June_3_2025-220_ppi__refine/asset-image8.png` | PNG | Convert Supplementary figures-Yu-June 3 2025-220 ppi.docx · office_member=word/media/image8.tiff, frame=0, tile_index=[0, 0] |
| `supplements/Supplementary_figures-Yu-June_3_2025-220_ppi__refine/asset-image9.png` | PNG | Convert Supplementary figures-Yu-June 3 2025-220 ppi.docx · office_member=word/media/image9.tiff, frame=0, tile_index=[0, 0] |
| `supplements/Supplementary_figures-Yu-June_3_2025-220_ppi__refine/content.md` | MD | Convert Supplementary figures-Yu-June 3 2025-220 ppi.docx |
| `records/SRA-SRP497138-human-scRNA-sample-attributes.txt` | TXT | Direct export |
| `records/SRA-SRP497138-human-scRNA-sample-attributes.xml` | XML | Direct export |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B033 --input downloads/B033 --out runs/B033
```

Expect `B033: 21/21 files ready`. Give your agent only `runs/B033/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
