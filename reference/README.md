# Reference databases

One final scoring reference per study. The case ID is the filename.

| Domain | Cases | Example |
| --- | --- | --- |
| [Basic research](basic-research/) | B001–B050 | [B008](basic-research/B008.json) |
| [Clinical trials](clinical-trials/) | C001–C050 | [C008](clinical-trials/C008.json) |

Keep these files separate from the model inputs. The evaluator also uses `information-states.json` for reporting states, `source-dispositions.json` for scoring eligibility and `reference-content-digests.json` to check reference content.

## Scoring eligibility

Of 2,967 reference records, 2,963 count toward Record F1. B004 has one optional control condition, C019 has two conflicting population sizes and C037 has one result with an unclear comparison. Supported fields can still count. B005 uses the unit in the selected preparation protocol and retains the conflicting report.

For each decision in `source-dispositions.json`, match `case` and `evidence_ids` to [source-evidence.csv](source-evidence.csv). Row and XML element indices start at zero. XML elements follow document order, including the root. Line numbers start at one.

[Study index](../data/README.md) · [Scoring rules](../docs/EVALUATION.md)
