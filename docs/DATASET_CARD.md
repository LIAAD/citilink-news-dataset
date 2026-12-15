# CitiLink-News — Dataset card

## Dataset summary

**CitiLink-News** is a research dataset derived from [CitiLink-Minutes](https://github.com/INESCTEC/citilink-dataset). It provides resources for two tasks: **newsworthiness modelling** of discussion-subject segments from Portuguese municipal council meeting minutes, and **generation of structured news drafts** from those segments.

## Languages and domain

- **Language of the underlying data:** Portuguese (European Portuguese).
- **Documentation language:** English.
- **Domain:** local government, municipal administration, journalistic newsworthiness and news drafting.
- **Unit of analysis:** discussion-subject segment.

## Tasks

**Newsworthiness:** binary human classification, prediction of seven ordinal news values, and estimation of a weighted Public Interest Index (IIP). The binary decision is not determined by thresholding the IIP.

**Generation:** producing a five-field news draft from a source segment, with synthetic references used for controlled experiments.

## Dataset sizes (complete-release coverage)

| Component | Size | Source coverage |
| --- | ---: | ---: |
| Newsworthiness | 1,207 human binary-labelled segments | 53 meeting minutes |
| Generation | 2,885 segment-reference pairs | 120 meeting minutes |

**The final generation edition contains 2,885 segment–reference pairs from all 120 minutes, and all 2,885 synthetic news references are generated using Google Gemini 2.5 Pro.** Each source segment has one associated synthetic reference. The earlier experimental collection contained 2,769 pairs from 116 minutes; it is retained as a version-specific research snapshot. This public GitHub repository contains illustrative records only, not the full corpus. The human-labelled newsworthiness component and the generation component have different annotation coverage.

## Provenance

Upstream: CitiLink-Minutes, including source documents and discussion-subject segmentation. Downstream: human newsworthiness annotation and Gemini 2.5 Pro synthetic news reference generation for the final 2,885-pair edition. Distinct task-specific experimental snapshots were used in the original research.

## Example schema and documentation

- [README and record examples](../README.md#sample-data)
- [Data dictionary](DATA_DICTIONARY.md)
- [Annotation manual (English)](citilink_news_annotation_guidelines_v1.0_English.pdf)
- [Reproducibility notes](REPRODUCIBILITY.md)

## Intended use

Research on newsworthiness assessment, ranking, local news draft generation, comparative NLP modelling and human-in-the-loop journalistic support.

## Out-of-scope use

Synthetic news references must not be presented as verified reporting. The dataset is not a substitute for editorial review, legal assessment, or factual verification. Its coverage does not establish representativeness of all municipalities or public decisions.

## Risks and limitations

Potential concerns include the presence of personal information in public records, subjective annotation judgements, bias in source coverage, and factual or stylistic limitations of synthetic news. Some models may truncate long segments. Model output should be interpreted in the light of these limitations.

## Access and licence

This repository contains only public examples and documentation. See [Data availability](../DATA_AVAILABILITY.md) for publication status, upstream licensing, and permissions. The full dataset does not have a new open licence granted by this repository.

## Maintenance and contact

CitiLink project, in collaboration with INESC TEC and academic partners. Contact: **citilink@inesctec.pt**.
