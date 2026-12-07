# Post Hoc Audit of ChatGPT False Positives

## Overview

This folder contains the materials supporting the post hoc false-positive audit described in the study. The audit examined whether predictions classified as false positives under strict gold-standard matching represented incorrect findings or potentially useful requirements issues.

Two experts who were not involved in constructing the benchmark scenarios reviewed seven ChatGPT predictions from scenarios S2 and S3.

## Folder Contents

| File | Description |
|---|---|
| `audit_methodology.md` | Describes the purpose, scope, classification criteria, and methodology of the audit. |
| `audit_candidate_predictions.csv` | Contains the seven false-positive predictions from S2 and S3, extracted from the original prediction and scoring records. |
| `audit_results.csv` | Contains the aggregate results of the expert audit across the three classification categories. |

The normalization notes in `audit_candidate_predictions.csv` correspond to the original strict matching assessment and are separate from the subsequent expert audit judgments.

## Audit Results

The seven predictions were classified as follows:

| Category | Description | Count |
|---|---|---:|
| A | Potential positive finding under a broader interpretation | 2 |
| B | Requirements-relevant issue with a category or issue-boundary mismatch | 2 |
| C | Finding not considered a genuine requirements gap | 3 |
| **Total** | | **7** |

## Scope and Limitations

The audit was exploratory and limited to seven ChatGPT predictions across two scenarios. The available audit results are reported at the aggregate level; individual expert classifications and original written audit instructions are not included. The reproduction script regenerates the seven candidate records but does not independently recalculate the aggregate expert classifications.

The audit provides additional context for interpreting false positives under strict gold-standard matching. It did not modify the original benchmark annotations, scoring decisions, or reported detection metrics.
