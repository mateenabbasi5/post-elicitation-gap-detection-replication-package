# Evidence-Grounded Post-Elicitation Requirements Gap Detection Across Software Artifacts: A Multi-Model Benchmark Study

## Overview

This replication package accompanies the study *Evidence-Grounded Post-Elicitation Requirements Gap Detection Across Software Artifacts: A Multi-Model Benchmark Study*.

The study presents the Gap Intelligence Model (GIM), an evidence-grounded analysis framework for identifying and reporting post-elicitation requirements gaps across software artifacts. The benchmark contains five controlled scenarios, 40 researcher-defined gold-standard gaps, and archived records for three large language model (LLM) conditions. The evaluation uses strict gold-standard matching and an evidence-grounding assessment.

The package includes the original experimental records, a post hoc false-positive audit, a retrospective expert assessment of the benchmark, and cross-model analyses. The expert assessment and sensitivity analysis reuse the original model outputs and matching decisions.

## Benchmark Structure

| Scenario | Domain | Gold-standard gaps |
|---|---|---:|
| S1 | Clinic appointment booking | 8 |
| S2 | E-commerce returns | 8 |
| S3 | University course registration | 8 |
| S4 | Travel reimbursement | 8 |
| S5 | Warehouse inventory | 8 |
| **Total** | | **40** |

Each scenario contains meeting transcript excerpts, requirements specifications, backlog items, acceptance criteria, and decision logs. Clean and seeded versions are included in the archived scenario materials.

| ID | Gap category | Gold-standard gaps |
|---|---|---:|
| G1 | Missing Requirements | 10 |
| G2 | Hidden Assumptions | 5 |
| G3 | Inconsistencies | 10 |
| G4 | Decision Voids | 5 |
| G5 | Traceability Gaps | 5 |
| G6 | Stakeholder Silence | 5 |
| **Total** | | **40** |

The recorded model conditions are ChatGPT (GPT-5.4), Claude Sonnet 5.5, and Gemini 3.1 Pro. The package contains 15 model-scenario executions and 123 candidate gap predictions. The archived system and user prompt files are byte-identical across the three models within each scenario. The scope of the archived input records is described under Data Provenance and Scope Limitations.

## Repository Contents

| Directory or file | Description |
|---|---|
| [`01_ChatGPT_5.4/`](01_ChatGPT_5.4/) | Archived ChatGPT records for S1–S5. |
| [`02_Claude_Sonnet_5.5/`](02_Claude_Sonnet_5.5/) | Archived Claude records for S1–S5. |
| [`03_Gemini_3.1_Pro/`](03_Gemini_3.1_Pro/) | Archived Gemini records for S1–S5. |
| [`04_Post_Hoc_False_Positive_Audit/`](04_Post_Hoc_False_Positive_Audit/) | Audit methodology, seven candidate predictions, and aggregate expert audit results. |
| [`05_Retrospective_Expert_Assessment/`](05_Retrospective_Expert_Assessment/) | Review materials, de-identified reviewer assessments, and agreement statistics. |
| [`06_Cross_Model_Analysis/`](06_Cross_Model_Analysis/) | Combined performance metrics, gap recovery, sensitivity analysis, and reproduction script. |
| [`source_file_manifest.csv`](source_file_manifest.csv) | Source archive paths, distributed-file SHA-256 digests, and original-source SHA-256 digests for the 180 model-archive-derived files. |
| [`PACKAGE_NOTES.md`](PACKAGE_NOTES.md) | Data provenance, archive conventions, documented inconsistencies, and reproducibility notes. |

The model-specific scenario directories contain the original clean and seeded documents, frozen prompts, raw model outputs, gold-standard CSVs, prediction logs, normalization/scoring records, false-negative records, and archived metrics and workbooks. A separate ChatGPT S5 false-negative record was reconstructed from the original matching decisions. The quantitative analysis uses the CSV records rather than the metric tables embedded in Word documents or the replication workbooks.

## Overall Detection Performance

| Model | Predictions | TP | FP | FN | Precision | Recall | F1 | EG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ChatGPT (GPT-5.4) | 32 | 17 | 15 | 23 | 0.53 | 0.43 | 0.47 | 0.78 |
| Claude Sonnet 5.5 | 60 | 23 | 37 | 17 | 0.38 | 0.58 | 0.46 | 1.00 |
| Gemini 3.1 Pro | 31 | 15 | 16 | 25 | 0.48 | 0.38 | 0.42 | 0.90 |

TP, FP, and FN denote true positives, false positives, and false negatives. EG is the proportion of predictions classified as fully evidence-grounded. Metrics are pooled across the five scenarios, not averaged across scenario-level metrics. The table shows rounded values; the analytical CSVs provide greater precision.

## Cross-Model Gold-Gap Recovery

| Number of models recovering a gap | Gold-standard gaps |
|---|---:|
| 0 | 14 |
| 1 | 9 |
| 2 | 5 |
| 3 | 12 |
| **Total** | **40** |

Recovery is based on the original strict true-positive matches, with one credit per gold-standard gap per model. The distribution describes recovery overlap across model conditions, not repeated-run stability or human inter-rater agreement.

## Post Hoc False-Positive Audit

Two experts who were not involved in constructing the benchmark scenarios examined seven ChatGPT false-positive predictions from S2 and S3. Two cases were classified as potential positive findings under a broader interpretation, two as requirements-relevant issues with a category or issue-boundary mismatch, and three as findings not considered genuine requirements gaps. The audit was exploratory and did not modify the original matching decisions or metrics. Individual audit classifications are not included; the available audit evidence is reported at the aggregate level.

## Retrospective Expert Assessment

Two expert reviewers assessed the proposed benchmark annotations after the initial LLM executions. The de-identified assessment records are shared with permission.

| Criterion | Paired ratings | Identical ratings | Agreement | Cohen's kappa |
|---|---:|---:|---:|---:|
| Gap validity | 40 | 22 | 55.0% | 0.050 |
| Category fit | 37 | 22 | 59.5% | 0.204 |

Agreement is measured using exact percentage agreement and unweighted Cohen's kappa. Missing ratings are excluded separately for each criterion. Uncertain is treated as a recorded response. The other four gap-level criteria contain ratings from only one reviewer and are reported descriptively.

The assessment provides partial evidence about the validity and interpretation of the reference annotations. It does not establish independent confirmation of the complete gold standard or the reliability of the original prediction scoring.

## Sensitivity Analysis

Eighteen of the 40 proposed gaps received Yes ratings from both reviewers on both validity and category fit.

| Model | Complete benchmark recall | Jointly accepted subset recall |
|---|---:|---:|
| ChatGPT (GPT-5.4) | 42.5% (17/40) | 66.7% (12/18) |
| Claude Sonnet 5.5 | 57.5% (23/40) | 72.2% (13/18) |
| Gemini 3.1 Pro | 37.5% (15/40) | 66.7% (12/18) |

The sensitivity analysis retains the original strict matching decisions. It does not replace the original 40-gap reference set. The subset differs in category composition from the full benchmark and was accepted on two criteria only. Precision and F1 are not recalculated for this subset because predictions matching gaps outside it are not automatically false positives.

## Reproducing the Results

The Python script requires Python 3.9 or newer and uses only the standard library. No API keys, model access, or additional LLM executions are required.

From the package root:

```bash
python 06_Cross_Model_Analysis/reproduce_results.py
```

The script writes 14 derived CSVs to `reproduced_results/`. A different output directory can be specified with `--output PATH`. Source directories and the package root cannot be used as output destinations.

For reproduction with an integrity check:

```bash
python 06_Cross_Model_Analysis/reproduce_results.py --verify
```

This option verifies the SHA-256 checksums of the 180 distributed model files and compares the 14 regenerated CSVs with the distributed analytical CSVs. The manifest also retains the original source checksums. Ten Claude and Gemini scenario-level metrics Word documents differ from their original source versions, but their numerical tables are unchanged. See [PACKAGE_NOTES.md](PACKAGE_NOTES.md) for provenance.

The script recalculates pooled and scenario-level detection metrics, category-level metrics, evidence-grounding quality, gold-gap recovery, expert agreement, joint acceptance, rating distributions, and subset recall. It also reproduces the list of seven audit candidates from the original scoring records. The reported aggregate audit classifications are not recalculated from expert submissions because individual audit labels are not included.

The expert analysis uses `05_Retrospective_Expert_Assessment/expert_ratings_comparison.csv` as its structured input. The original gold-standard annotations, prediction logs, and normalization/scoring records are not modified by the script. Computations are conditional on the recorded human assessments; they do not independently establish the correctness of these assessments or reproduce the original LLM behavior.

## Data Provenance and Scope Limitations

The archived prompt files preserve the recorded scenario-specific prompts. Some archived seeded Word documents also contain gold-standard annotations or recorded evaluation metrics. The archive alone does not establish the full historical input context, including whether any additional attachments were submitted during model execution. The possibility of exposure to supplementary annotations cannot be excluded from these records alone. Further details are documented in [PACKAGE_NOTES.md](PACKAGE_NOTES.md).

The benchmark uses controlled, researcher-defined scenarios. The results are not definitive estimates of industrial performance. The retrospective expert review has limited agreement and incomplete coverage of several assessment criteria. Independent prediction-scoring reliability and repeated-run model stability remain unestablished.
