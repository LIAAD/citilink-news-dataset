# Dataset versions and reproducibility

## Dataset coverage and experimental snapshots

The statistics in this repository distinguish the original experimental collection from the full dataset specification:

- **Newsworthiness:** 1,207 discussion segments with final human binary labels, from 53 municipal meeting minutes.
- **News generation (final edition):** 2,885 source–synthetic reference pairs, covering all 2,885 segments from 120 municipal meeting minutes. **All news references in this edition are generated using Gemini 2.5 Pro.**
- **Historical experiment snapshot:** 2,769 segment–reference pairs from 116 meeting minutes. This is the subset originally used in the news generation experiments and should be cited as such when reproducing those results.

These components were assembled for different purposes. They do not have the same annotation coverage. Public examples should not be used to infer overall class balance, evaluation metrics, or distribution of news-value annotations.

## Source corpus and final-edition construction

CitiLink-Minutes comprises 120 meeting minutes across six municipalities, with 2,885 discussion-subject segments in the final consolidated source corpus. Earlier exports and experimental subsets may differ in their collection coverage; the final dataset uses the consolidated set of source segment identifiers.

For the **final generation edition**, each of the 2,885 unique `segment_id` values must correspond to one Gemini 2.5 Pro news reference. The full-release verification checks unique identifiers, complete source coverage, non-empty required news fields, and source-to-reference alignment. Where available, retain the exact model identifier, generation date, prompt identifier/hash, source-text hash, and generation configuration. Model provenance must match the stated Gemini 2.5 Pro final edition before full-dataset publication.

The public JSONL files contain only illustrative samples and cannot establish completeness or model provenance for all 2,885 records. Preserve the 2,769-pair experimental snapshot independently: expanding the dataset does not change the corpus on which the original published experimental findings were obtained.

## Split strategy

For the experimental work, newsworthiness learning used **meeting-level** partitioning to reduce leakage between text from the same meeting. The generation work used **segment-level** partitioning. The public JSONL files are examples only and contain no official split assignments. Do not reconstruct study results by randomly splitting these six sample records.

## Alignment

The `segment_id` field is the principal link across components. Identifiers and original source text should be compared during joins; text can differ across data exports or privacy-edited sample copies. Keep `minute_id` and source offsets whenever possible. Do not infer that every binary-labelled segment has a synthetic reference without checking.

## Quality considerations

- Source content may be long and may be truncated by downstream model input limits. Document tokenizer, maximum sequence length, and truncation policy.
- Ordinal news-value annotations and binary newsworthiness labels are separate targets.
- Generated news articles are synthetic references and require factual verification for editorial use.
- Keep generation prompts, model IDs, generation settings, dates, and software versions with future experimental releases.
- Preserve the original experiment dataset versions when issuing an expanded corpus release.

## Quick validation

From the repository root:

```bash
python scripts/validate_samples.py
```

The validator checks the published JSONL examples for parsing, fields, identifier alignment, value ranges, and the IIP computation. It does not evaluate factual correctness of generated articles.
