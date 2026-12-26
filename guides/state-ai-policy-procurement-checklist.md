# State Government AI Policy and Procurement Checklist

## Files and Canonical References

- **Excel Workbook (4 sheets):** [data/xlsx/state-ai-policy-procurement-checklist.xlsx](../data/xlsx/state-ai-policy-procurement-checklist.xlsx)
- **CSV Dataset (27 items across agency policy and procurement terms, 10 columns):** [data/csv/state-ai-policy-procurement-checklist.csv](../data/csv/state-ai-policy-procurement-checklist.csv)
- **Canonical Buyer Guide:** [State Government AI Policy and Procurement Guide](https://sprinklenet.com/state-government-ai-policy/)
- **Related Hold the Controls Briefing:** [Hold the Controls Newsletter Archive](https://newsletter.sprinklenet.com/)

## Purpose and Intended Audience

This checklist synthesizes published state government AI directives and standard procurement clauses into two actionable checklists: 14 Agency AI Policy controls (`P-01` through `P-14`) and 13 Vendor Procurement Terms (`T-01` through `T-13`). Every item cites real enacted state `.gov` standards from California (`EO N-12-23`, `SAM 4986.9`), New York (`NYS-P24-001`, `Appendix C-AI`), Virginia (`VITA EA-225`), Texas (`HB 149`), and peer states so public-sector teams can benchmark their internal AI acceptable-use policies and solicitation terms against active state practice.

It is designed for State Chief Information Officers, State Chief Procurement Officers, Agency Legal Counsel, Privacy Officers, and Public-Sector Technology Vendors responding to state RFPs and statewide master contracts.

## Workbook Structure (XLSX Tabs)

The Excel workbook contains four sheets:

1. **Read Me:** Summarizes verification date (December 13, 2026, against state `.gov` sources), usage instructions (`Not Started`, `In Progress`, `In Place`, `Not Applicable`), workbook sheet counts, and the reminder that each state's own statutes, executive orders, and procurement regulations control.
2. **Policy Checklist:** Lists 14 internal agency governance provisions (`P-01` through `P-14`): scope and definitions, executive approval before use, named system owner, AI registry, human oversight, public disclosure, labeling AI-generated content, prohibited uses, pre-adoption and annual risk assessments, privacy impact reviews, bias testing, lifecycle governance, staff training, and continuity and exit planning.
3. **Procurement Terms:** Lists 13 standard contract clauses (`T-01` through `T-13`): GenAI disclosure, advance notice of new AI features, non-integral AI shipped disabled by default, prohibition on training on state data, state ownership of prompts and outputs, retention and sharing limits, audit and explainability rights, NIST AI RMF and NIST SP 800-53 evaluation for moderate and high-risk GenAI, incident reporting and logs, model and data documentation, pre-award risk tiering, no-cost termination rights, and supplier exit obligations.
4. **Sources:** Indexes eight primary state government documents with direct `.gov` URLs and notes, including California `EO N-12-23` and `SAM 4986.9`, New York `NYS-P24-001` and `Appendix C-AI`, Virginia `EA-225`, and Texas `HB 149`.

## Column Reference

The CSV file combines both checklists into 27 rows across 10 columns:

| Column | Description |
| --- | --- |
| `Checklist` | Track identifier: `Agency AI Policy` (14 rows) or `Procurement Terms` (13 rows). |
| `ID` | Sequential item code (`P-01` through `P-14` for policy; `T-01` through `T-13` for procurement). |
| `Item` | Short policy control or contract clause title. |
| `What to Write or Require` | Concrete operational policy rule or vendor contract obligation to draft or verify. |
| Column 5 (State Policy Citation) | Specific published section or clause citation from a state standard, such as `NYS-P24-001, Section 3.2`, `EA-225, AI-003`, `SAM 4986.9, Part A`, or `Appendix C-AI, Clauses 5 and 7`. |
| `Source Document` | Official title of the referenced state policy, statute, or procurement appendix. |
| `Source URL` | Direct `.gov` link to the primary state publication. |
| `Status` | Readiness state (`Not Started`, `In Progress`, `In Place`, or `Not Applicable`). |
| `Owner` | Named policy, legal, procurement, or IT security owner. |
| `Notes` | State-specific statutory overrides, agency clause language, or remediation plans. |

## Usage Workflow

1. **Benchmark internal agency policy (`Policy Checklist`):** Review `P-01` through `P-14` against your state's existing IT acceptable-use, privacy, and enterprise architecture policies, flagging gaps in AI registries (`P-04`), public disclosure (`P-06`), and exit planning (`P-14`).
2. **Audit RFP and statewide contract templates (`Procurement Terms`):** Walk through `T-01` through `T-13` with Procurement and General Counsel to confirm that vendor agreements require advance AI disclosure (`T-01` and `T-02`), ship optional AI features off by default (`T-03`), forbid training on state data (`T-04`), and mandate NIST AI RMF and NIST SP 800-53 reviews for moderate and high-risk systems (`T-08`).
3. **Verify jurisdiction-specific mandates:** Follow the `.gov` URLs on the `Sources` tab to review complete clause wording, and adapt every provision to your state's own statutory and administrative code before publication.

## Related Toolkits

- [AI Governance Board Charter Template](ai-governance-board-charter-template.md)
- [Enterprise AI Control Plane Specification Checklist](enterprise-ai-control-plane-specification-checklist.md)
- [OMB AI Requirements Comparison](omb-ai-requirements-comparison.md)
- [Repository Index](../README.md)
