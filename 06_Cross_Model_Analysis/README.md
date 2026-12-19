# Cross-Model Analysis

## Overview

This folder contains the combined analytical results for ChatGPT (GPT-5.4), Claude Sonnet 5.5, and Gemini 3.1 Pro across the five benchmark scenarios.

The results are calculated from the original gold-standard annotations, prediction logs, normalization and scoring records, and retrospective expert assessment data.

The analysis covers detection effectiveness, evidence-grounding quality, variation across gap categories and scenarios, cross-model gap recovery, and recall on the jointly accepted subset of gold-standard gaps.

## Folder Contents

| File | Description |
|---|---|
| `overall_model_performance.csv` | Overall detection counts, precision, recall, F1-score, and evidence-grounding scores for each model. |
| `performance_by_gap_type.csv` | Detection counts and performance metrics for each model across the six gap categories (G1–G6). |
| `evidence_grounding_comparison.csv` | Fully grounded, partially grounded, and unsupported prediction counts and evidence-grounding scores. |
| `cross_scenario_performance.csv` | Detection effectiveness and evidence-grounding quality for each model across the five scenarios. |
| `gold_gap_recovery.csv` | Individual gold-standard gap identifiers and binary recovery indicators for all three models. |
| `gold_gap_recovery_agreement.csv` | Distribution of gold-standard gaps according to the number of models that correctly recovered each gap. |
| `Expert_Review_Recall_Audit.csv` | Gap-level expert validity and category-fit ratings, joint acceptance indicators, and recovery status for each model. |
| `expert_subset_recall.csv` | Recall comparison between the complete 40-gap benchmark and the 18 jointly accepted gaps. |
| `subset_recovery_agreement.csv` | Cross-model gap recovery agreement for the complete benchmark and the jointly accepted subset. |
| `reproduce_results.py` | Python script for reproducing the quantitative results from the experimental records. |

## Evaluation Metrics

Detection effectiveness is measured using precision, recall, and F1-score under strict gold-standard matching.

| Metric | Definition |
|---|---|
| Precision | TP / (TP + FP) |
| Recall | TP / (TP + FN) |
| F1-score | 2TP / (2TP + FP + FN) |
| Evidence grounding (EG) | Number of fully grounded predictions / Total number of predictions |

TP, FP, and FN denote true positives, false positives, and false negatives, respectively.

When no predictions are produced for a gap category, precision is undefined. For descriptive consistency, these cases are represented as zero in the category-level results and identified using `Precision_Defined=0`.

Overall model metrics are calculated from pooled counts across the five scenarios rather than by averaging individual scenario scores. Numerical ratios in the CSV files are reported to up to nine decimal places.

## Gold-Gap Recovery Agreement

Gold-gap recovery is determined using the original strict true-positive matches. Each gold-standard gap is counted once for each model that correctly recovered it.

The recovery analysis identifies gaps that were detected by none, one, two, or all three models.

These results describe agreement in gap recovery across the three models. They do not measure repeated-run stability within an individual model or inter-rater agreement between human evaluators.

## Sensitivity Analysis

The retrospective expert assessment identified 18 gold-standard gaps that received Yes ratings from both reviewers on both gap validity and category fit.

The sensitivity analysis compares recall on this jointly accepted subset with recall on the complete 40-gap benchmark.

| Model | Full Benchmark Recall | Jointly Accepted Subset Recall |
|---|---:|---:|
| ChatGPT (GPT-5.4) | 42.5% (17/40) | 66.7% (12/18) |
| Claude Sonnet 5.5 | 57.5% (23/40) | 72.2% (13/18) |
| Gemini 3.1 Pro | 37.5% (15/40) | 66.7% (12/18) |

The analysis retains the original strict matching decisions. Predictions associated with gaps outside the subset are not reclassified as false positives. Therefore, precision and F1-score are not recalculated for the subset.

The analysis is retrospective and exploratory. The jointly accepted subset differs in category composition from the complete benchmark and does not constitute a fully validated replacement gold standard.

## Reproducing the Results

The reproduction script uses only Python's standard library and does not require external libraries, LLM API access, or API keys.

Run the following command from the root directory of the replication package:

```bash
python 06_Cross_Model_Analysis/reproduce_results.py
```

The reproduced results are written to the `reproduced_results/` directory by default. To specify another output directory, use:

```bash
python 06_Cross_Model_Analysis/reproduce_results.py --output PATH
```

The script writes 14 derived CSVs across the corresponding analysis subdirectories. Output directories cannot overlap the source directories or package root. The script leaves the original experimental records and provided analytical results unchanged.

The following command additionally verifies the distributed model-file checksums recorded in the manifest and compares the regenerated CSVs with the distributed derived CSVs. Original source checksums are retained for provenance; the ten modified metrics Word documents are documented in [PACKAGE_NOTES.md](../PACKAGE_NOTES.md):

```bash
python 06_Cross_Model_Analysis/reproduce_results.py --verify
```

The script uses the structured expert ratings CSV as input. It also regenerates the seven post hoc audit candidate records; the aggregate expert audit counts are reported separately and are not recalculated from individual audit judgments.

## Scope and Limitations

The reproduction script recalculates the quantitative results using the existing experimental records and expert assessments. It does not perform new LLM executions, generate new expert judgments, independently verify human scoring decisions, or modify the original benchmark annotations.

The reproduced results are conditional on the original strict matching and evidence-grounding assessments.
