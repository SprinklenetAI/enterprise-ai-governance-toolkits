# Enterprise RAG Platform Evaluation Checklist for Regulated Data

## Files and Canonical References

- **Excel Workbook (4 sheets, live weighted scoring formulas):** [data/xlsx/sprinklenet-enterprise-rag-evaluation-checklist.xlsx](../data/xlsx/sprinklenet-enterprise-rag-evaluation-checklist.xlsx)
- **CSV Dataset (12 evaluation criteria, 10 columns):** [data/csv/sprinklenet-enterprise-rag-evaluation-checklist.csv](../data/csv/sprinklenet-enterprise-rag-evaluation-checklist.csv)
- **Canonical Buyer Guide:** [Enterprise RAG Platform Evaluation for Regulated Data](https://sprinklenet.com/enterprise-rag-platform-evaluation/)
- **Related Hold the Controls Briefing:** [Enterprise AI Control Plane, Permissions, and Audit Trails](https://newsletter.sprinklenet.com/p/enterprise-ai-control-plane-permissions-audit-trails)

## Purpose and Intended Audience

This evaluation workbook helps regulated enterprises score and compare up to three Retrieval-Augmented Generation (RAG) platforms against 12 evidence-backed criteria covering retrieval-time permission enforcement, connector permission sync and revocation latency, minimum-necessary context limits, deployment boundary and data residency, customer-held encryption keys, per-request audit logs, verifiable inline citations, multi-model version pinning, zero-training and deletion terms, regression testing, prompt-injection resilience, and subprocessor disclosure.

It is designed for Chief Information Security Officers, Enterprise Architects, Healthcare and Financial Services Compliance Officers, and Procurement Teams comparing hosted model assistants, vector databases, cloud managed RAG services, open-source frameworks, and governed retrieval platforms.

## Workbook Structure (XLSX Tabs)

The Excel workbook contains four sheets:

1. **Checklist:** Contains the 12 evaluation criteria (rows 2 through 13) with requirement statements, requested vendor evidence, regulatory control mappings, customizable weights (1 to 3), and scoring columns for Candidate A, Candidate B, and Candidate C (0 to 3). Row 14 calculates weighted candidate totals automatically using `SUMPRODUCT($F$2:$F$13, G2:G13)` across columns G, H, and I.
2. **Categories:** Contrasts five common RAG architectural categories (Hosted Assistant From a Model Provider, Search Engine or Vector Database With Generation Added, Managed RAG Service From a Cloud Provider, Open-Source Framework Assembled In-House, and Governed Retrieval Platform in Your Cloud Account) across data location, permission enforcement, audit record and model choice, and a recommended first live test.
3. **Rules:** Summarizes seven primary regulatory rules and supervisory references with direct links, including the HIPAA Security Rule (`45 CFR 164.312(a)(1)` and `(b)`), HIPAA Minimum Necessary and Business Associates (`45 CFR 164.502(b)` and `164.308(b)(1)`), the FTC Safeguards Rule (`16 CFR 314.4(c)(1)` and `(c)(8)`), NYDFS Cybersecurity Regulation (`23 NYCRR 500.7` and `500.11`), the October 2024 NYDFS AI cybersecurity industry letter, and Federal banking third-party guidance (`88 FR 37920`).
4. **About:** Notes verification date (December 13, 2026), scoring mechanics, and the disclaimer that these are Sprinklenet's suggested evaluation criteria rather than a regulatory standard.

## Column Reference

The CSV file and the `Checklist` sheet share the following 10 columns:

| Column | Description |
| --- | --- |
| `#` | Criterion number (`1` through `12`). |
| `Criterion` | Evaluation topic, from Permission Enforcement at Retrieval Time (1) through Third-Party and Subprocessor Disclosure (12). |
| `What to Require` | Concrete functional, security, or contractual requirement to place in vendor specifications. |
| `Evidence to Request` | Live test, exported log, data-flow diagram, or contract clause the vendor must supply before scoring. |
| `Maps To` | Mapped standards and regulations (`NIST SP 800-53 AC-3` and `AC-6`, `45 CFR 164.312`, `45 CFR 164.502(b)`, `45 CFR 164.308(b)(1)`, `16 CFR 314.4(c)(1)`, `23 NYCRR 500.7`, `23 NYCRR 500.11`, and `88 FR 37920`). |
| `Weight (1 to 3)` | Organization-assigned importance weight per criterion. |
| `Candidate A Score (0 to 3)` | Evidence-backed score for Candidate A. |
| `Candidate B Score (0 to 3)` | Evidence-backed score for Candidate B. |
| `Candidate C Score (0 to 3)` | Evidence-backed score for Candidate C. |
| `Notes` | Reviewer test observations, connector revocation timings, or contract exceptions. |

## Usage Workflow

1. **Shortlist architectural categories first:** Review the `Categories` sheet with engineering and security leadership to decide which architectural classes can realistically satisfy your cloud residency, ACL enforcement, and staffing constraints.
2. **Assign weights matched to your regulatory regime:** Populate `Weight (1 to 3)` for all 12 rows before evaluating vendors, giving maximum weight to retrieval-time ACL enforcement (criterion 1), minimum-necessary context limits (criterion 3), and deployment boundary (criterion 4) when handling PHI or NPI.
3. **Run the live revocation and two-user tests:** During proof-of-concept trials, execute the live tests described on the `Checklist` and `Categories` sheets: revoke a user's access to one source document and measure how quickly the index stops returning it, and run identical queries under two users with different entitlements.
4. **Compare weighted scores and verify contract clauses:** Enter scores from 0 to 3 based strictly on verified artifacts, inspect row 14 weighted totals, and confirm subprocessor disclosure, zero-training, and termination deletion language before award.

## Related Toolkits

- [Enterprise AI Control Plane Specification Checklist](enterprise-ai-control-plane-specification-checklist.md)
- [Microsoft 365 Copilot Readiness Checklist](microsoft-365-copilot-readiness-checklist.md)
- [RAG Inside Your ATO Boundary Control Checklist](rag-ato-control-checklist.md)
- [GenAI Model Risk Management Checklist](sprinklenet-genai-model-risk-checklist.md)
- [Repository Index](../README.md)
