# ISO/IEC 42001 and NIST AI RMF 1.0 Crosswalk

## Files and Canonical References

- **Excel Workbook (3 sheets):** [data/xlsx/iso-42001-nist-ai-rmf-crosswalk.xlsx](../data/xlsx/iso-42001-nist-ai-rmf-crosswalk.xlsx)
- **CSV Dataset (72 NIST AI RMF subcategories mapped to ISO/IEC 42001, 11 columns):** [data/csv/iso-42001-nist-ai-rmf-crosswalk.csv](../data/csv/iso-42001-nist-ai-rmf-crosswalk.csv)
- **Canonical Buyer Guide:** [ISO/IEC 42001 and NIST AI RMF Crosswalk](https://sprinklenet.com/iso-42001-nist-ai-rmf-crosswalk/)
- **Related Hold the Controls Briefing:** [ISO 42001, Microsoft 365 Copilot, and Enterprise AI Readiness](https://newsletter.sprinklenet.com/p/iso-42001-copilot-erp-enterprise-ai-readiness)

## Purpose and Intended Audience

This workbook maps all 72 subcategories of the NIST Artificial Intelligence Risk Management Framework (`NIST AI 100-1`, AI RMF 1.0) across the `GOVERN`, `MAP`, `MEASURE`, and `MANAGE` functions to corresponding clauses and Annex B controls in `ISO/IEC 42001:2023` (using FDIS numbering per the crosswalk listed on the NIST AI Resource Center). It pairs the complete 72-row gap-assessment matrix with an 18-step ISO/IEC 42001 clause-order implementation checklist so organizations can build one unified AI management system rather than maintaining separate audit programs.

It is designed for Chief Information Security Officers, Chief AI Officers, Governance Risk and Compliance (GRC) Managers, Internal Auditors, and Certification Readiness Teams preparing for ISO/IEC 42001 audits while demonstrating alignment with NIST AI RMF 1.0.

## Workbook Structure (XLSX Tabs)

The Excel workbook contains three sheets:

1. **Checklist:** Sequences 18 practical implementation steps (`Step 1` through `Step 18`) in ISO/IEC 42001 clause order, from setting management system scope (Clauses 4.1 through 4.4) and publishing leadership-signed AI policy (Clause 5.2) through risk assessment, impact assessment, resource documentation, lifecycle controls, data governance, supplier management, internal audits (Clause 9.2), management reviews (Clause 9.3), and continual improvement (Clause 10). Each step cross-references the exact ISO/IEC 42001 clauses and NIST AI RMF 1.0 subcategories it satisfies.
2. **Crosswalk and Gap Assessment:** Contains all 72 NIST AI RMF 1.0 subcategories (`GOVERN 1.1` through `MANAGE 4.3`) mapped to ISO/IEC 42001 clauses, category-level evidence prompts, and four working gap-assessment fields (`Status`, `Owner`, `Gap or Action`, and `Target Date`).
3. **Sources and Notes:** Lists 7 authoritative references with URLs (including ISO/IEC 42001:2023, NIST AI 100-1, the NIST AIRC Crosswalk PDF, NIST SP 2400-101 SI RMF 2.0 Initial Public Draft, and GSA Class Deviation RGO-2026-01) plus 8 methodology and disclaimer notes explaining FDIS clause numbering and crosswalk scope.

## Column Reference

The CSV file mirrors the `Crosswalk and Gap Assessment` sheet across 11 columns:

| Column | Description |
| --- | --- |
| `AI RMF 1.0 Function` | High-level NIST function (`GOVERN`, `MAP`, `MEASURE`, or `MANAGE`). |
| `Category` | NIST AI RMF 1.0 category identifier (such as `GOVERN 1` or `MANAGE 4`). |
| `Category Focus` | Plain-language summary of the category's operational domain. |
| `Subcategory` | Specific NIST AI RMF 1.0 subcategory identifier (`GOVERN 1.1` through `MANAGE 4.3`). |
| `Outcome (Sprinklenet summary; the NIST text governs)` | Concise summary of the desired governance or risk outcome; always confirm exact wording against official NIST AI 100-1 text. |
| `ISO/IEC 42001 References (FDIS numbering, per the crosswalk listed on NIST AIRC)` | Mapped ISO/IEC 42001 management system clauses and Annex B controls. |
| `Evidence to Look For (category level, repeated on each subcategory row)` | Audit artifacts typically examined for the parent category, such as policies, legal registers, risk assessments, monitoring plans, and incident logs. |
| `Status` | Assessment state recorded by the GRC team. |
| `Owner` | Named functional owner accountable for the control. |
| `Gap or Action` | Specific remediation work required to close audit gaps. |
| `Target Date` | Scheduled completion date for closing the action. |

## Usage Workflow

1. **Sequence implementation via the 18-step checklist:** Start on the `Checklist` sheet to establish management system scope, leadership policy, roles, risk criteria, and documented information controls in ISO/IEC 42001 clause order.
2. **Conduct a baseline gap assessment across all 72 subcategories:** Use `Crosswalk and Gap Assessment` (or ingest the CSV into your GRC platform) to map existing security, privacy, model risk, and vendor-management artifacts to each NIST subcategory and ISO clause.
3. **Reuse single evidence artifacts across both frameworks:** Record one authoritative evidence repository path per category so certification auditors and federal or enterprise risk examiners review the same controlled record.
4. **Plan forward compatibility with SI RMF 2.0:** Pair this crosswalk with the [NIST SI RMF 2.0 IPD Comment Worksheet](sprinklenet-si-rmf-2-0-ipd-comment-worksheet.md) to evaluate how existing 1.0 subcategories carry forward into NIST SP 2400-101.

## Related Toolkits

- [NIST SI RMF 2.0 IPD Comment Worksheet](sprinklenet-si-rmf-2-0-ipd-comment-worksheet.md)
- [AI Governance Board Charter Template](ai-governance-board-charter-template.md)
- [Microsoft 365 Copilot Readiness Checklist](microsoft-365-copilot-readiness-checklist.md)
- [Repository Index](../README.md)
