# Generative AI Model Risk Management Checklist for Financial Institutions

## Files and Canonical References

- **Excel Workbook (3 sheets):** [data/xlsx/sprinklenet-genai-model-risk-checklist.xlsx](../data/xlsx/sprinklenet-genai-model-risk-checklist.xlsx)
- **CSV Dataset (21 controls and vendor due-diligence questions, 9 columns):** [data/csv/sprinklenet-genai-model-risk-checklist.csv](../data/csv/sprinklenet-genai-model-risk-checklist.csv)
- **Canonical Buyer Guide:** [GenAI Model Risk Management for Banks](https://sprinklenet.com/genai-model-risk-management-banks/)
- **Related Hold the Controls Briefing:** [Bank GenAI Model Risk and the SR 26-2 Control Layer](https://newsletter.sprinklenet.com/p/bank-genai-model-risk-sr-26-2-control-layer)

## Purpose and Intended Audience

This workbook translates Federal Reserve Supervisory Letter `SR 26-2` (*Revised Guidance on Model Risk Management*, April 17, 2026) and Interagency Third-Party Risk Management Guidance (`SR 23-4` / `88 FR 37920`, June 2023) into 11 interim model risk management controls (`C01` through `C11`) and 10 third-party vendor due-diligence questions (`V01` through `V10`) tailored specifically to generative AI and RAG systems in banking and financial services.

It is designed for Chief Risk Officers, Heads of Model Risk Management (MRM), Independent Model Validation Teams, Third-Party Risk Management (TPRM) Officers, Internal Auditors, and Bank Technology Leads preparing generative AI deployments for regulatory examination.

## Workbook Structure (XLSX Tabs)

The Excel workbook contains three sheets:

1. **Interim Controls:** Defines 11 operational MRM controls (`C01` through `C11`) mapped directly to `SR 26-2` sections (Sections III through VI), covering complete generative AI inventories, exposure and materiality tiering, written statements of purpose and prohibited uses, pinned model versions treated as formal model changes upon update or retirement, grounded citations to approved sources, scored known-answer evaluation sets, independent effective challenge, production monitoring, complete request logging, compensating controls where validation is incomplete, and prompt-injection and leakage testing.
2. **Vendor Questionnaire:** Lists 10 due-diligence questions (`V01` through `V10`) mapped directly to `88 FR 37920` sections, examining model training and data retention, exact model version visibility and retirement notice, foundation model and hosting subcontractors, benchmark evaluation rights, multi-model failover and BYOK portability, incident notice SLAs, exportable request logs, audit and remediation rights, output and fine-tuned model ownership, and termination data deletion confirmation.
3. **Sources:** Records 6 verified regulatory and NIST references with direct URLs and verification dates (December 13, 2026), covering `SR 26-2` and its supervisory attachment, `SR 23-4`, `88 FR 37920`, `NIST AI 600-1`, and `NIST AI 100-1`, plus 1 Sprinklenet suggested-practice note explaining `SR 26-2` scope boundaries.

## Column Reference

The CSV file merges the 11 interim controls and 10 vendor questionnaire rows into a unified 21-row table across 9 columns:

| Column | Description |
| --- | --- |
| `Section` | Workbook track: `Interim Control Set` (11 rows) or `Vendor Due Diligence` (10 rows). |
| `No.` | Item identifier (`C01` through `C11` for internal controls; `V01` through `V10` for vendor questions). |
| `Item` | Control title or exact due-diligence question posed to the AI platform or model vendor. |
| `What It Asks For` | Required operational action, testing procedure, or documented vendor response and supporting evidence. |
| `Reference` | Exact `SR 26-2` section or `88 FR 37920` topic anchoring the control or question. |
| `Owner` | Named MRM, validation, TPRM, or line-of-business owner. |
| `Status` | Progress status (initialized to `Not Started`). |
| `Evidence Location` | Link or document repository ID holding model cards, test results, vendor contract exhibits, or validation memos. |
| `Notes` | Findings, compensating limits, or open remediation items tracked ahead of examiner review. |

## Usage Workflow

1. **Inventory and tier every generative AI use (`C01` through `C03`):** Register each assistant or workflow with its business owner, exact model version, data sources, and exposure tier, placing customer-facing, credit, fraud, and regulatory reporting uses in the highest tier with explicit prohibited-use rules.
2. **Treat model updates and retirements as formal model changes (`C04` and `C06`):** Pin exact model versions in the inventory, monitor provider deprecation schedules using [model-retirements.json](model-retirements.md), and require re-scoring against bank-owned known-answer test sets before promoting any successor model.
3. **Establish independent effective challenge and compensating limits (`C07` through `C11`):** Assign independent validators outside the build team, capture complete per-request logs with citations, run prompt-injection and leakage tests before release, and apply compensating access limits plus mandatory human review whenever urgent business uses launch before full validation finishes (`C10`).
4. **Collect documentary answers to `V01` through `V10` before vendor onboarding:** Issue the `Vendor Questionnaire` tab during TPRM due diligence and require contract or technical documentation backing every vendor answer rather than unverified verbal assurances.

## Related Toolkits

- [Agentic AI Audit Trail Control Matrix](agentic-ai-audit-trail-control-matrix.md)
- [Enterprise RAG Platform Evaluation Checklist](sprinklenet-enterprise-rag-evaluation-checklist.md)
- [Model Retirements Dataset](model-retirements.md)
- [Enterprise AI Control Plane Specification Checklist](enterprise-ai-control-plane-specification-checklist.md)
- [Repository Index](../README.md)
