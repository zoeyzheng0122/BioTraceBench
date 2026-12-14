# Contributing

For a dataset or scoring issue, include the case ID, the file or field in question, and the relevant source or output. For a software issue, include the command, Python version, and observed result.

For a pull request, explain the effect of the change and how you checked it. After [setup](README.md#quick-start), check the scoring interface and study files from the repository root.

```sh
python -B -m unittest discover -s tests
python scripts/index_studies.py --check
```
