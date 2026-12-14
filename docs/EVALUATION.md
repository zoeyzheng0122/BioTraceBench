# Evaluate a database

Experimental Fidelity Evaluation aligns submitted and reference records by the experimental objects they describe. Field F1 measures recovery of scientific fields. Record F1 measures recovery of complete records, including required fields, links, and applicable reporting states.

Follow the [evaluation workflow](AGENT_INTEGRATION.md) to prepare the review packet, check model predictions against source evidence and calculate scores. The scorer requires a completed judgment for each submission.

## Score format and paper notation

Final scores are under `metrics.field` and `metrics.record` in `score.json`.
Both objects use the same keys:

| Paper notation | JSON key | Meaning |
| --- | --- | --- |
| M | `tp` | Integer count of matched fields or complete records |
| P | `predicted` | Integer count of eligible predictions |
| G | `gold` | Integer count of eligible reference targets |
| Precision | `precision` | M / P |
| Recall | `recall` | M / G |
| F1 | `f1` | 2M / (P + G) |

JSON stores metrics on the 0–1 scale. To convert to percentages, multiply by 100. For
example, `0.8756` is `87.56%`. If G is zero, all three metrics are `null`.
If G is positive and P is zero, all three metrics are zero. Field and record
eligibility are assessed separately.

Within a study, counts are pooled across its tables before computing the six
metrics. Paper summaries average each study-level metric over eligible studies
within each domain, then give the basic and clinical domain means equal weight.
Undefined metrics are omitted from the corresponding average. Assigned-zero
outputs remain included when the reference targets are eligible. Overall F1 is
the average of study F1 values under these weights, not a new F1 calculated from
averaged precision and recall.

The installed command and `scripts/score_output.py` both use
`biotracebench_analysis.replay.scoring.projected` for final counting.
`mark_all()` validates judgment coverage and returns diagnostics before
eligibility and reporting-state checks. Use `finalize` and its `metrics` object
when reporting results.

## Scoring rules

- Field F1 counts nonempty scientific fields. Record F1 requires all applicable fields, reporting states, and relationships to agree.
- Extra records and duplicate predictions count toward the prediction denominator. Study eligibility rules govern source conflicts, excluded targets, and optional answers.
- For continuous values, check equality first. A finer prediction can be rounded to precision supported by the reference source. Counts, denominators, identifiers, and values with unknown source precision require exact agreement.

The `actor` field in `score.json` identifies the reviewer. See [scoring eligibility](../reference/README.md#scoring-eligibility) for source evidence and exceptions.
