# C048 · Study materials

Aroxybutynin and atomoxetine (AD109) for obstructive sleep apnea: a randomized phase 3 trial (SynAIRgy)

[Article](https://doi.org/10.1093/ajrccm/aamag215) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**58 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C048/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13318230/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | manual access | 1 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT05813275) | `records/NCT05813275.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT04631107) | `records/registry-NCT04631107.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT05071612) | `records/registry-NCT05071612.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13318230/supplementaryFiles) | `raw/figures/Figure E1.png` | Extract the named file from the archive. | source listed, live access untested | 2 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13318230/supplementaryFiles) | `figures/Figure E10.png` | Extract the named file from the archive. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13318230/supplementaryFiles) | `figures/Figure E2.png` | Extract the named file from the archive. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13318230/supplementaryFiles) | `raw/figures/Figure E3.png` | Extract the named file from the archive. | source listed, live access untested | 8 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13318230/supplementaryFiles) | `raw/figures/Figure E4.png` | Extract the named file from the archive. | source listed, live access untested | 2 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13318230/supplementaryFiles) | `raw/figures/Figure E5.png` | Extract the named file from the archive. | source listed, live access untested | 7 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13318230/supplementaryFiles) | `raw/figures/Figure E6.png` | Extract the named file from the archive. | source listed, live access untested | 2 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13318230/supplementaryFiles) | `figures/Figure E7.png` | Extract the named file from the archive. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13318230/supplementaryFiles) | `figures/Figure E8.png` | Extract the named file from the archive. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13318230/supplementaryFiles) | `raw/figures/Figure E9.png` | Extract the named file from the archive. | source listed, live access untested | 2 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13318230.1/aamag215f1.jpg) | `figures/aamag215f1.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13318230.1/aamag215f2.jpg) | `figures/aamag215f2.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13318230.1/aamag215f3.jpg) | `figures/aamag215f3.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13318230/supplementaryFiles) | `raw/supplements/Author COI.pdf` | Extract the named file from the archive. | source listed, live access untested | 16 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13318230/supplementaryFiles) | `raw/supplements/Strollo_SynAIRgy_supplement_clean.docx` | Extract the named file from the archive. | source listed, live access untested | 8 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/NCT05813275.json` | JSON | Direct export |
| `records/registry-NCT04631107.json` | JSON | Direct export |
| `records/registry-NCT05071612.json` | JSON | Direct export |
| `figures/Figure E1-tile-1-1.png` | PNG | Convert Figure E1.png · frame=0, tile_index=[0, 0] |
| `figures/Figure E1-tile-1-2.png` | PNG | Convert Figure E1.png · frame=0, tile_index=[1, 0] |
| `figures/Figure E10.png` | PNG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/Figure E2.png` | PNG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/Figure E3-tile-1-1.png` | PNG | Convert Figure E3.png · frame=0, tile_index=[0, 0] |
| `figures/Figure E3-tile-1-2.png` | PNG | Convert Figure E3.png · frame=0, tile_index=[1, 0] |
| `figures/Figure E3-tile-1-3.png` | PNG | Convert Figure E3.png · frame=0, tile_index=[2, 0] |
| `figures/Figure E3-tile-2-1.png` | PNG | Convert Figure E3.png · frame=0, tile_index=[0, 1] |
| `figures/Figure E3-tile-2-2.png` | PNG | Convert Figure E3.png · frame=0, tile_index=[1, 1] |
| `figures/Figure E3-tile-3-1.png` | PNG | Convert Figure E3.png · frame=0, tile_index=[0, 2] |
| `figures/Figure E3-tile-3-2.png` | PNG | Convert Figure E3.png · frame=0, tile_index=[1, 2] |
| `figures/Figure E3-tile-3-3.png` | PNG | Convert Figure E3.png · frame=0, tile_index=[2, 2] |
| `figures/Figure E4-tile-1-1.png` | PNG | Convert Figure E4.png · frame=0, tile_index=[0, 0] |
| `figures/Figure E4-tile-1-2.png` | PNG | Convert Figure E4.png · frame=0, tile_index=[1, 0] |
| `figures/Figure E5-tile-1-1.png` | PNG | Convert Figure E5.png · frame=0, tile_index=[0, 0] |
| `figures/Figure E5-tile-1-2.png` | PNG | Convert Figure E5.png · frame=0, tile_index=[1, 0] |
| `figures/Figure E5-tile-2-1.png` | PNG | Convert Figure E5.png · frame=0, tile_index=[0, 1] |
| `figures/Figure E5-tile-2-2.png` | PNG | Convert Figure E5.png · frame=0, tile_index=[1, 1] |
| `figures/Figure E5-tile-3-1.png` | PNG | Convert Figure E5.png · frame=0, tile_index=[0, 2] |
| `figures/Figure E5-tile-3-2.png` | PNG | Convert Figure E5.png · frame=0, tile_index=[1, 2] |
| `figures/Figure E5-tile-3-3.png` | PNG | Convert Figure E5.png · frame=0, tile_index=[2, 2] |
| `figures/Figure E6-tile-1-1.png` | PNG | Convert Figure E6.png · frame=0, tile_index=[0, 0] |
| `figures/Figure E6-tile-1-2.png` | PNG | Convert Figure E6.png · frame=0, tile_index=[1, 0] |
| `figures/Figure E7.png` | PNG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/Figure E8.png` | PNG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/Figure E9-tile-1-1.png` | PNG | Convert Figure E9.png · frame=0, tile_index=[0, 0] |
| `figures/Figure E9-tile-2-1.png` | PNG | Convert Figure E9.png · frame=0, tile_index=[0, 1] |
| `figures/aamag215f1.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/aamag215f2.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/aamag215f3.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `supplements/Author_COI__refine/page-0001-region-01.png` | PNG | Convert Author COI.pdf · page=1, tile_index=[0, 0] |
| `supplements/Author_COI__refine/page-0001-region-02.png` | PNG | Convert Author COI.pdf · page=1, tile_index=[0, 0] |
| `supplements/Author_COI__refine/page-0002-region-01.png` | PNG | Convert Author COI.pdf · page=2, tile_index=[0, 0] |
| `supplements/Author_COI__refine/page-0003-region-01.png` | PNG | Convert Author COI.pdf · page=3, tile_index=[0, 0] |
| `supplements/Author_COI__refine/page-0003-region-02.png` | PNG | Convert Author COI.pdf · page=3, tile_index=[0, 0] |
| `supplements/Author_COI__refine/page-0004-region-01.png` | PNG | Convert Author COI.pdf · page=4, tile_index=[0, 0] |
| `supplements/Author_COI__refine/page-0004-region-02.png` | PNG | Convert Author COI.pdf · page=4, tile_index=[0, 0] |
| `supplements/Author_COI__refine/page-0007-region-01.png` | PNG | Convert Author COI.pdf · page=7, tile_index=[0, 0] |
| `supplements/Author_COI__refine/page-0008-region-01.png` | PNG | Convert Author COI.pdf · page=8, tile_index=[0, 0] |
| `supplements/Author_COI__refine/page-0009-region-01.png` | PNG | Convert Author COI.pdf · page=9, tile_index=[0, 0] |
| `supplements/Author_COI__refine/page-0010-region-01.png` | PNG | Convert Author COI.pdf · page=10, tile_index=[0, 0] |
| `supplements/Author_COI__refine/page-0011-region-01.png` | PNG | Convert Author COI.pdf · page=11, tile_index=[0, 0] |
| `supplements/Author_COI__refine/page-0013-region-01.png` | PNG | Convert Author COI.pdf · page=13, tile_index=[0, 0] |
| `supplements/Author_COI__refine/page-0014-region-01.png` | PNG | Convert Author COI.pdf · page=14, tile_index=[0, 0] |
| `supplements/Author_COI__refine/page-0015-region-02.png` | PNG | Convert Author COI.pdf · page=15, tile_index=[0, 0] |
| `supplements/Author_COI__refine/content.md` | MD | Convert Author COI.pdf |
| `supplements/Strollo_SynAIRgy_supplement_clean__refine/asset-image3.png` | PNG | Convert Strollo_SynAIRgy_supplement_clean.docx · office_member=word/media/image3.png, frame=0, tile_index=[0, 0] |
| `supplements/Strollo_SynAIRgy_supplement_clean__refine/asset-image4.png` | PNG | Convert Strollo_SynAIRgy_supplement_clean.docx · office_member=word/media/image4.png, frame=0, tile_index=[0, 0] |
| `supplements/Strollo_SynAIRgy_supplement_clean__refine/asset-image5.png` | PNG | Convert Strollo_SynAIRgy_supplement_clean.docx · office_member=word/media/image5.png, frame=0, tile_index=[0, 0] |
| `supplements/Strollo_SynAIRgy_supplement_clean__refine/asset-image6.png` | PNG | Convert Strollo_SynAIRgy_supplement_clean.docx · office_member=word/media/image6.png, frame=0, tile_index=[0, 0] |
| `supplements/Strollo_SynAIRgy_supplement_clean__refine/asset-image7.png` | PNG | Convert Strollo_SynAIRgy_supplement_clean.docx · office_member=word/media/image7.png, frame=0, tile_index=[0, 0] |
| `supplements/Strollo_SynAIRgy_supplement_clean__refine/asset-image9.png` | PNG | Convert Strollo_SynAIRgy_supplement_clean.docx · office_member=word/media/image9.png, frame=0, tile_index=[0, 0] |
| `supplements/Strollo_SynAIRgy_supplement_clean__refine/asset-image10.png` | PNG | Convert Strollo_SynAIRgy_supplement_clean.docx · office_member=word/media/image10.png, frame=0, tile_index=[0, 0] |
| `supplements/Strollo_SynAIRgy_supplement_clean__refine/content.md` | MD | Convert Strollo_SynAIRgy_supplement_clean.docx |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C048 --input downloads/C048 --out runs/C048
```

Expect `C048: 58/58 files ready`. Give your agent only `runs/C048/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
