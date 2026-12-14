# C040 · Study materials

Outcomes of tofacitinib dose reduction in patients with ulcerative colitis in stable remission: a long-term follow-up of the randomized RIVETING trial

[Article](https://doi.org/10.1093/crocol/otag093) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**24 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/C040/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13525840/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 1 |
| [Open source](https://clinicaltrials.gov/api/v2/studies/NCT03281304) | `records/NCT03281304.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13525840.1/otag093f1.webp) | `raw/figures/otag093f1.webp` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13525840.1/otag093f2.webp) | `raw/figures/otag093f2.webp` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13525840.1/otag093f3.webp) | `raw/figures/otag093f3.webp` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13525840.1/otag093f6.webp) | `raw/figures/otag093f6.webp` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13525840.1/otag093_supplementary_data.pdf) | `raw/supplements/otag093_supplementary_data.pdf` | Save the named file. | source listed, live access untested | 18 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `sources/article.xml` | XML | Direct export |
| `records/NCT03281304.json` | JSON | Direct export |
| `figures/otag093f1.png` | PNG | Convert otag093f1.webp · frame=0, tile_index=[0, 0] |
| `figures/otag093f2.png` | PNG | Convert otag093f2.webp · frame=0, tile_index=[0, 0] |
| `figures/otag093f3.png` | PNG | Convert otag093f3.webp · frame=0, tile_index=[0, 0] |
| `figures/otag093f6.png` | PNG | Convert otag093f6.webp · frame=0, tile_index=[0, 0] |
| `supplements/otag093_supplementary_data__refine/page-0001-region-01.png` | PNG | Convert otag093_supplementary_data.pdf · page=1, tile_index=[0, 0] |
| `supplements/otag093_supplementary_data__refine/page-0002-region-01.png` | PNG | Convert otag093_supplementary_data.pdf · page=2, tile_index=[0, 0] |
| `supplements/otag093_supplementary_data__refine/page-0004-region-01.png` | PNG | Convert otag093_supplementary_data.pdf · page=4, tile_index=[0, 0] |
| `supplements/otag093_supplementary_data__refine/page-0005-region-01.png` | PNG | Convert otag093_supplementary_data.pdf · page=5, tile_index=[0, 0] |
| `supplements/otag093_supplementary_data__refine/page-0007-region-01.png` | PNG | Convert otag093_supplementary_data.pdf · page=7, tile_index=[0, 0] |
| `supplements/otag093_supplementary_data__refine/page-0008-region-01.png` | PNG | Convert otag093_supplementary_data.pdf · page=8, tile_index=[0, 0] |
| `supplements/otag093_supplementary_data__refine/page-0009-region-01.png` | PNG | Convert otag093_supplementary_data.pdf · page=9, tile_index=[0, 0] |
| `supplements/otag093_supplementary_data__refine/page-0010-region-01.png` | PNG | Convert otag093_supplementary_data.pdf · page=10, tile_index=[0, 0] |
| `supplements/otag093_supplementary_data__refine/page-0011-region-01.png` | PNG | Convert otag093_supplementary_data.pdf · page=11, tile_index=[0, 0] |
| `supplements/otag093_supplementary_data__refine/page-0012-region-01.png` | PNG | Convert otag093_supplementary_data.pdf · page=12, tile_index=[0, 0] |
| `supplements/otag093_supplementary_data__refine/page-0013-region-01.png` | PNG | Convert otag093_supplementary_data.pdf · page=13, tile_index=[0, 0] |
| `supplements/otag093_supplementary_data__refine/page-0014-region-01.png` | PNG | Convert otag093_supplementary_data.pdf · page=14, tile_index=[0, 0] |
| `supplements/otag093_supplementary_data__refine/page-0016-region-01.png` | PNG | Convert otag093_supplementary_data.pdf · page=16, tile_index=[0, 0] |
| `supplements/otag093_supplementary_data__refine/page-0017-region-01.png` | PNG | Convert otag093_supplementary_data.pdf · page=17, tile_index=[0, 0] |
| `supplements/otag093_supplementary_data__refine/page-0018-region-01.png` | PNG | Convert otag093_supplementary_data.pdf · page=18, tile_index=[0, 0] |
| `supplements/otag093_supplementary_data__refine/page-0019-region-01.png` | PNG | Convert otag093_supplementary_data.pdf · page=19, tile_index=[0, 0] |
| `supplements/otag093_supplementary_data__refine/page-0020-region-01.png` | PNG | Convert otag093_supplementary_data.pdf · page=20, tile_index=[0, 0] |
| `supplements/otag093_supplementary_data__refine/content.md` | MD | Convert otag093_supplementary_data.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case C040 --input downloads/C040 --out runs/C040
```

Expect `C040: 24/24 files ready`. Give your agent only `runs/C040/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
