# Dataset

BioTraceBench contains 100 tasks from published studies. Each task asks for a JSON database that preserves the experimental design described by a fixed set of study materials.

| Domain | Studies | Schema | Browse |
| --- | ---: | --- | --- |
| Basic research | 50 | [Sample, condition, assay run](../src/biotracebench/review_configs/schemas/basic-research.schema.json) | [Basic studies](../data/README.md#basic-research) |
| Clinical research | 50 | [Population, measure, result, population relation](../src/biotracebench/review_configs/schemas/clinical-trials.schema.json) | [Clinical studies](../data/README.md#clinical-research) |

## Find the files for a study

Open the [study index](../data/README.md) and select a case, such as [B008](../data/B008/README.md) or [C008](../data/C008/README.md). Each case directory contains `query.md`, `generation-prompt.md`, `task.json`, `inputs.json`, and its source license notices.

Use the [file checklists](../data/materials.csv) to locate the 2,028 inputs across all studies. One download can supply several inputs. The [materials guide](TASK_MATERIALS.md) explains how to prepare them.

Follow the [model evaluation guide](AGENT_INTEGRATION.md) to build a workspace and score a new database. Keep the [reference databases](../reference/README.md) separate from the files given to the model.
