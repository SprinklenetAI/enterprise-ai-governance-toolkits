# Foundation Model Retirements Dataset (`model-retirements.json`)

## Files and Canonical References

- **JSON Dataset (91 models across 7 providers, verified `2026-12-14`):** [data/model-retirements.json](../data/model-retirements.json)
- **Canonical Web Tool:** [Model Continuity Check](https://sprinklenet.com/model-continuity-check/)
- **Related Hold the Controls Briefing:** [Hold the Controls Newsletter Archive](https://newsletter.sprinklenet.com/)

## Purpose and Intended Audience

`data/model-retirements.json` is a machine-readable catalog of 91 published foundation model deprecation and shutdown dates across seven major commercial APIs and cloud hosting platforms, verified on December 14, 2026, against primary vendor documentation. Enterprises and federal agencies use it in CI/CD checks, AI use-case inventories, and quarterly model-risk reviews to identify pinned model identifiers approaching retirement early enough to run known-answer regression benchmarks and security impact analyses before provider endpoints shut down.

It is designed for AI Platform Engineers, Chief AI Officers, Model Risk Management Teams (`SR 26-2` `C04`), Federal ISSOs (`NIST SP 800-53 CM-2` and `CP`), and Procurement Officers managing multi-LLM continuity plans.

## Dataset Coverage (Verified `2026-12-14`)

The dataset tracks **91 model records** with shutdown dates spanning **2026-02-19 through 2027-10-13** across seven providers and platforms:

| Provider | Platform | Model Count | Primary Documentation Source |
| --- | --- | ---: | --- |
| AWS | Amazon Bedrock | 25 | `docs.aws.amazon.com/bedrock/latest/userguide/model-lifecycle-legacy.html` |
| OpenAI | OpenAI API | 24 | `developers.openai.com/api/docs/deprecations` |
| Microsoft | Azure OpenAI | 12 | `learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule` and `retired-models` |
| Anthropic | Anthropic API | 10 | `platform.claude.com/docs/en/about-claude/model-deprecations` |
| Google Cloud | Vertex AI | 7 | `docs.cloud.google.com/gemini/platform/models/model-versions` |
| xAI | xAI API | 7 | `docs.grok.com/developers/migration/may-15-retirement` |
| Google | Gemini API | 6 | `aistudio.google.com/docs/deprecations` |

## JSON Schema Reference

The top-level JSON object contains two keys:

| Top-Level Key | Type | Description |
| --- | --- | --- |
| `verified` | `string` (`YYYY-MM-DD`) | Date on which all records were verified against official provider documentation (`"2026-12-14"`). |
| `models` | `array<object>` | Array of 91 model retirement objects. |

Each object inside `models` contains seven keys:

| Field | Type | Nullable | Description |
| --- | --- | --- | --- |
| `provider` | `string` | No | Vendor organization (`AWS`, `OpenAI`, `Microsoft`, `Anthropic`, `Google Cloud`, `xAI`, or `Google`). |
| `platform` | `string` | No | Hosting API or cloud service (`Amazon Bedrock`, `OpenAI API`, `Azure OpenAI`, `Anthropic API`, `Vertex AI`, `xAI API`, or `Gemini API`). |
| `model_id` | `string` | No | Exact API model identifier scheduled for deprecation or shutdown. |
| `shutdown_date` | `string` (`YYYY-MM-DD`) | No | Published retirement or shutdown date in ISO 8601 format. |
| `date_qualifier` | `string` | Yes | Provider timing note when present (13 records carry qualifiers such as `"at 12:00 PM PT"`, `"Not sooner than"`, `"or later"`, `"earliest possible dates"`, or `"Regional Standard retired 2026-03-31"`; 78 records are `null`). |
| `recommended_replacement` | `string` | Yes | Provider-recommended successor model identifier when published (59 records specify a successor; 32 records are `null` where no direct successor is listed). |
| `source_url` | `string` (HTTPS URL) | No | Official vendor deprecation notice URL backing the record. |

## Usage Workflow

1. **Cross-check your pinned production models programmatically:** Load `data/model-retirements.json` in a scheduled CI job or governance pipeline and join `model_id` (and `platform`) against your production model allowlist or AI use-case inventory.
2. **Alert 90 to 120 days ahead of `shutdown_date`:** Trigger a change-management ticket whenever a deployed model falls within your agency's or bank's migration window so teams have enough time to benchmark the `recommended_replacement` (or choose an alternate provider when `recommended_replacement` is `null`).
3. **Treat every migration as a controlled release:** Run your organization's known-answer evaluation set, prompt-injection tests, and security impact analysis before cutting traffic to a replacement model, matching `AG-08` in the [Agentic AI Audit Trail Control Matrix](agentic-ai-audit-trail-control-matrix.md), `C04` in the [GenAI Model Risk Management Checklist](sprinklenet-genai-model-risk-checklist.md), and `FA-16` through `FA-17` in the [Federal AI Acquisition and ATO Readiness Workbook](federal-ai-acquisition-ato-readiness-workbook.md).
4. **Verify live vendor dates before cutover:** Provider deprecation windows occasionally shift; follow each record's `source_url` or run the browser-based [Model Continuity Check](https://sprinklenet.com/model-continuity-check/) to confirm current provider notices before scheduling production maintenance.

## Related Toolkits

- [Agentic AI Audit Trail Control Matrix](agentic-ai-audit-trail-control-matrix.md)
- [GenAI Model Risk Management Checklist](sprinklenet-genai-model-risk-checklist.md)
- [Federal AI Acquisition and ATO Readiness Workbook](federal-ai-acquisition-ato-readiness-workbook.md)
- [RAG Inside Your ATO Boundary Control Checklist](rag-ato-control-checklist.md)
- [Repository Index](../README.md)
