# Test a model on one study

## Prepare a study

Run the commands from the repository root. Follow the [B008 checklist](../data/B008/MATERIALS.md) to collect the files in `downloads/B008/`. See [input preparation](TASK_MATERIALS.md) for conversion dependencies.

```sh
python scripts/prepare_study.py --case B008 --input downloads/B008 --out runs/B008
```

For a different study, follow the [materials guide](TASK_MATERIALS.md) and substitute the study ID in all paths and commands below.

## Generate a new database

Give the model access only to `runs/B008/agent/`. This folder contains the task prompt, shared instructions, target JSON schema and study inputs. Ask the model to read `generation-prompt.md` and write one JSON object to `database.json` in that folder. Keep references and judgments outside the model workspace.

## Evaluate the submission

Prepare a fresh review for this output.

```sh
python scripts/score_output.py prepare --artifact-root runs/B008/reviewer --case B008 --database runs/B008/agent/database.json --out review-plan
```

The reviewer reads `review-plan/packet.json` and the study materials in the reviewer folder. Follow the packet's instruction and response schema to produce `judgment.json`. Include object matches, evidence locations, field decisions and any required reporting states. Resolve disputed items against the sources before calculating scores.

```sh
python scripts/score_output.py finalize --artifact-root runs/B008/reviewer --plan review-plan --judgment judgment.json --actor "Reviewer name" --out scored-output
```

Replace the actor label with the actual reviewer. Read `scored-output/score.json`. Use a fresh output path for each step and keep the same reviewer folder throughout. See [score definitions](EVALUATION.md).

## Compare runs

Use the same evidence, task and scoring rules across agents. Record the model, available tools, input handling and budgets. Store any credentials outside the study folder.
