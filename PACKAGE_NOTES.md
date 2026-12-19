# Data Provenance and Reproducibility Notes

## Preservation of Model Archives

The package includes 180 files originating from the three model archives. The enclosing model-directory names are standardized and original member filenames are retained. Of these files, 170 are byte-identical to the original source archives; ten scenario-level Word metrics documents differ from their original archived versions.

The `source_file_manifest.csv` file records each package path, source archive, original archive member path, the SHA-256 digest of the distributed file (`SHA256`), and the SHA-256 digest of the original source file (`Original_Source_SHA256`). The manifest covers the 180 model-archive-derived files, not the reconstructed record, reviewer extracts, documentation, or derived analyses.

### Metrics Document Provenance and Manifest Update

The ten affected files are `S1 metrics.docx` through `S5 metrics.docx` in the scenario directories of each of the Claude Sonnet 5.5 and Gemini 3.1 Pro model archives. The file versions distributed in Zenodo v2.0.0 (DOI: [10.5281/zenodo.24944750](https://doi.org/10.5281/zenodo.24944750)) had SHA-256 digests that differed from the original source digests recorded in that release. A direct comparison against the preserved original files confirmed that the numerical tables were unchanged. The text of the introductory paragraph differed by the removal of the phrase `; Run = 1`; internal Word document metadata and settings also differed.

The current manifest records the digests of the distributed file versions from the v2.0.0 archive while retaining all original source digests in a separate column. This permits verification of the released files without presenting the ten modified documents as byte-identical source originals. No raw model output, frozen prompt, benchmark annotation, manual scoring decision, or quantitative result was changed. The reproduction script uses CSV records, not the affected Word documents, for its quantitative calculations.

The original model outputs, frozen prompts, researcher-defined gold-standard annotations, and scoring decisions are preserved. The three model archives contain the same 40 gold-standard identifiers and annotations.

### Reconstructed ChatGPT S5 False-Negative Record

`01_ChatGPT_5.4/S5/false_negatives.csv` was reconstructed by subtracting the strict true-positive gold IDs from the eight S5 gold IDs. The resulting six IDs are the recorded missed gaps. The missed-gap explanation field is empty because a separate original explanation record is unavailable. This derived file is not one of the 180 original archived files and does not change the original scoring decisions or metrics.

## Archive Conventions and Documented Inconsistencies

### CSV Structure and Prediction Identifiers

ChatGPT S3 and S4 use space-separated CSV headings, including `TP/FP` in the normalization/scoring files. The reproduction script normalizes these headings in memory. The metrics CSVs for these two scenarios contain overall and grounding metrics rather than category breakdowns. Category-level metrics are recalculated from the prediction and matching logs.

Gemini raw outputs identify predictions using numeric strings such as `01`, whereas the corresponding prediction logs use identifiers such as `GAP-01`. These formats describe the same scenario-specific prediction records. The raw-output identifiers and gap categories correspond to the prediction log entries after accounting for the Gemini prefix convention. The reproduction script uses the prediction log identifiers to join the prediction and normalization/scoring records; it does not regenerate the normalized prediction logs from raw text.

### Replication Workbooks

The ChatGPT S2 directory contains both `S2_replication_package.xlsx` and `S2_replication_package_pkg_v2.xlsx`. Both original versions are retained. The reproduction procedure uses the original CSV records rather than either workbook. These CSV records are the source for the reported quantitative calculations.

### Recorded Prompts and Historical Input Context

Within each scenario, the archived system and user prompt files are byte-identical across the three models. The S3–S5 system-prompt files include the heading `Frozen system prompt`, unlike S1–S2. Some user-prompt files contain archival headings or quotation marks. These formatting conventions are preserved.

The archived seeded DOCX files for S1, S3, S4, and S5 contain gold-standard annotations. All three archived S5 seeded documents additionally contain recorded evaluation metrics. The ChatGPT and Claude S5 seeded documents show the same ChatGPT metrics (TP = 2, FP = 3, FN = 6); the Gemini S5 seeded document shows Gemini metrics (TP = 3, FP = 3, FN = 5). These embedded tables are not used in the quantitative reproduction procedure.

The archived S5 user prompts do not contain the recorded-metrics table. The archived documents and prompt files do not establish the complete historical input context, including whether supplementary documents were also submitted to the models. Accordingly, the absence of exposure to gold-standard annotations or post-run results cannot be established from the archive alone. The preservation of these files does not establish that the seeded DOCX documents were exact model inputs.

## Retrospective Expert Assessment Records

The review was requested after the initial LLM executions. The original assessment instructions, taxonomy, and blank evaluation form are included as research instruments under standardized filenames. Instructions contained in those instruments describe the requested expert-review procedure. They do not establish that every requested step was followed.

Reviewer A and Reviewer B are pseudonyms used to distinguish the two sets of judgments. The de-identified values-only workbooks contain submitted gap-level ratings, technical comments, and scenario-level assessments. Direct identifiers, personal metadata, review dates, and background information are omitted. The de-identified assessment records are shared with permission. The original completed submissions are not included.

The benchmark annotation columns in the extracts are drawn from the archived gold-standard CSVs. The impacted-artifacts field for S3_G004 was empty in Reviewer A's submitted workbook; the extracts display the corresponding original benchmark annotation. The submitted ratings and technical comments are preserved. Neither submitted workbook contains populated entries in the additional-issues table; this does not establish that there were no additional issues.

Both reviewers supplied validity ratings for all 40 gaps; 37 have comparable category-fit ratings. The four remaining gap-level criteria contain ratings from only one reviewer, with 36 recorded ratings per criterion. Missing ratings are preserved. One reviewer indicated prior exposure and referred to a similar survey, while the other did not provide prior-exposure information. The records do not establish the nature of that exposure, full blinding, or whether AI assistance was used.

The expert assessment provides partial evidence regarding benchmark validity and category interpretation. The original reference annotations remain unchanged for the primary evaluation. The 18-gap subset is defined by joint acceptance on validity and category fit only; three subset gaps were also marked as overlapping or duplicative by the reviewer who provided distinctness ratings. This subset is not a fully validated replacement gold standard. The expert assessment does not establish independent reliability of scoring the 123 LLM predictions.

## Post Hoc False-Positive Audit

The seven candidate predictions are extracted from the original ChatGPT S2 and S3 prediction and normalization/scoring records. The aggregate audit counts are the reported results of the expert audit, rather than a recalculation from individual expert classifications. The methodology description documents the reported procedure; it is not the original written audit protocol. Individual audit judgments and disagreement-resolution records are not included. No individual A/B/C audit label is assigned in the released candidate table. The audit did not change the original gold-standard annotations or scoring decisions.

## Computational Verification

The quantitative reproduction was checked against the archived overall detection and grounding metrics for all 15 model-scenario executions, accounting for their displayed rounding precision. Source-file checksums, prediction counts and raw-output identifiers/categories, gold-standard consistency, recorded false-negative lists, and expert rating extracts were also checked. The comparison of the v2.0.0 distributed files with their original archived versions identified the ten documented Word-document differences. The 40-row expert recall audit is derived from the recorded expert judgments and original strict true-positive matches.

The `--verify` option of the reproduction script checks the 180 distributed model-file SHA-256 digests recorded in the manifest and compares the 14 regenerated CSVs with the distributed derived CSVs. The original source digests are retained for provenance; verifying a distributed digest does not establish byte-for-byte identity with the original archive. The script reproduces the quantitative calculations conditional on the recorded human scoring and expert judgments. It does not independently validate the benchmark annotations, establish the correctness of the scoring, or rerun the LLMs.
