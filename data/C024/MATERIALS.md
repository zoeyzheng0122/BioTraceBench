# C024 · Study materials

Comparative Effects of Minodronate and Alendronate on Low Back Pain in Postmenopausal Osteoporosis and Age Influence: A Head-to-Head, Randomized Clinical Trial

[Article](https://doi.org/10.2147/CIA.S541940) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**10 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C024/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12669058/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12669058.1/CIA-20-2219-g0001.jpg) | `figures/CIA-20-2219-g0001.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12669058.1/CIA-20-2219-g0002.jpg) | `figures/CIA-20-2219-g0002.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12669058.1/CIA-20-2219-g0003.jpg) | `figures/CIA-20-2219-g0003.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://www.dovepress.com/article/supplementary_file/541940/Supplementary%20Files0909_1.docx) | `raw/supplements/Supplementary_Files0909_1.docx` | Save the named file. | source listed, live access untested | 5 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `figures/CIA-20-2219-g0001.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/CIA-20-2219-g0002.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/CIA-20-2219-g0003.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/captions.txt` | TXT | Extract from XML |
| `supplements/Supplementary_Files0909_1__refine/asset-image1.png` | PNG | Convert Supplementary_Files0909_1.docx · office_member=word/media/image1.png, frame=0, tile_index=[0, 0] |
| `supplements/Supplementary_Files0909_1__refine/asset-image2.png` | PNG | Convert Supplementary_Files0909_1.docx · office_member=word/media/image2.png, frame=0, tile_index=[0, 0] |
| `supplements/Supplementary_Files0909_1__refine/asset-image3.png` | PNG | Convert Supplementary_Files0909_1.docx · office_member=word/media/image3.png, frame=0, tile_index=[0, 0] |
| `supplements/Supplementary_Files0909_1__refine/asset-image4.png` | PNG | Convert Supplementary_Files0909_1.docx · office_member=word/media/image4.png, frame=0, tile_index=[0, 0] |
| `supplements/Supplementary_Files0909_1__refine/content.md` | MD | Convert Supplementary_Files0909_1.docx |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C024 --input downloads/C024 --out runs/C024
```

Expect `C024: 10/10 files ready`. Give your agent only `runs/C024/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
