# B020 · Study materials

Estrogen Stabilizes Interferon-Inducible Genes During Skeletal Muscle Regeneration

[Article](https://doi.org/10.1177/10998004251411301) · [Source terms](LICENSES.txt) · [Task](README.md) · [All instructions](../../docs/TASK_MATERIALS.md)

**7 required model files.** The first table lists what to collect. The second lists what the model reads. Repeated outputs from one attachment require only one download.

## 1. Collect the source files

Create `downloads/B020/` in the repository root. Save each item at the path below, including its subfolders. For a converted document, keep the original under `raw/`. You can also supply the prepared files from step 2 directly.

| Source | Path within the study folder | Action | Access check | Outputs |
| --- | --- | --- | --- | ---: |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE311704&targ=self&form=text&view=brief) | `records/GEO-GSE311704-project.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE311704&targ=gsm&form=text&view=brief) | `records/GEO-GSE311704-samples.txt` | Export the indicated record or selected fields in the target format. | source listed, live access untested | 1 |
| [Open source](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12929644/fullTextXML) | `sources/article.xml` | Save the full JATS XML. Check the DOI and article body. | source listed, live access untested | 2 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12929644.1/10.1177_10998004251411301-fig1.jpg) | `figures/10.1177_10998004251411301-fig1.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12929644.1/10.1177_10998004251411301-fig2.jpg) | `figures/10.1177_10998004251411301-fig2.jpg` | Save the named file. | source listed, live access untested | 1 |
| [Open source](https://pmc-oa-opendata.s3.amazonaws.com/PMC12929644.1/10.1177_10998004251411301-fig3.jpg) | `figures/10.1177_10998004251411301-fig3.jpg` | Save the named file. | source listed, live access untested | 1 |

## 2. Check the model inputs

File paths are relative to the model input folder. The importer copies direct exports and creates the derived files from step 1. For new layouts, check the selected parts against the original evidence.

| Target file | Format | Preparation |
| --- | --- | --- |
| `records/GEO-GSE311704-project.txt` | TXT | Direct export |
| `records/GEO-GSE311704-samples.txt` | TXT | Direct export |
| `sources/article.xml` | XML | Direct export |
| `figures/10.1177_10998004251411301-fig1.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/10.1177_10998004251411301-fig2.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/10.1177_10998004251411301-fig3.jpg` | JPG | Direct export · frame=0, tile_index=[0, 0] |
| `figures/captions.txt` | TXT | Extract from XML |

## 3. Import and run

From the repository root, run the following command after [setup](../../docs/TASK_MATERIALS.md).

```sh
python scripts/prepare_study.py --case B020 --input downloads/B020 --out runs/B020
```

Expect `B020: 7/7 files ready`. Give your agent only `runs/B020/agent/`. Save its database there, then [prepare a new evaluation](../../docs/AGENT_INTEGRATION.md).
