# Enterprise AI Control Plane Specification Checklist

## Files and Canonical References

- **Excel Workbook (4 sheets, live weighted scoring formulas):** [data/xlsx/enterprise-ai-control-plane-specification-checklist.xlsx](../data/xlsx/enterprise-ai-control-plane-specification-checklist.xlsx)
- **CSV Dataset (12 requirements, 10 columns):** [data/csv/enterprise-ai-control-plane-specification-checklist.csv](../data/csv/enterprise-ai-control-plane-specification-checklist.csv)
- **Canonical Buyer Guide:** [Enterprise AI Control Plane: Architecture and Specification](https://sprinklenet.com/enterprise-ai-control-plane/)
- **Related Hold the Controls Briefing:** [Enterprise AI Control Plane, Permissions, and Audit Trails](https://newsletter.sprinklenet.com/p/enterprise-ai-control-plane-permissions-audit-trails)

## Purpose and Intended Audience

This workbook provides a weighted 12-requirement RFP and architecture evaluation specification for selecting an enterprise AI control plane. It compares three candidate architectures or vendors against verifiable technical evidence rather than product claims, covering cloud deployment boundaries, four-tier access roles, retrieval-time document ACL enforcement, multi-LLM allowlists across six providers, fallback routing, per-application budgets, customer-held encryption keys, zero-training terms, inline citations, hash-chained audit logs, scored release evaluation, and multi-tenant isolation.

It is designed for Chief Information Officers, Chief Information Security Officers, Enterprise Architects, AI Platform Leads, and Procurement Teams conducting technical down-selections or writing enterprise AI solicitation requirements.

## Workbook Structure (XLSX Tabs)

The Excel workbook contains four sheets:

1. **Specification Checklist:** Contains the 12 core control-plane requirements (rows 5 through 16), default requirement weights (1 to 3), and scoring columns for Candidate A, Candidate B, and Candidate C (0 to 3). Row 17 includes live formulas calculating total weight (`SUM(F5:F16)`) and weighted candidate totals (`SUMPRODUCT` across columns G, H, and I).
2. **Architecture Comparison:** Compares eight operational capabilities across three architectural tiers: Standalone Chatbots, Thin API Gateways, and a Governed AI Control Plane. Capabilities include deployment boundary and VPC control, multi-LLM orchestration, document-level ACL propagation, context discipline and citations, guardrails and budgets, tamper-evident auditing, enterprise system connectors, and ownership and portability.
3. **Connectors & Pilot Plan:** Summarizes six enterprise connector domains (ERP and financial systems, CRM and service operations, document repositories, data warehouses and lakehouses, legacy and clinical interfaces, and identity infrastructure) alongside a phased six-week pilot delivery sequence and production handover milestones.
4. **About:** Records publication metadata (published December 26, 2026), weighted scoring instructions, customer ownership notes for application layers versus commercial platform licensing, and FedRAMP posture guidance.

## Column Reference

The CSV file and the `Specification Checklist` sheet share the following 10 columns:

| Column | Description |
| --- | --- |
| `#` | Requirement sequence number (1 through 12). |
| `Requirement` | Short capability title, from Customer-Owned Cloud and Network Boundary (1) to Principal and Child Tenant Isolation (12). |
| `Specification Standard` | Concrete architectural and operational standard that the platform must satisfy. |
| `Verification Evidence` | Specific artifact, diagram, contract clause, or live test required to prove compliance during evaluation. |
| `Control Mapping` | Mapped regulatory and framework controls, including NIST SP 800-53 (`AC-3`, `AC-6`, `AU-2`, `AU-9`, `CM-2`, `IA-2`, `SC-7`, `SC-28`), NIST AI RMF (`GOVERN 1.4`), 45 CFR 164.312(a)(1), and 88 FR 37920. |
| `Weight (1 to 3)` | Priority weight assigned by the evaluation team before vendor scoring begins (default values provided). |
| `Candidate A Score (0 to 3)` | Evidence-backed score for Candidate A (0 = missing, 3 = verified in testing or documentation). |
| `Candidate B Score (0 to 3)` | Evidence-backed score for Candidate B. |
| `Candidate C Score (0 to 3)` | Evidence-backed score for Candidate C. |
| `Notes` | Reviewer observations, caveats, or links to archived vendor evidence. |

## Usage Workflow

1. **Lock requirement weights first:** Review rows 1 through 12 with architecture, security, and risk stakeholders, and adjust values in `Weight (1 to 3)` before viewing vendor proposals.
2. **Issue the Verification Evidence column in your RFP or technical questionnaire:** Require every candidate to supply the exact proof named in column 4, such as a live two-user entitlement retrieval test for requirement 3 and an exported hash-chained audit record for requirement 10.
3. **Score candidates strictly on verified artifacts:** Enter scores from 0 to 3 in the candidate columns only after reviewing submitted diagrams, live tests, or contract terms. Compare weighted totals automatically computed in row 17 of the Excel sheet.
4. **Align pilot scope:** Use the `Connectors & Pilot Plan` tab to structure a two-week working version on public or synthetic data, followed by four weeks of authorized connector integration, ACL verification, and known-answer scoring.

## Related Toolkits

- [Agentic AI Audit Trail Control Matrix](agentic-ai-audit-trail-control-matrix.md)
- [Enterprise RAG Platform Evaluation Checklist](sprinklenet-enterprise-rag-evaluation-checklist.md)
- [Federal AI Acquisition and ATO Readiness Workbook](federal-ai-acquisition-ato-readiness-workbook.md)
- [Repository Index](../README.md)
