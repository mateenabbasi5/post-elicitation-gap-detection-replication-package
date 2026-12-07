# Retrospective Expert Assessment of the Benchmark

## Overview

This folder contains the materials and results of the retrospective expert assessment of the five benchmark scenarios and the 40 proposed gold-standard requirements gaps.

The assessment was conducted after the initial LLM executions to examine gap validity, category fit, evidence sufficiency, evidence accuracy, gap distinctness, and realism.

Two expert reviewers assessed the benchmark using a structured evaluation form. The assessment records are shared with permission, and direct identifiers and personal metadata have been excluded from the reviewer extracts. These files are values-only extracts, not the original completed submissions.

## Folder Contents

| File | Description |
|---|---|
| `00_Expert_Instructions.pdf` | Instructions provided to the expert reviewers. |
| `01_G1-G6_Taxonomy.pdf` | Definitions and assessment guidance for the six requirements gap categories. |
| `02_Expert_Evaluation_Form.xlsx` | Structured evaluation form used for the expert assessment. |
| `Reviewer_A_Anonymized.xlsx` | De-identified extract of Reviewer A's gap-level and scenario-level assessments. |
| `Reviewer_B_Anonymized.xlsx` | De-identified extract of Reviewer B's gap-level and scenario-level assessments. |
| `expert_ratings_comparison.csv` | Consolidated gap-level ratings and technical comments from both reviewers. |
| `scenario_level_assessment.csv` | Scenario-level assessments for all five scenarios from both reviewers. |
| `expert_agreement_metrics.csv` | Exact percentage agreement and unweighted Cohen's kappa for comparable assessment criteria. |
| `expert_agreement_by_scenario.csv` | Criterion-specific agreement across the five scenarios. |
| `expert_rating_counts.csv` | Distribution of expert ratings, including missing responses. |
| `joint_acceptance_by_gap_type.csv` | Distribution of jointly accepted gaps across the six gap categories. |

## Assessment and Agreement

Both reviewers completed validity assessments for all 40 proposed gold-standard gaps. Comparable category-fit ratings were available for 37 gaps.

Agreement was calculated using exact percentage agreement and unweighted Cohen's kappa.

| Criterion | Paired Ratings | Identical Ratings | Agreement | Cohen's Kappa |
|---|---:|---:|---:|---:|
| Gap validity | 40 | 22 | 55.0% | 0.050 |
| Category fit | 37 | 22 | 59.5% | 0.204 |

Missing responses were excluded separately for each criterion. Uncertain ratings were treated as recorded responses rather than missing data. Empty fields in the consolidated records indicate missing responses, not negative ratings.

The remaining four gap-level criteria contain ratings from only one reviewer and are therefore reported descriptively. Each of these criteria has 36 recorded ratings. Agreement statistics for these criteria are not available.

## Jointly Accepted Gold-Standard Gaps

A total of 18 gaps received Yes ratings from both reviewers on both gap validity and category fit.

| Gap Type | Total Gaps | Jointly Accepted |
|---|---:|---:|
| G1 Missing Requirements | 10 | 5 |
| G2 Hidden Assumptions | 5 | 1 |
| G3 Inconsistencies | 10 | 8 |
| G4 Decision Voids | 5 | 3 |
| G5 Traceability Gaps | 5 | 1 |
| G6 Stakeholder Silence | 5 | 0 |
| **Total** | **40** | **18** |

These 18 gaps were used in the exploratory sensitivity analysis provided in the [cross-model analysis folder](../06_Cross_Model_Analysis/).

## Scope and Limitations

The expert assessment provides additional evidence regarding the validity and interpretation of the proposed benchmark annotations. The submitted ratings preserve disagreements, uncertainty, and missing responses.

Joint acceptance was determined using gap validity and category fit only. Three gaps within the jointly accepted subset were identified as overlapping or duplicative by the reviewer who completed the distinctness assessment. The subset should therefore not be interpreted as a fully validated replacement gold standard.

The primary evaluation retains the original 40 gold-standard gaps and the original scoring decisions.

The expert assessment concerns benchmark annotations rather than the independent reliability of LLM prediction scoring. The original instructions requested separate assessments. The submitted records do not establish full blinding or whether AI assistance was used. Further information is provided in [PACKAGE_NOTES.md](../PACKAGE_NOTES.md).

## Reproducibility

The consolidated `expert_ratings_comparison.csv` file provides the expert assessment input for the reproduction script located at:

`../06_Cross_Model_Analysis/reproduce_results.py`

The script reproduces the agreement statistics, joint acceptance counts, and sensitivity analysis using the recorded expert judgments and original LLM scoring records.
