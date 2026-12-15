# Annotation methodology

The human annotation framework is defined in [CitiLink-News Annotation Guidelines, Version 1.0 (March 2026)](citilink_news_annotation_guidelines_v1.0_English.pdf). The PDF is the normative description of the annotation criteria; this page is an overview.

## Unit of analysis

Each annotation refers to an individual **discussion-subject segment** previously identified in CitiLink-Minutes, not an entire municipal meeting document. Annotators read the whole segment and evaluate its news potential.

## Seven news values

The guidelines specify independent ordinal assessments (1 = low, 5 = high) for:

1. **Relevance** — importance for people and communities;
2. **Proximity** — geographic and cultural connection with the audience;
3. **Novelty** — newness or unexpectedness;
4. **Timeliness** — relation to the reporting time;
5. **Continuity** — continuing development of an issue;
6. **Prominence** — public visibility of actors and institutions;
7. **Negativity** — adverse or conflict-related characteristics.

The full manual includes dimension-specific rating descriptions and examples. The seven values are not interchangeable, and an overall newsworthiness judgement is not obtained by merely counting high values.

## Binary decision

The binary decision is **independently annotated**:

- `0`: non-newsworthy;
- `1`: newsworthy.

The independent binary judgement does not have to agree with any threshold on the seven-dimensional profile or on IIP.

## Public Interest Index (IIP)

For a complete seven-value profile, each score `s` is normalised as `(s - 1) / 4`. The normalised values are combined with fixed weights: relevance 0.30; proximity 0.20; novelty 0.15; timeliness 0.10; continuity 0.10; prominence 0.10; negativity 0.05. These weights sum to 1.0. The resulting score is bounded between 0 and 1.

IIP is an aggregated indicator of the seven values, **not** a substitute for the independent human binary label. When scores are missing, the particular release's missing-data policy must be checked before computing an index.

## Review and agreement

The manual instructs annotators to flag difficult cases for review and alignment. As annotation decisions involve interpretation, users should report inter-annotator agreement using the exact annotation subset and agreement method used in their experiment; no single agreement number is asserted in this public sample repository.

## Languages

The annotation guidelines and repository documentation are in **English**. Source segments, field identifiers, and synthetic reference articles remain in **Portuguese** as part of the underlying resource.
