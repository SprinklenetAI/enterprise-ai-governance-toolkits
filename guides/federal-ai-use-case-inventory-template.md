# Federal AI Use Case Inventory Template

## Files and Canonical References

- **Excel Workbook (5 sheets, ready for 500 use-case rows):** [data/xlsx/federal-ai-use-case-inventory-template.xlsx](../data/xlsx/federal-ai-use-case-inventory-template.xlsx)
- **CSV Dataset (29 field definitions, 5 columns):** [data/csv/federal-ai-use-case-inventory-template.csv](../data/csv/federal-ai-use-case-inventory-template.csv)
- **Canonical Buyer Guide:** [Federal AI Use Case Inventory Template](https://sprinklenet.com/federal-ai-use-case-inventory-template/)
- **Related Hold the Controls Briefing:** [Federal AI Inside Your ATO Boundary, GSA MAS, and CUI RAG](https://newsletter.sprinklenet.com/p/federal-ai-inside-ato-boundary-gsa-mas-cui-rag)

## Purpose and Intended Audience

This template implements the agency AI use case inventory and high-impact AI determination structure required under OMB Memorandum `M-25-21` (*Accelerating Federal Use of AI through Innovation, Governance, and Public Trust*). It captures all 29 inventory fields across identification, mission purpose, model provenance, high-impact determination, pilot exemptions, waivers, minimum risk-management practices, and public reporting records.

It is designed for Chief AI Officers, Agency AI Governance Board secretariats, Component Program Managers, Legal and Privacy Officers, and Federal Systems Integrators compiling annual OMB inventory submissions and public agency disclosures.

## Workbook Structure (XLSX Tabs)

The Excel workbook contains five sheets:

1. **Inventory:** A blank 29-column data-entry register formatted for up to 500 agency AI use cases (row 1 headers plus rows 2 through 501). Columns align sequentially with the 29 entries defined on the `Field Definitions` sheet.
2. **Field Definitions:** Defines each of the 29 inventory columns across five groups (Identification, Purpose and Output, Determination, Minimum Practices, and Records), specifying what to record, allowed controlled values, and the exact `M-25-21` section citation.
3. **High-Impact Checklist:** Provides a seven-question decision walkthrough testing whether a system meets the FY2019 NDAA Section 238(g) AI definition, whether its output serves as a principal basis for a decision, whether effects are legal or material, whether an `M-25-21` Section 6 presumed category applies, whether written rebuttal documentation exists, and whether a pilot exemption or CAIO waiver is active.
4. **Section 6 Categories:** Lists all 15 presumed high-impact purposes (`a` through `o`) condensed from `M-25-21` Section 6, spanning critical infrastructure safety, robotics, defense measures, hazardous materials, healthcare, facility security, sanctions, speech restrictions, law enforcement, immigration adjudication, biometric identification, benefits eligibility, federal employment, and binding translation.
5. **Sources:** Links to OMB Memorandum `M-25-21`, Executive Order 13960, the NIST AI Risk Management Framework, and the verified Sprinklenet template page (last verified December 13, 2026).

## Column Reference

The CSV file mirrors the `Field Definitions` sheet using these 5 schema columns to specify all 29 fields on the `Inventory` tab:

| Column | Description |
| --- | --- |
| `Group` | Logical field section: `Identification` (5 fields), `Purpose and Output` (7 fields), `Determination` (5 fields), `Minimum Practices` (9 fields), or `Records` (3 fields). |
| `Field` | Exact column header on the `Inventory` tab, from `Use Case ID` through `Last Reviewed`. |
| `What to Record` | Plain-language guidance describing the operational evidence, rationale, date, or accountable official to document in each cell. |
| `Allowed Values` | Controlled vocabulary where applicable, such as `Pre-deployment; Pilot; Deployed; Retired` for `Lifecycle Stage`, `None; a through o` for `Presumed High-Impact Category`, and `High-impact; Not high-impact; Determination pending` for `High-Impact Determination`. |
| `M-25-21 Basis` | Exact section, subsection, or footnote in OMB Memorandum `M-25-21` requiring the field. |

## Usage Workflow

1. **Collect baseline entries from every component:** Distribute the `Inventory` sheet alongside `Field Definitions` so each bureau submits standardized plain-language names, accountable officials, model versions, and data summaries.
2. **Screen every use case for high-impact status:** Run each entry through the seven questions on the `High-Impact Checklist` sheet and cross-check against `Section 6 Categories` (`a` through `o`). Where a system falls inside a presumed category yet is determined not high-impact, record the written rebuttal notified to the CAIO in `Determination Rationale`.
3. **Verify minimum practices or exemptions:** For every `High-impact` entry, populate all nine `Minimum Practices` columns (`Pre-Deployment Testing` through `Feedback Channel`), or document a valid `Pilot Certification` or CAIO `Waiver` with its 30-day OMB reporting date and annual recertification date.
4. **Prepare the public release:** Filter by `Public Inventory Entry` (`Yes` or `No`) and verify withholding justifications before publishing the agency's annual public inventory. Confirm final reporting column rules against OMB's current annual inventory instructions before submission.

## Related Toolkits

- [AI Governance Board Charter Template](ai-governance-board-charter-template.md)
- [Federal AI Acquisition and ATO Readiness Workbook](federal-ai-acquisition-ato-readiness-workbook.md)
- [OMB AI Requirements Comparison](omb-ai-requirements-comparison.md)
- [Repository Index](../README.md)
