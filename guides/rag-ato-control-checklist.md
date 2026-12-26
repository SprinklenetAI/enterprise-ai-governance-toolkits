# Running RAG Inside Your ATO Boundary: Control-Mapping Checklist

## Files and Canonical References

- **Excel Workbook (2 sheets):** [data/xlsx/rag-ato-control-checklist.xlsx](../data/xlsx/rag-ato-control-checklist.xlsx)
- **CSV Dataset (16 NIST SP 800-53 Rev. 5 control families, 6 columns):** [data/csv/rag-ato-control-checklist.csv](../data/csv/rag-ato-control-checklist.csv)
- **Canonical Buyer Guide:** [Running RAG Inside Your ATO Boundary](https://sprinklenet.com/rag-inside-your-ato-boundary/)
- **Related Hold the Controls Briefing:** [Federal AI Inside Your ATO Boundary, GSA MAS, and CUI RAG](https://newsletter.sprinklenet.com/p/federal-ai-inside-ato-boundary-gsa-mas-cui-rag)

## Purpose and Intended Audience

This control-mapping checklist translates 16 NIST SP 800-53 Rev. 5 control families (`AC`, `AT`, `AU`, `CA`, `CM`, `CP`, `IA`, `IR`, `MP`, `PL`, `PT`, `RA`, `SA`, `SC`, `SI`, and `SR`) into specific architectural and operational verification checks for a Retrieval-Augmented Generation (RAG) system handling Controlled Unclassified Information (CUI) inside an agency's existing Authority to Operate (ATO) boundary. It addresses query-time document permission enforcement, boundary interconnections, version-controlled prompts and pinned models, fallback planning for model retirements, CUI export markings, agency-managed KMS encryption, and supply-chain inventories of models and libraries.

It is designed for Information System Security Officers (ISSOs), Security Control Assessors (SCAs), Authorizing Officials, Cloud Security Architects, and Federal AI Engineering Leads updating a System Security Plan (SSP) for a new RAG capability.

## Workbook Structure (XLSX Tabs)

The Excel workbook contains two sheets:

1. **Control Checklist:** Maps 16 NIST SP 800-53 Rev. 5 families (rows 5 through 20) to concrete RAG system verification checks, along with `Status`, `Owner`, and `Evidence or Notes` columns. Notes that this is a family-level checklist verified December 13, 2026, and that the agency assessor maps each item to the system's specific Moderate or High control baseline.
2. **Primary Sources:** Links to seven foundational federal security publications: NIST SP 800-53 Rev. 5, NIST SP 800-37 Rev. 2 (Risk Management Framework), 32 CFR Part 2002 (CUI), NIST SP 800-171 Rev. 3, NIST AI 600-1 (Generative AI Profile), and companion agency authorization references.

## Column Reference

The CSV file and the `Control Checklist` sheet share the following 6 columns:

| Column | Description |
| --- | --- |
| `Family ID` | Two-letter NIST SP 800-53 Rev. 5 control family identifier (`AC` through `SR`). |
| `Control Family (NIST SP 800-53 Rev. 5)` | Full family title, from Access Control (`AC`) and Audit and Accountability (`AU`) through System and Information Integrity (`SI`) and Supply Chain Risk Management (`SR`). |
| `What to Check for a RAG System` | Specific RAG engineering and governance verification check spanning retrieval ACLs, user training, request logging, boundary interconnections, change control, retirement fallbacks, identity federation, incident playbooks, CUI markings, data-flow planning, PII authority, confabulation risk, provider terms, encryption, input filtering, and model supply-chain tracking. |
| `Status` | Assessment status maintained during SSP preparation and pre-authorization review. |
| `Owner` | Named engineering, ISSO, privacy, or contracting owner responsible for implementing and documenting the family. |
| `Evidence or Notes` | Reference to the SSP section, interconnection security agreement (ISA), test output, or POA&M item. |

## Usage Workflow

1. **Verify boundary placement first (`CA`, `PL`, and `SC`):** Confirm whether ingestion pipelines, document stores, embeddings, vector indexes, retrieval orchestration, model endpoints, and logs sit inside the existing ATO boundary or connect via a documented Interconnection Security Agreement, and verify encryption in transit and at rest under agency-managed keys.
2. **Map family checks to baseline controls in your SSP:** Pair each row with the exact NIST SP 800-53 Rev. 5 control numbers assigned to your system's FISMA categorization (such as `AC-3`, `AU-2`, `AU-9`, `CM-2`, `SC-7`, `SC-28`, and `SI-10`).
3. **Close RAG-specific operational gaps before SCA assessment:** Validate retrieval-time permission enforcement (`AC`), prompt-injection and CUI-leakage incident procedures (`IR` and `SI`), CUI markings on exported logs and snapshots (`MP`), and a documented fallback model for deprecated endpoints (`CP` and `SR`).
4. **Bundle evidence for continuous monitoring:** Keep the completed workbook alongside your SSP, known-answer evaluation results, and [model-retirements.json](model-retirements.md) review records so future model version upgrades pass security impact analysis (`CM`) cleanly.

## Related Toolkits

- [Federal AI Acquisition and ATO Readiness Workbook](federal-ai-acquisition-ato-readiness-workbook.md)
- [Agentic AI Audit Trail Control Matrix](agentic-ai-audit-trail-control-matrix.md)
- [Enterprise RAG Platform Evaluation Checklist](sprinklenet-enterprise-rag-evaluation-checklist.md)
- [Model Retirements Dataset](model-retirements.md)
- [Repository Index](../README.md)
