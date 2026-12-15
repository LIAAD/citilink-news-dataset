# CitiLink-News: A Dataset for Newsworthiness Modelling and News Generation

CitiLink-News extends [CitiLink-Minutes](https://github.com/INESCTEC/citilink-dataset) with resources for assessing the newsworthiness of topics discussed in Portuguese municipal council meetings and studying the generation of local news drafts. Its unit of analysis is a **discussion-subject segment**, not an entire meeting document.

![CitiLink-News dataset overview: annotated segments, newsworthiness modelling, and news draft generation](assets/citilink-news-overview.png)

*Figure 1. CitiLink-News coverage in the final dataset edition: human newsworthiness annotations and synthetic news references for the full source corpus.*

> **Repository scope:** This public repository contains documentation and a small set of illustrative records. It does **not** contain the complete dataset. The resource is being prepared for institutional distribution and preservation; access and licensing for the full data must be confirmed before release.

## Dataset overview

CitiLink-News contains two complementary components. The figures below describe the **complete-dataset specification**. The components differ in annotation coverage: newsworthiness labels are available for a subset of segments, whereas the generation layer is designed to cover the full CitiLink-Minutes source corpus. These figures describe the complete dataset rather than the six illustrative records distributed in this GitHub repository.

| Component | Full-release records | Source meeting minutes | Target |
| --- | ---: | ---: | --- |
| Newsworthiness | **1,207** segments with a final human binary annotation | **53** | Binary newsworthiness, seven ordinal news values, and a Public Interest Index (IIP) |
| News generation | **2,885** segment–synthetic reference pairs | **120** | Structured local news drafts |

The newsworthiness sample includes original Portuguese source excerpts and numeric labels. The generation sample includes Portuguese source excerpts and synthetic news references. **The complete generation dataset is defined as 2,885 source–reference pairs covering all 120 municipal meeting minutes. All 2,885 news references in the final dataset are generated using Google Gemini 2.5 Pro**, under source-constrained instructions and a consistent structured output schema. Each source segment is associated with exactly one synthetic news reference.

The original experimental snapshot comprised 2,769 segment–reference pairs from 116 meeting minutes. The complete dataset extends source coverage to 120 minutes and 2,885 segments. These corpus versions are distinguished for reproducibility; the expanded corpus must not be interpreted as the experimental dataset used in the original reported evaluation.

The GitHub repository remains a **sample and documentation release**. The complete dataset and its final per-record provenance will be distributed only through the institutional channel after release validation. Synthetic references are model-generated research resources, **not journalist-verified gold-standard articles**.

## Repository structure

```text
citilink-news-dataset/
├── README.md
├── DATA_AVAILABILITY.md
├── .gitignore
├── assets/
│   └── citilink-news-overview.png
├── docs/
│   ├── citilink_news_annotation_guidelines_v1.0_English.pdf
│   ├── ANNOTATION.md
│   ├── DATASET_CARD.md
│   ├── DATA_DICTIONARY.md
│   └── REPRODUCIBILITY.md
├── sample_data/
│   ├── newsworthiness_sample.jsonl
│   └── generation_sample.jsonl
└── scripts/
    └── validate_samples.py
```

## Newsworthiness annotations

The newsworthiness component contains **1,207 segments with final binary labels** drawn from **53 municipal meeting minutes**. The binary label is a human assessment made independently from the ordinal scores:

- `0` — non-newsworthy;
- `1` — newsworthy.

Seven *news values* are assessed on a **1–5 ordinal scale** (higher values indicate greater strength of the property):

| News value | JSON field | Weight in IIP |
| --- | --- | ---: |
| Relevance | `relevancia` | 30% |
| Proximity | `proximidade` | 20% |
| Novelty | `novidade` | 15% |
| Timeliness | `atualidade` | 10% |
| Continuity | `continuidade` | 10% |
| Prominence | `notoriedade` | 10% |
| Negativity | `negatividade` | 5% |

The **Public Interest Index (IIP)** aggregates the scores after normalising each available 1–5 score to `[0, 1]` as `(score − 1) / 4`, then applying the stated weights. A complete seven-value profile yields an index in `[0, 1]`. **The binary annotation is not computed by thresholding IIP.** The completeness of the ordinal annotations may differ from that of the binary labels; the published sample records have all seven values.

See the [annotation methodology](docs/ANNOTATION.md) and [full English guidelines](docs/citilink_news_annotation_guidelines_v1.0_English.pdf).

## News generation references

The final generation component comprises **2,885 source-segment–reference pairs from 120 municipal meeting minutes**, corresponding to **all 2,885 segments in the final CitiLink-Minutes source corpus**. **Every news reference in the final edition is generated with Google Gemini 2.5 Pro.** The generation follows source-grounded instructions that require neutral, factual news drafts and prohibit introducing unsupported details. Each output follows a five-field news format:

| Field | Role | Required content |
| --- | --- | --- |
| `antetitulo` | Optional short topic line | May be an empty string |
| `titulo` | Informative headline | Non-empty string |
| `superlead` | Optional additional context | May be an empty string |
| `lead` | Main factual lead | Non-empty string |
| `corpo` | News body | Non-empty string |

The initial research experiments used a snapshot of 2,769 references from 116 minutes. The final corpus edition covers an additional 116 segments, giving 2,885 aligned pairs from 120 minutes. Dataset version information, the generation model identifier, the source `segment_id`, and prompt provenance support traceability. The expanded references are a corpus extension and do not retroactively alter the training or evaluation results reported for the experimental snapshot.

These texts are **synthetic research references**. They may contain omissions or unsupported claims and should be compared against their corresponding source segments before any editorial use. No claim is made that every reference has been independently fact-checked by a journalist.

## Sample data

This repository provides **three illustrative examples per component**, using the same `segment_id` values in both files where records correspond. The existing public examples are preserved.

- [`sample_data/newsworthiness_sample.jsonl`](sample_data/newsworthiness_sample.jsonl)
- [`sample_data/generation_sample.jsonl`](sample_data/generation_sample.jsonl)

Both files use **JSON Lines**: one UTF-8 JSON object per line. Text and generated news content are in European Portuguese. Field names follow the published data format and are not translated, to preserve machine readability and compatibility.

### Newsworthiness record

```json
{
  "segment_id": "Alandroal_cm_001_2024-01-03_json_0001_2313_3835",
  "minute_id": "Alandroal_cm_001_2024-01-03.json",
  "municipality": "Alandroal",
  "begin": 2313,
  "end": 3835,
  "text": "[Portuguese discussion-subject excerpt]",
  "theme": "[Portuguese discussion subject]",
  "news_values": {
    "relevancia": 5,
    "proximidade": 4,
    "novidade": 4,
    "atualidade": 1,
    "continuidade": 5,
    "notoriedade": 5,
    "negatividade": 1
  },
  "iip": 0.7625,
  "binary_label": 1
}
```

### Generation record

```json
{
  "segment_id": "Alandroal_cm_001_2024-01-03_json_0001_2313_3835",
  "minute_id": "Alandroal_cm_001_2024-01-03.json",
  "municipality": "Alandroal",
  "date": "2024-01-03",
  "begin": 2313,
  "end": 3835,
  "text": "[Portuguese discussion-subject excerpt]",
  "theme": "[Portuguese discussion subject]",
  "reference_news": {
    "antetitulo": "[optional topic line]",
    "titulo": "[headline]",
    "superlead": "[optional contextual summary]",
    "lead": "[main factual lead]",
    "corpo": "[news body]"
  }
}
```

These JSON blocks document the **structure**, not verbatim dataset entries. The actual sample values are in the linked JSONL files. For fields, types and constraints, see the [data dictionary](docs/DATA_DICTIONARY.md).

Run the sample validation script with Python 3 (no additional dependencies):

```bash
python scripts/validate_samples.py
```

## Identifiers, dates, and alignment

- `segment_id` uniquely identifies a discussion-subject segment within the source segmentation; it is the join key across task-specific records.
- `minute_id` identifies the original meeting-minutes document.
- `municipality` identifies the source municipality.
- `date`, when present, is a meeting date in **ISO 8601** format (`YYYY-MM-DD`), **not necessarily the date of the events narrated in the segment**.
- `begin` and `end` are source-span offsets recorded by the upstream segmentation; avoid recalculating them after redacting or modifying sample text.
- Some source identifiers contain an embedded date and an extension such as `.json`. Treat identifiers as opaque strings when joining datasets.

The tasks have different record coverage. Do not assume a segment with a newsworthiness label necessarily has a synthetic reference, or vice versa, without verifying the actual identifiers.

## Data partitioning and reproducibility

The original experimental components were partitioned for their respective learning tasks, with **meeting-level partitioning for newsworthiness assessment** and **segment-level partitioning for news generation**. The complete 2,885-pair generation corpus does not automatically inherit the historical train/validation/test assignment used with the 2,769-pair snapshot. The public sample files do not reproduce the training, validation and test partitions. Dataset-specific split manifests, run configurations, and full model evaluation should be obtained from the corresponding experiment release rather than inferred from the samples.

For details on dataset versions, preprocessing, source-text handling, and publication boundaries, see [Reproducibility](docs/REPRODUCIBILITY.md).

## Source dataset

CitiLink-News is derived from **CitiLink-Minutes**, which provides the meeting documents and discussion-subject segmentation:

- [CitiLink-Minutes GitHub repository](https://github.com/INESCTEC/citilink-dataset)
- [CitiLink-Minutes RDM record](https://doi.org/10.25747/7KG6-1K22)
- [CitiLink-Minutes annotation guidelines](https://github.com/INESCTEC/citilink-dataset/blob/master/docs/citilink_annotation_guidelines.pdf)

## Availability, access, and licensing

**Only illustrative, reviewed sample records are shared on this GitHub repository.** The complete dataset is intended for institutional hosting and long-term preservation through the **INESC TEC Research Data Repository (RDM)**, subject to scientific, legal, and data-governance review. A definitive RDM DOI and access conditions will be added when confirmed.

The source CitiLink-Minutes resource has its own licence and redistribution conditions. In particular, its repository identifies **CC BY-NC-ND 4.0** for the underlying resource; do not assume that this repository grants a new unrestricted licence to derivative data. **No licence is asserted here for the unreleased complete CitiLink-News dataset.** See [Data availability](DATA_AVAILABILITY.md).

## Ethics and limitations

- Source segments are excerpts of municipal meeting minutes and may refer to people, organisations, public decisions and events. Public availability of the source does not remove privacy or data-protection obligations.
- Public sample records have been curated, including neutral placeholders for certain personal identifiers, while preserving the original field structure.
- Newsworthiness assessments are context-dependent judgements; ordinal dimensions and the final binary decision are distinct annotation outputs.
- Automatically generated reference news texts may contain factual errors. Editorial review and verification remain necessary.
- Corpus coverage is limited to the collected municipal meeting minutes; results should not be assumed to generalise to every municipality, time period or kind of news.
- Input-length limits may truncate long segments in some downstream models; model evaluations should specify tokenisation and truncation policies.

## Citation

The definitive CitiLink-News citation will be provided with the institutional dataset release. Until then, cite this repository with its access date and acknowledge the CitiLink-Minutes source dataset. For CitiLink-Minutes bibliographic metadata, consult its [official repository](https://github.com/INESCTEC/citilink-dataset) and [DOI](https://doi.org/10.25747/7KG6-1K22).

## Project and acknowledgements

CitiLink-News was developed in the context of **CitiLink — Enhancing Municipal Transparency and Citizen Engagement through AI: From Unstructured to Structured Data**, with contributions from **INESC TEC**, the **University of Beira Interior**, and the **University of Porto**. The dataset was also developed as part of the Master's dissertation of **Tassia da Silva de Carvalho**, supervised by **Ricardo Campos** and co-supervised by **Purificação Silvano**.

The annotation guidelines acknowledge contributions from **Purificação Silvano, Sara Nerea, Raquel Sequeira, Inês Cantante, Rute Rebouças, and Ricardo Campos**.

- [CitiLink project](https://citilink.inesctec.pt/)
- [GenLocalNews demonstration](https://genlocalnews.inesctec.pt/)

## Contact

For dataset publication and CitiLink-related enquiries: **citilink@inesctec.pt**.
