# Data availability and access

## Scope of this repository

This repository distributes English-language documentation and a **small, reviewed set of illustrative records**. The two public JSONL files contain three records each and are not the complete CitiLink-News resource.

## Complete-release coverage

| Component | Complete-release records | Meeting minutes | Distribution here |
| --- | ---: | ---: | --- |
| Newsworthiness | 1,207 final human binary-labelled segments | 53 | Three public examples only |
| News generation | 2,885 synthetic-reference pairs | 120 | Three public examples only |

The final generation edition covers all 2,885 source segments. **All 2,885 synthetic news references in this edition are generated with Gemini 2.5 Pro.** The human-annotated newsworthiness layer covers a subset. The earlier experiment dataset contained 2,769 pairs from 116 minutes; the full release extends coverage to 120 minutes and 2,885 pairs. This public repository distributes only illustrative samples, not the complete resource.

## Complete release

The full resource is intended for institutional distribution and preservation through the **INESC TEC Research Data Repository (RDM)**, following scientific, legal and data-governance review. Its public DOI, access procedure and definitive licensing terms have not been established in this repository. Do not infer access rights or licence permissions from the public sample files.

The institutional GitLab repository may be used for internal dataset management, subject to the project team's access policies; it should not be treated as a public download endpoint without confirmation.

## Derived data and provenance

CitiLink-News is derived from [CitiLink-Minutes](https://github.com/INESCTEC/citilink-dataset) ([DOI](https://doi.org/10.25747/7KG6-1K22)). The source dataset has independent licence and reuse conditions; its repository describes the underlying data as CC BY-NC-ND 4.0. Any further redistribution of derived textual segments should respect the applicable permissions and institutional review.

The final 2,885-pair news generation dataset uses **Gemini 2.5 Pro** for all synthetic references. The 2,769-pair experimental snapshot remains independently identifiable for reproducibility. Before institutional distribution, the final collection must be checked for 2,885 distinct aligned segment–reference pairs and model provenance consistent with this edition. Generation dates, prompt versions, and model metadata should be retained when available.

## Enquiries

For requests regarding the full dataset and publication status, contact **citilink@inesctec.pt**.
