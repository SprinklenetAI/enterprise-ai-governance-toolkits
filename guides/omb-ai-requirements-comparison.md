# OMB AI Requirements and GSAR 552.239-7001 Comparison

## Files and Canonical References

- **Excel Workbook (2 sheets):** [data/xlsx/omb-ai-requirements-comparison.xlsx](../data/xlsx/omb-ai-requirements-comparison.xlsx)
- **CSV Dataset (10 legal and operational dimensions across 4 mandates, 5 columns):** [data/csv/omb-ai-requirements-comparison.csv](../data/csv/omb-ai-requirements-comparison.csv)
- **Canonical Buyer Guide:** [Federal AI Mandate Implementation Guide](https://sprinklenet.com/federal-ai-mandate-implementation-guide/)
- **Related Hold the Controls Briefing:** [Federal AI Inside Your ATO Boundary, GSA MAS, and CUI RAG](https://newsletter.sprinklenet.com/p/federal-ai-inside-ato-boundary-gsa-mas-cui-rag)

## Purpose and Intended Audience

This matrix compares the four core federal AI governance and procurement authorities side by side: `OMB Memorandum M-25-21` (agency AI use, replacing `M-24-10`), `OMB Memorandum M-25-22` (agency AI acquisition, replacing `M-24-18`), `OMB Memorandum M-26-04` (Unbiased AI Principles for LLM procurements under Executive Order 14319), and `GSAR 552.239-7001` (GSA Class Deviation `RGO-2026-01`, September 2026). It distills who each mandate covers, what triggers it, what is excluded, and what each requires for data ownership, documentation, testing, portability, and contract remedies.

It is designed for Federal Contracting Officers, Chief AI Officers, Agency General Counsel, Program Managers, and Federal Systems Integrators reconciling overlapping policy memos and contract clauses across a single acquisition or compliance program.

## Workbook Structure (XLSX Tabs)

The Excel workbook contains two sheets:

1. **Comparison:** Evaluates `OMB M-25-21`, `OMB M-25-22`, `OMB M-26-04`, and `GSAR 552.239-7001` across 10 standardized requirement dimensions (rows 5 through 14): Issued and Purpose, Who It Applies To, What Triggers It, What Is Excluded, Data and Intellectual Property, Documentation, Testing and Oversight, Change and Portability, Remedies, and Status. Last verified December 13, 2026.
2. **Sources:** Indexes 9 primary government source documents with direct URLs and coverage notes, including OMB Memoranda `M-25-21`, `M-25-22`, and `M-26-04`, Executive Order 14319, and GSA Class Deviation `RGO-2026-01`.

## Column Reference

The CSV file mirrors the `Comparison` sheet with 10 data rows and 5 columns:

| Column | Description |
| --- | --- |
| `Requirement` | Legal, operational, or contractual dimension compared across all four federal authorities. |
| `OMB M-25-21` | Agency use requirements effective April 3, 2025, covering CFO Act governance, high-impact determinations, minimum risk practices, and biennial compliance plans through 2036. |
| `OMB M-25-22` | Agency AI acquisition rules effective April 3, 2025 (applying to solicitations issued on or after September 30, 2025), covering zero-training terms, vendor testing disclosure, independent agency evaluation data, and lock-in/portability protections. |
| `OMB M-26-04` | LLM procurement directive effective December 11, 2025, implementing Executive Order 14319 Unbiased AI Principles, minimum vendor disclosures, user reporting processes, and termination-for-default materiality. |
| `GSAR 552.239-7001` | GSA class deviation contract clause (`RGO-2026-01`, September 2026) governing GSA solicitations, Schedules, orders, BPAs, and subcontractor flowdowns for LLM-enabled deliverables. |

## Usage Workflow

1. **Determine applicability at project kickoff:** Check rows 2 through 4 (`Who It Applies To`, `What Triggers It`, and `What Is Excluded`) to confirm which authorities apply to your program and whether National Security System exclusions, qualifying pilot exemptions, or incidental contractor-internal tool exclusions apply.
2. **Separate agency governance work from vendor contract terms:** Map `M-25-21` obligations to the CAIO and program office while translating `M-25-22`, `M-26-04`, and `GSAR 552.239-7001` rows (`Data and Intellectual Property`, `Documentation`, `Testing and Oversight`, `Change and Portability`, and `Remedies`) directly into solicitation Section C/H requirements and proposal evaluation factors.
3. **Cross-reference primary sources before solicitation release:** Verify the current status of each memorandum and GSA rulemaking updates via the URLs on the `Sources` tab, noting that the workbook paraphrases public federal guidance and is not legal advice.

## Related Toolkits

- [Federal AI Acquisition and ATO Readiness Workbook](federal-ai-acquisition-ato-readiness-workbook.md)
- [GSAR 552.239-7001 Flowdown Checklist](gsar-552-239-7001-flowdown-checklist.md)
- [Federal AI Use Case Inventory Template](federal-ai-use-case-inventory-template.md)
- [AI Governance Board Charter Template](ai-governance-board-charter-template.md)
- [Repository Index](../README.md)
