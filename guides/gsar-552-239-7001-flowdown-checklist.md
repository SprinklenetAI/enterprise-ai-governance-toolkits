# GSAR 552.239-7001 Prime-to-Subcontractor Flowdown Checklist

## Files and Canonical References

- **Excel Workbook (1 structured checklist sheet):** [data/xlsx/gsar-552-239-7001-flowdown-checklist.xlsx](../data/xlsx/gsar-552-239-7001-flowdown-checklist.xlsx)
- **CSV Dataset (24 flowdown confirmation items plus source citation, 8 columns):** [data/csv/gsar-552-239-7001-flowdown-checklist.csv](../data/csv/gsar-552-239-7001-flowdown-checklist.csv)
- **Canonical Buyer Guide:** [GSAR 552.239-7001: GSA LLM Clause Guide](https://sprinklenet.com/gsa-llm-clause-552-239-7001/)
- **Related Hold the Controls Briefing:** [Federal AI Inside Your ATO Boundary, GSA MAS, and CUI RAG](https://newsletter.sprinklenet.com/p/federal-ai-inside-ato-boundary-gsa-mas-cui-rag)

## Purpose and Intended Audience

This checklist operationalizes prime-to-subcontractor compliance under `GSAR 552.239-7001` (GSAR Deviation, September 2026), issued by GSA Class Deviation `RGO-2026-01` under `GSAR 539.71`. Across 24 numbered confirmation items, it walks prime contractors and government reviewers through applicability checks, exception verification, subcontractor role scoping across NIST AI RMF lifecycle tasks, open-weight model due diligence, Government Data use restrictions, human access limits, processing audit records, FedRAMP boundary adherence, foreign-government modification disclosures, incident notice, machine-readable data export, model-change notifications, automated benchmark testing support, and contract-end deletion verification.

It is designed for Federal Prime Contractors, Contracts Managers, Subcontract Administrators, Contracting Officers, Legal Counsel, and Security Architects executing GSA Schedule orders, BPAs, or Contractor Team Arrangements (CTAs) involving large language models or agentic systems.

## Workbook Structure (XLSX Tabs)

The Excel workbook contains one dedicated operational sheet:

1. **Flowdown Checklist:** Lists all 24 prime confirmation items (`Item 1` through `Item 24`, rows 5 through 28) mapped to exact paragraph citations of `GSAR 552.239-7001` and `GSAR 539.71(a)`, along with timing triggers, owner assignments, open/closed status tracking, and working notes. Row 2 records the primary GSA Class Deviation `RGO-2026-01` source link on `acquisition.gov`.

## Column Reference

The CSV file and the `Flowdown Checklist` sheet share 8 columns (note that the CSV appends a blank separator row and a final source-citation row after Item 24):

| Column | Description |
| --- | --- |
| `Item` | Sequential checklist number (`1` through `24`). |
| `Clause Paragraph` | Exact clause subsection citation under `GSAR 552.239-7001` (paragraphs `(a)` through `(j)`) and `GSAR 539.71(a)`. |
| `What the Prime Confirms` | Specific contractual, technical, governance, or notification obligation that the prime contractor must verify before award, during performance, or at contract closeout. |
| Column 4 (Evidence Artifacts) | Concrete proof to collect from each subcontractor, such as executed flowdown exhibits, data-flow diagrams, model and system cards, FedRAMP or SOC 2 packages, audit trail APIs, incident response plans, or written deletion certificates. |
| `When (Clause Deadlines Marked)` | Timing requirement for closing the item, distinguishing pre-award confirmations from recurring performance deadlines, change notifications, incident notice windows, and closeout deletion steps. |
| `Owner` | Named contracts, legal, security, or technical lead responsible for obtaining subcontractor confirmation. |
| `Status` | Item state (initialized to `Open`; update as confirmations and artifacts are verified). |
| `Notes` | Subcontractor identifiers, flowdown exhibit references, or open compliance exceptions. |

## Usage Workflow

1. **Test clause applicability before drafting subcontracts:** Complete Items 1 through 4 prior to proposal submission or award to confirm whether the order delivers LLM functionality, whether either `(a)(1)(ii)` exception applies, which subcontractors perform AI design, development, deployment, or monitoring tasks, and which Open-LLM Components or Fully Open Models require documentation.
2. **Execute written flowdown exhibits:** Use Items 5 through 7 to embed mandatory clause paragraphs, zero-training restrictions, and subprocessor limitations directly into every in-scope subcontract.
3. **Collect due diligence and technical boundary records:** Complete Items 8 through 16 by gathering signed subcontractor attestations, model and system cards, configuration responsibility matrices, need-based access designs, audit export procedures, and hosting authorization evidence.
4. **Enforce runtime notification and closeout clocks:** Use Items 17 through 24 to establish subcontractor reporting SLAs ahead of prime deadlines to the Contracting Officer for material violations, security incidents, model deprecations, bias or guardrail regressions, automated benchmark testing, and verified deletion of Government Data and Custom Developments at contract completion.

## Related Toolkits

- [Federal AI Acquisition and ATO Readiness Workbook](federal-ai-acquisition-ato-readiness-workbook.md)
- [GSA OneGov, USAi, and MAS Comparison](gsa-onegov-usai-mas-comparison.md)
- [OMB AI Requirements Comparison](omb-ai-requirements-comparison.md)
- [Repository Index](../README.md)
