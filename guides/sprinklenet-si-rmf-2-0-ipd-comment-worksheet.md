# NIST SI RMF 2.0 Initial Public Draft Comment Worksheet

## Files and Canonical References

- **Excel Workbook (3 sheets):** [data/xlsx/sprinklenet-si-rmf-2-0-ipd-comment-worksheet.xlsx](../data/xlsx/sprinklenet-si-rmf-2-0-ipd-comment-worksheet.xlsx)
- **CSV Dataset (72 draft subcategories across 4 functions, 13 columns):** [data/csv/sprinklenet-si-rmf-2-0-ipd-comment-worksheet.csv](../data/csv/sprinklenet-si-rmf-2-0-ipd-comment-worksheet.csv)
- **Canonical Buyer Guide:** [NIST SI RMF 2.0 Initial Public Draft Summary](https://sprinklenet.com/si-rmf-2-0-draft-summary/)
- **Related Hold the Controls Briefing:** [Federal AI Inside Your ATO Boundary, GSA MAS, and CUI RAG](https://newsletter.sprinklenet.com/p/federal-ai-inside-ato-boundary-gsa-mas-cui-rag)

## Purpose and Intended Audience

This worksheet captures all 72 draft subcategories from the NIST Super Intelligence Risk Management Framework (`NIST SP 2400-101`, SI RMF 2.0 Initial Public Draft, published December 9, 2026) across the `GOVERN`, `MAP`, `MEASURE`, and `MANAGE` functions. It helps organizations compare the draft outcomes against their existing AI RMF 1.0 crosswalks, evaluate new operating evidence expectations (including tracking human overrides under `MEASURE 3.3` and mapping the expanded trustworthiness characteristics in Sections 3.7 and 3.8), and draft structured public comments ahead of NIST's Monday, February 8, 2027 public comment deadline.

It is designed for Chief AI Officers, AI Risk and Compliance Officers, Standards Policy Teams, Federal Agency Governance Leads, and Enterprise Security Architects evaluating backwards compatibility with AI RMF 1.0 and preparing formal comments to NIST.

## Workbook Structure (XLSX Tabs)

The Excel workbook contains three sheets:

1. **Subcategories:** Lists all 72 draft subcategories (`GOVERN 1.1` through `MANAGE 4.3`, rows 2 through 73) with draft category titles, subcategory titles, draft outcome text, source draft table references (`Table 2` through `Table 5`), and six working columns for program applicability, current evidence, AI RMF 1.0 crosswalk linkage, comment classification, proposed text edits, and supporting rationale.
2. **Comment Checklist:** Sequences a nine-step review and submission process (`Step 1` through `Step 9`), covering reading the draft and Notes for Reviewers, mapping AI RMF 1.0 crosswalks, reviewing reworded subcategories touching operating evidence (`GOVERN 3`, `MEASURE 2.11`, `MEASURE 2.12`, `MEASURE 3.3`, and `MANAGE 1.1`), aligning the seven AI RMF 1.0 trustworthiness characteristics with the eight draft characteristics, confirming human-override telemetry, documenting editorial gaps (such as `MANAGE 1.4` lacking a short title), stripping sensitive or personal details before public submission, and sending comments to `SIframework@nist.gov` by February 8, 2027.
3. **Sources and Notes:** Indexes 5 authoritative documents with URLs (`NIST SP 2400-101` Initial Public Draft, the December 9, 2026 NIST announcement, the NIST AI RMF portal, `NIST AI 100-1`, and Executive Order 14434 at `91 FR 63129`) plus 3 metadata and handling rows (`Prepared by`, `Last verified`, and `Text handling`).

## Column Reference

The CSV file mirrors the `Subcategories` sheet across 13 columns:

| Column | Description |
| --- | --- |
| `Function` | NIST RMF function (`GOVERN`, `MAP`, `MEASURE`, or `MANAGE`). |
| `Category ID` | Draft category identifier (`GOVERN 1` through `MANAGE 4`). |
| `Category Title (Draft)` | Category title as published in the December 9, 2026 Initial Public Draft. |
| `Subcategory ID` | Draft subcategory identifier (`GOVERN 1.1` through `MANAGE 4.3`). |
| `Subcategory Title (Draft)` | Short draft title assigned to the subcategory in `NIST SP 2400-101`. |
| `Draft Outcome Text` | Draft outcome language from `NIST SP 2400-101` Tables 2 through 5. |
| `Draft Table` | Source table reference inside the draft publication (`Table 2`, `Table 3`, `Table 4`, or `Table 5`). |
| `Applies to Our Program (Yes or No)` | Applicability flag indicating whether the subcategory affects your organization's AI systems. |
| `Current Control or Evidence` | Existing policy, telemetry, or audit artifact satisfying the draft outcome today. |
| `AI RMF 1.0 Crosswalk Reference` | Reference linking the row back to your organization's existing AI RMF 1.0 or ISO/IEC 42001 crosswalk entry. |
| `Comment Type (Editorial, Technical, or General)` | Classification required for structured NIST public comments. |
| `Proposed Change` | Specific suggested wording edit or structural revision for NIST reviewers. |
| `Rationale` | Operational, technical, or compliance justification explaining why the proposed change improves the framework. |

## Usage Workflow

1. **Map your existing AI RMF 1.0 program first:** Link every row in `AI RMF 1.0 Crosswalk Reference` to your baseline controls in the [ISO/IEC 42001 and NIST AI RMF Crosswalk](iso-42001-nist-ai-rmf-crosswalk.md) to verify backwards compatibility.
2. **Audit operating-evidence changes:** Examine the reworded subcategories flagged in Step 3 through Step 5 of the `Comment Checklist` sheet, confirming whether your runtime control plane logs and measures human overrides of AI outputs (`MEASURE 3.3`) and handles accuracy and systematic error tracking (Section 3.8).
3. **Draft actionable, public-safe comments:** Populate `Comment Type`, `Proposed Change`, and `Rationale` only for items with concrete improvements, remove all personal or confidential organizational details because NIST publishes public comments, and submit to `SIframework@nist.gov` with subject line `"Public Comment on SI RMF 2.0 IPD"` before Monday, February 8, 2027.

## Related Toolkits

- [ISO/IEC 42001 and NIST AI RMF Crosswalk](iso-42001-nist-ai-rmf-crosswalk.md)
- [Federal AI Acquisition and ATO Readiness Workbook](federal-ai-acquisition-ato-readiness-workbook.md)
- [Agentic AI Audit Trail Control Matrix](agentic-ai-audit-trail-control-matrix.md)
- [Repository Index](../README.md)
