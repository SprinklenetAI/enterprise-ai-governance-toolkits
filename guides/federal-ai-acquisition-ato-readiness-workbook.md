# Federal AI Acquisition and ATO Readiness Workbook

## Files and Canonical References

- **Excel Workbook (4 sheets, live phase readiness counters):** [data/xlsx/federal-ai-acquisition-ato-readiness-workbook.xlsx](../data/xlsx/federal-ai-acquisition-ato-readiness-workbook.xlsx)
- **CSV Dataset (18 actions across 6 phases, 8 columns):** [data/csv/federal-ai-acquisition-ato-readiness-workbook.csv](../data/csv/federal-ai-acquisition-ato-readiness-workbook.csv)
- **Canonical Buyer Guide:** [Federal AI Acquisition and ATO Playbook](https://sprinklenet.com/federal-ai-acquisition-ato-playbook/)
- **Related Hold the Controls Briefing:** [Federal AI Inside Your ATO Boundary, GSA MAS, and CUI RAG](https://newsletter.sprinklenet.com/p/federal-ai-inside-ato-boundary-gsa-mas-cui-rag)

## Purpose and Intended Audience

This workbook tracks all 18 operational and contracting milestones (`FA-01` through `FA-18`) required to take a federal AI capability from intake and use-case inventory through solicitation clauses, CUI boundary architecture, a six-week pilot, NIST SP 800-53 control evidence, and Authority to Operate (ATO) continuity. It aligns OMB Memoranda `M-25-21`, `M-25-22`, and `M-26-04` with `GSAR 552.239-7001` (GSA Class Deviation `RGO-2026-01`), `FAR 8.405-2`, `GSAR Subpart 538.71`, `32 CFR Part 2002`, and `NIST SP 800-53 Rev. 5`.

It is designed for Federal Contracting Officers, Program Managers, Chief AI Officers, Information System Security Officers (ISSOs), Authorizing Officials, and Capture Teams preparing GSA MAS task orders or agency AI deployments on Controlled Unclassified Information (CUI).

## Workbook Structure (XLSX Tabs)

The Excel workbook contains four sheets:

1. **Acquisition & ATO Readiness:** Organizes 18 numbered actions (`FA-01` through `FA-18`, rows 5 through 22) across six sequential phases: Phase 1 (Intake and Inventory), Phase 2 (Acquisition Strategy), Phase 3 (Solicitation Terms), Phase 4 (CUI Boundary Architecture), Phase 5 (Six-Week Pilot and Control Evidence), and Phase 6 (ATO Continuity and Operations). Cells `G24` through `G27` run live `COUNTIF` and `COUNTA` formulas reporting `Complete`, `In Progress`, `Not Started`, and total tracked actions.
2. **Ordering Pathways:** Compares GSA OneGov AI Agreements, the USAi Shared Platform, and GSA MAS `47QTCA25D00F0` AI Services across six procurement dimensions, clarifying what the agency acquires, the ordering vehicle, integration responsibilities, CUI cloud hosting boundaries, regulatory coverage, and when to pair pathways.
3. **NIST SP 800-53 Controls:** Details seven priority authorization controls (`AC-3`, `AU-2`, `AU-9`, `CM-2`, `SC-7`, `SC-28`, and `SI-10`) for running retrieval-augmented generation on CUI inside AWS GovCloud or Azure Government, with columns for ATO package artifacts, status, ISSO reviewer, and notes.
4. **Authorities & About:** Summarizes GSA MAS contract `47QTCA25D00F0` (SINs `54151S`, `541611`, and `OLM`), Small Business NAICS codes (`541511`, `541512`, `541611`), FedRAMP deployment posture, companion templates, and primary statutory and OMB source URLs.

## Column Reference

The CSV file and the `Acquisition & ATO Readiness` sheet share the following 8 columns:

| Column | Description |
| --- | --- |
| `Item ID` | Action identifier from `FA-01` through `FA-18`. |
| `Playbook Phase` | Lifecycle stage from Phase 1 (Intake and Inventory) through Phase 6 (ATO Continuity and Operations). |
| `Readiness Action` | Concrete administrative, contracting, architectural, or testing action required to progress to ATO. |
| `Governing Authority` | Controlling federal policy, regulation, or standard (`OMB M-25-21`, `M-25-22`, `M-26-04`, `FAR 8.405-2`, `GSAR Subpart 538.71`, `GSAR 552.239-7001`, `32 CFR Part 2002`, `NIST SP 800-53 Rev. 5`, `NIST AI 600-1`, `NIST SP 2400-101`, and `Section 508`). |
| `Required Artifact` | Deliverable produced to close the action, such as an Acquisition Strategy Memo, High-Impact Determination, System Security Plan update, or rollback runbook. |
| `Lead Role` | Primary agency role responsible for executing the action (Program Manager, CAIO Office, CIO, Contracting Officer, ISSO, or Operations). |
| `Status` | Progress status (`Not Started`, `In Progress`, or `Complete`). |
| `Notes` | Contract tracking references, artifact links, or authorization conditions. |

## Usage Workflow

1. **Complete Phase 1 before drafting an RFQ:** Register the use case in the companion [Federal AI Use Case Inventory Template](federal-ai-use-case-inventory-template.md) (`FA-01`), document the high-impact determination (`FA-02`), and list existing OneGov or USAi model licenses (`FA-03`).
2. **Pair license vehicles with MAS integration services:** Use the `Ordering Pathways` sheet to select a Schedule task order or BPA pairing existing model agreements with SIN `54151S` and SIN `541611` services (`FA-04` through `FA-06`).
3. **Embed solicitation and flowdown clauses early:** Incorporate `M-25-22` zero-training and portability terms, `M-26-04` Unbiased AI disclosures, and `GSAR 552.239-7001` deadlines (`FA-07` through `FA-09`).
4. **Coordinate CUI boundary controls with the ISSO:** Assign ISSO reviewers on the `NIST SP 800-53 Controls` tab during Phase 4 and collect known-answer test scores, prompt-injection evidence, and Section 508 verification during the six-week pilot (`FA-13` through `FA-15`).
5. **Maintain post-ATO model continuity:** Pin exact model versions (`FA-16`), cross-check retirement schedules against [model-retirements.json](model-retirements.md), and execute pre-release security impact analyses before any model migration (`FA-17`).

## Related Toolkits

- [Federal AI Use Case Inventory Template](federal-ai-use-case-inventory-template.md)
- [GSA OneGov, USAi, and MAS Comparison](gsa-onegov-usai-mas-comparison.md)
- [GSAR 552.239-7001 Flowdown Checklist](gsar-552-239-7001-flowdown-checklist.md)
- [RAG Inside Your ATO Boundary Control Checklist](rag-ato-control-checklist.md)
- [Repository Index](../README.md)
