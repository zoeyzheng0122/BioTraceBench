# Prepare the inputs for one study

Run all commands from the repository root.

## 1. Find the study

Open the [study index](../data/README.md), select an ID, then open **Collect and prepare the files**. The first table in each `MATERIALS.md` lists source files to obtain. The second lists the model inputs after conversion. The [combined CSV](../data/materials.csv) has one row per model input. Filter on `case` and group by `source_path` to see which files come from the same download.

The access column distinguishes tested PDF downloads, manual access and links without a live download test. Manual access may require a publisher export or an institutional licence. The source catalogue records file checks from the original evaluation. The importer checks the files you provide.

For every study, obtain materials from the indicated repositories or publishers under terms covering your intended use. Where access is limited, use the authorized institutional route. An article licence may differ from an attachment or database licence.

## 2. Collect files

For example, create `downloads/C015/` in the repository root. Follow the [C015 checklist](../data/C015/MATERIALS.md). The original paper, its three figures, one trial record and one supplementary PDF produce 12 model inputs. You need only one copy of each original.

| Source | Save as | Check |
| --- | --- | --- |
| Article | JATS XML, or HTML where explicitly listed | The DOI matches the task. An XML article needs its full body. Renaming a PDF does not convert it. |
| Figures and captions | JPG or PNG, plus UTF-8 TXT where listed | Keep listed names. Extract archives before import. The importer can derive captions from the XML. |
| Trial or project record | The listed JSON, TXT, XML or HTML export | Check the registration number or accession. Use the record specified in the task, including sample-level exports when listed. |
| Supplement | Original PDF, DOCX, PPTX or XLSX under `raw/supplements/` | The importer uses the listed attachment to prepare text, figures or worksheet ranges. |
| Metadata tables | UTF-8 CSV or tab-delimited TSV | Retain identifiers, column headers and row structure. See the study's export notes. |

A link may open a project rather than an individual file. Use the filename, archive member, study identifier and export instructions in that case. If the linked version has moved, locate the same study using its DOI or accession. Do not substitute an abstract or a different study.

## 3. Prepare and check

Use Python 3.12. For already prepared files, only Pillow is needed. To convert raw documents on macOS or Linux, install the optional conversion dependencies in the same environment. For WMF or EMF conversion, put LibreOffice’s `soffice` on your PATH.

```sh
python -m pip install Pillow
# Required only when converting source documents or images
python -m pip install -r scripts/conversion-requirements.txt
python scripts/prepare_study.py --case C015 --input downloads/C015 --check
python scripts/prepare_study.py --case C015 --input downloads/C015 --out runs/C015
```

The importer reads local files only. It first looks for the final target at the relative path in the second table. If absent, it uses the first table to find and convert the original. The output directories must be new. For a repeated run, change the output name.

- **Missing file** — locate the printed source path in the first table. One missing PDF can account for several missing outputs.
- **Changed layout** — inspect the new pages, worksheet labels or image tiles. If automatic conversion cannot match them, place the prepared files at the target paths in table 2. Preserve the text, labels and links needed by the task.
- **Wrong study or invalid format** — check the DOI, registry ID, file extension and export type. A browser login page can be saved under an XML filename.
- **Changed file contents** — the tool records current file identities in a separate review folder. Check that the evidence still supports the reference, especially after a registry update.

## 4. Use the prepared study

Expect `C015: 12/12 files ready`. The agent receives only `runs/C015/agent/`. The evaluator uses `runs/C015/reviewer/` for the new submission. The import report in `runs/C015/import.json` identifies changed files. [Continue to generation and scoring](AGENT_INTEGRATION.md).

The checklist counts 2,028 files after preparation. Several may come from one download. Live access depends on the provider.
