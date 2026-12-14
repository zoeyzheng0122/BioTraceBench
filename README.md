<h1 align="center">BioTraceBench</h1>

<p align="center"><strong>Can a model reconstruct a biomedical study as a linked database?</strong></p>

<p align="center">
  <a href="https://github.com/zoeyzheng0122/BioTraceBench/actions/workflows/ci.yml"><img src="https://github.com/zoeyzheng0122/BioTraceBench/actions/workflows/ci.yml/badge.svg?branch=main" alt="Scoring tests"></a>
  <img src="https://img.shields.io/badge/Python-3.12%2B-3776AB" alt="Python 3.12 or later">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-22863a" alt="MIT license"></a>
</p>

<p align="center">
  <a href="docs/DATASET.md">Dataset</a> ·
  <a href="reference/README.md">Reference databases</a> ·
  <a href="docs/EVALUATION.md">Evaluation</a> ·
  <a href="CITATION.cff">Citation</a>
</p>

BioTraceBench tests whether language models can build linked databases from biomedical studies. A model reads the study materials and a target schema, then returns a `database.json` file. The evaluation checks each value and its links to the correct population, sample or assay.

The benchmark covers **100 studies** (50 clinical and 50 basic research). The [study index](data/README.md) lists each task, its required inputs and its reference database.

<p align="center">
  <a href="docs/assets/biotracebench-workflow.png"><img src="docs/assets/biotracebench-workflow.png" alt="BioTraceBench workflow from biomedical study materials and a task brief to linked JSON tables" width="900"></a>
</p>

To reproduce the paper results, download `BioTraceBench-reproduction.tar.gz` from Releases (v1.2.0) and follow `docs/REPRODUCTION.md` inside the archive.

## Tasks and scoring

| Domain | What the database represents | Task |
| --- | --- | --- |
| [Clinical research](docs/CLINICAL_TRIALS.md) | Analysis populations, measures, results and links between populations | [C008](data/C008/README.md) |
| [Basic research](docs/BASIC_RESEARCH.md) | Samples, experimental conditions and assay runs | [B008](data/B008/README.md) |

[Experimental Fidelity Evaluation](docs/EVALUATION.md) matches records by the study objects they describe. **Field F1** measures how well a model recovers individual fields. **Record F1** counts a record as correct only when all applicable fields, reporting states and links agree with the reference.

## Quick start

Use Python 3.12 or later. Install the scorer and run the synthetic example.

```sh
git clone https://github.com/zoeyzheng0122/BioTraceBench.git
cd BioTraceBench
python3 -m venv .venv
source .venv/bin/activate
python -m pip install . Pillow
biotracebench-demo --out demo-output
```

The demo writes `demo-output/synthetic_score.json`. Expect Field F1 of approximately 0.7273 and Record F1 of 0.5.

## Evaluate a model

1. Choose a [study](data/README.md) and [prepare its inputs](docs/TASK_MATERIALS.md) using the study checklist.
2. Give the model only the `agent/` folder and ask it to write `database.json`.
3. [Prepare a review and calculate scores](docs/AGENT_INTEGRATION.md) using the separate `reviewer/` folder.

[Contributing](CONTRIBUTING.md) · [Software licence](LICENSE) · [Study credits and terms](THIRD_PARTY.md)
