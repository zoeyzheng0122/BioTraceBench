# B037 · Study materials

TGF- β signaling promotes astroglial activation and TDP-43 proteinopathy in organoid models of frontotemporal lobar degeneration

[Article](https://doi.org/10.1172/JCI190035) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**18 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B037/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE282668&targ=self&form=text&view=brief) | `records/GEO-GSE282668-project.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE282668&targ=gsm&form=text&view=brief) | `records/GEO-GSE282668-samples.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13367973/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | manual access | 2 |
| [Open source](https://zenodo.org/api/records/20709533) | `records/Zenodo-20709533-record.json` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13367973.1/jci-136-190035-g083.jpg) | `figures/jci-136-190035-g083.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13367973.1/jci-136-190035-g084.jpg) | `figures/jci-136-190035-g084.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13367973.1/jci-136-190035-g085.jpg) | `figures/jci-136-190035-g085.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13367973.1/jci-136-190035-g086.jpg) | `figures/jci-136-190035-g086.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13367973.1/jci-136-190035-g087.jpg) | `figures/jci-136-190035-g087.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13367973.1/jci-136-190035-g088.jpg) | `figures/jci-136-190035-g088.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13367973.1/jci-136-190035-g089.jpg) | `figures/jci-136-190035-g089.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13367973.1/jci-136-190035-g090.jpg) | `figures/jci-136-190035-g090.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13367973.1/jci-136-190035-g091.jpg) | `figures/jci-136-190035-g091.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13367973.1/jci-136-190035-g092.jpg) | `figures/jci-136-190035-g092.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://zenodo.org/api/records/20709533) | `records/Zenodo-20709533-record.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC13367973.1/jci-136-190035-s093.pdf) | `raw/supplements/jci-136-190035-s093.pdf` | Save the named file. | source listed, live access untested | 2 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/GEO-GSE282668-project.txt` | TXT | Direct export |
| `records/GEO-GSE282668-samples.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `records/Zenodo-20709533-record.json` | JSON | Direct export |
| `figures/captions.txt` | TXT | Extract from XML |
| `figures/jci-136-190035-g083.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/jci-136-190035-g084.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/jci-136-190035-g085.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/jci-136-190035-g086.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/jci-136-190035-g087.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/jci-136-190035-g088.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/jci-136-190035-g089.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/jci-136-190035-g090.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/jci-136-190035-g091.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/jci-136-190035-g092.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `records/Zenodo-20709533-record.txt` | TXT | Direct export |
| `supplements/jci-136-190035-s093__refine/page-0004-region-01.png` | PNG | Convert jci-136-190035-s093.pdf · page=4, tile_index=[0, 0] |
| `supplements/jci-136-190035-s093__refine/content.md` | MD | Convert jci-136-190035-s093.pdf |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B037 --input downloads/B037 --out runs/B037
```

Expect `B037: 18/18 files ready`. Give your agent only `runs/B037/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
