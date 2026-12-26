# GSA OneGov and USAi vs. GSA MAS AI Services Comparison

## Files and Canonical References

- **Excel Workbook (5 sheets):** [data/xlsx/gsa-onegov-usai-mas-comparison.xlsx](../data/xlsx/gsa-onegov-usai-mas-comparison.xlsx)
- **CSV Dataset (6 procurement questions across 3 pathways, 4 columns):** [data/csv/gsa-onegov-usai-mas-comparison.csv](../data/csv/gsa-onegov-usai-mas-comparison.csv)
- **Canonical Buyer Guide:** [GSA OneGov and USAi vs. GSA MAS AI Services](https://sprinklenet.com/gsa-onegov-usai-vs-mas-ai-services/)
- **Related Hold the Controls Briefing:** [Federal AI Inside Your ATO Boundary, GSA MAS, and CUI RAG](https://newsletter.sprinklenet.com/p/federal-ai-inside-ato-boundary-gsa-mas-cui-rag)

## Purpose and Intended Audience

This workbook compares three distinct federal AI buying pathways side by side: GSA OneGov AI Agreements, the GSA USAi shared platform, and AI systems integration and advisory services ordered through the GSA Multiple Award Schedule (MAS). It clarifies what each vehicle actually delivers, where agency data resides, how pricing works, and which engineering, access-control, records-management, and ATO deliverables remain the agency's responsibility when pairing commercial model licenses with custom mission workflows.

It is designed for Federal Contracting Officers, Acquisition Strategists, Chief Information Officers, Program Managers, and Federal Industry Capture Teams structuring Statements of Work, Statements of Objectives, and Blanket Purchase Agreements (BPAs).

## Workbook Structure (XLSX Tabs)

The Excel workbook contains five sheets:

1. **Comparison:** Compares `OneGov AI Agreements`, `USAi`, and `AI Services on GSA MAS` across six buyer questions: What You Buy, Vehicle, Who Operates It, Where Data Lives, How It Is Priced, and What Is Still Missing (Sprinklenet Analysis).
2. **Ordering Steps on MAS:** Provides an eight-step contracting execution guide covering problem and data definition, cataloging existing OneGov and USAi licenses, confirming SIN `54151S` scope, writing the Statement of Work, inserting `M-25-22` and `GSAR 552.239-7001` data and model terms, evaluating Order-Level Materials (OLMs), awarding under `GSAR 538.7102-2(b)`, and establishing recurring BPAs under `GSAR 538.7104-1`.
3. **Still Missing:** Details six common operational gaps that license agreements alone do not solve: connections to agency records, access control aligned to agency roles, answers grounded in approved sources with citations, agency-specific ATO authorization evidence, federal records exports, and model-change portability plans for expiring OneGov terms.
4. **Sources:** Indexes 12 primary federal sources with URLs and scope notes, including GSA Buy SI, GSA IT Vendor Management Office OneGov IT, USAi Partnerships, USAi Privacy Policy, USAi Rules of Behavior, GSAR Subpart `538.71`, and OMB guidance (last verified December 15, 2026).
5. **About:** Notes publication provenance, distinguishes paraphrased GSA/OMB facts from Sprinklenet analysis, and reminds buyers to verify current pricing and dates directly at primary sources before placing an order.

## Column Reference

The CSV file mirrors the `Comparison` sheet with 6 rows and 4 columns:

| Column | Description |
| --- | --- |
| `Question` | Decision dimension evaluated across the three federal acquisition pathways. |
| `OneGov AI Agreements` | Characteristics of GSA-negotiated commercial manufacturer licenses and token discounts placed under MAS agreements. |
| `USAi` | Characteristics of GSA's hosted multi-model platform accessed through an Interagency Agreement (IAA) under GSA's FISMA Moderate ATO. |
| `AI Services on GSA MAS` | Characteristics of contractor-delivered integration, governance engineering, and managed operations ordered via task orders or BPAs under `GSAR Subpart 538.71`. |

## Usage Workflow

1. **Inventory existing licenses before competing a new order:** Check which OneGov commercial AI agreements or USAi Interagency Agreements your agency already holds so your MAS services solicitation builds on existing entitlements rather than duplicating software spend.
2. **Scope the six operational gaps:** Walk through the `Still Missing` sheet with program, records, and ISSO leads to identify which connectors, document-level ACLs, citation controls, and federal records exports must be written into the Statement of Work.
3. **Follow the eight MAS ordering steps:** Use the `Ordering Steps on MAS` tab to validate SIN compatibility (`54151S`, `541611`, and `OLM`), document data and model portability clauses, and decide whether a Small Business set-aside or BPA best fits your delivery cadence.
4. **Verify live pricing and OneGov end dates:** Confirm active agency-level OneGov offers and USAi headcount tiers on `gsa.gov/super-intelligence/buy-si` and `usai.gov/partnerships` prior to issuing an RFQ.

## Related Toolkits

- [Federal AI Acquisition and ATO Readiness Workbook](federal-ai-acquisition-ato-readiness-workbook.md)
- [GSAR 552.239-7001 Flowdown Checklist](gsar-552-239-7001-flowdown-checklist.md)
- [OMB AI Requirements Comparison](omb-ai-requirements-comparison.md)
- [Repository Index](../README.md)
