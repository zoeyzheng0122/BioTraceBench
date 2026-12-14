# C009 · Study materials

Datopotamab–deruxtecan in early-stage breast cancer: the sequential multiple assignment randomized I-SPY2.2 phase 2 trial

[Article](https://doi.org/10.1038/s41591-024-03266-2) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**18 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C009/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://pmc.ncbi.nlm.nih.gov/articles/PMC12044543/) | `sources/article.html` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT01042379) | `records/NCT01042379.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/6b3b/12044543/90564362bade/nihms-2073062-f0001.jpg) | `figures/nihms-2073062-f0001.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/6b3b/12044543/c04ca03f6c19/nihms-2073062-f0002.jpg) | `figures/nihms-2073062-f0002.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/6b3b/12044543/d59b3b7eaf38/nihms-2073062-f0003.jpg) | `figures/nihms-2073062-f0003.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/6b3b/12044543/d793b04855bf/nihms-2073062-f0004.jpg) | `raw/figures/nihms-2073062-f0004.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://cdn.ncbi.nlm.nih.gov/pmc/blobs/6b3b/12044543/d12bb9e8f8b8/nihms-2073062-f0005.jpg) | `raw/figures/nihms-2073062-f0005.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41591-024-03266-2/MediaObjects/41591_2024_3266_MOESM1_ESM.pdf) | `raw/supplements/41591_2024_3266_MOESM1_ESM.pdf` | Save the named file. | source listed, live access untested | 6 |
| [Open source](https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41591-024-03266-2/MediaObjects/41591_2024_3266_MOESM2_ESM.pdf) | `raw/supplements/41591_2024_3266_MOESM2_ESM.pdf` | Save the named file. | source listed, live access untested | 4 |
| [Open source](https://pmc.ncbi.nlm.nih.gov/articles/PMC12044543/) | `sources/article.converted.xml` | Save the article as JATS XML, or export the XML from an authorized article service. | manual access | 1 |

### Export notes

- Retain the landing article HTML and a separate structured XML export. Confirm the reuse terms for the author manuscript.

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.html` | HTML | Direct export |
| `records/NCT01042379.json` | JSON | Direct export |
| `figures/nihms-2073062-f0001.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/nihms-2073062-f0002.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/nihms-2073062-f0003.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/nihms-2073062-f0004.png` | PNG | Convert nihms-2073062-f0004.jpg · frame=0, tile_index=[0, 0] |
| `figures/nihms-2073062-f0005.png` | PNG | Convert nihms-2073062-f0005.jpg · frame=0, tile_index=[0, 0] |
| `supplements/41591_2024_3266_MOESM1_ESM__refine/page-0001-region-01.png` | PNG | Convert 41591_2024_3266_MOESM1_ESM.pdf · page=1, tile_index=[0, 0] |
| `supplements/41591_2024_3266_MOESM1_ESM__refine/page-0003-region-01.png` | PNG | Convert 41591_2024_3266_MOESM1_ESM.pdf · page=3, tile_index=[0, 0] |
| `supplements/41591_2024_3266_MOESM1_ESM__refine/page-0004-region-01.png` | PNG | Convert 41591_2024_3266_MOESM1_ESM.pdf · page=4, tile_index=[0, 0] |
| `supplements/41591_2024_3266_MOESM1_ESM__refine/page-0007-region-01.png` | PNG | Convert 41591_2024_3266_MOESM1_ESM.pdf · page=7, tile_index=[0, 0] |
| `supplements/41591_2024_3266_MOESM1_ESM__refine/page-0008-region-01.png` | PNG | Convert 41591_2024_3266_MOESM1_ESM.pdf · page=8, tile_index=[0, 0] |
| `supplements/41591_2024_3266_MOESM1_ESM__refine/content.md` | MD | Convert 41591_2024_3266_MOESM1_ESM.pdf |
| `supplements/41591_2024_3266_MOESM2_ESM__refine/page-0001-region-01.png` | PNG | Convert 41591_2024_3266_MOESM2_ESM.pdf · page=1, tile_index=[0, 0] |
| `supplements/41591_2024_3266_MOESM2_ESM__refine/page-0002-region-01.png` | PNG | Convert 41591_2024_3266_MOESM2_ESM.pdf · page=2, tile_index=[0, 0] |
| `supplements/41591_2024_3266_MOESM2_ESM__refine/page-0003-region-01.png` | PNG | Convert 41591_2024_3266_MOESM2_ESM.pdf · page=3, tile_index=[0, 0] |
| `supplements/41591_2024_3266_MOESM2_ESM__refine/content.md` | MD | Convert 41591_2024_3266_MOESM2_ESM.pdf |
| `sources/article.converted.xml` | XML | Direct export |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C009 --input downloads/C009 --out runs/C009
```

Expect `C009: 18/18 files ready`. Give your agent only `runs/C009/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
