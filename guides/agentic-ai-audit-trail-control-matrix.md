# Agentic AI Audit Trail Control Matrix

## Files and Canonical References

- **Excel Workbook (4 sheets, live readiness counters):** [data/xlsx/agentic-ai-audit-trail-control-matrix.xlsx](../data/xlsx/agentic-ai-audit-trail-control-matrix.xlsx)
- **CSV Dataset (12 controls, 8 columns):** [data/csv/agentic-ai-audit-trail-control-matrix.csv](../data/csv/agentic-ai-audit-trail-control-matrix.csv)
- **Canonical Buyer Guide:** [Agentic AI Guardrails and Hash-Chained Audit Trails](https://sprinklenet.com/agentic-ai-guardrails-audit-trails/)
- **Related Hold the Controls Briefing:** [Enterprise AI Control Plane, Permissions, and Audit Trails](https://newsletter.sprinklenet.com/p/enterprise-ai-control-plane-permissions-audit-trails)

## Purpose and Intended Audience

This control matrix defines 12 runtime guardrails and cryptographic audit-trail controls (`AG-01` through `AG-12`) required to operate enterprise AI agents in regulated environments. It covers per-agent tool allowlists, delegated user entitlement propagation, direct and indirect prompt-injection screening, PII and credential redaction out of logs, human approval checkpoints, immutable version pinning, pre-release evaluation gates, model continuity rollback drills, full event logging across more than 40 event types, append-only SHA-256 hash chaining, continuous SIEM and WORM export, and incident escalation routing.

It is designed for Chief Information Security Officers, AI Security Engineers, Internal Audit Teams, Compliance Officers, and Model Risk Reviewers verifying that agentic workflows can withstand regulatory examination and incident reconstruction.

## Workbook Structure (XLSX Tabs)

The Excel workbook contains four sheets:

1. **Control Matrix:** Lists all 12 controls (`AG-01` through `AG-12`, rows 5 through 16) with runtime requirements, verification evidence, standards mappings, owner fields, and readiness status. Cells `G18` through `G21` contain live `COUNTIF` and `COUNTA` formulas summarizing counts of `Implemented`, `In Progress`, combined `Gap` and `Not Started`, and total tracked controls.
2. **Execution Comparison:** Compares eight control dimensions across three operating patterns: Ad-Hoc Agent Scripts, Logging Wrappers, and Hash-Chained Governed Execution. Dimensions span tool authorization, prompt-injection defense, PII detection and log redaction, human approval checkpoints, release gates and rollback, tamper-evident audit trails, SIEM and WORM export, and auditor verification.
3. **Event Taxonomy & Sources:** Organizes the public audit event taxonomy across six operational categories (Identity and Role Resolution, Retrieval and Source Access, Guardrail and Escalation Triggers, Model Routing and Inference, Tool Execution and Human Approvals, and Configuration, Release Gates, and Exports) and lists six primary standards with reference URLs.
4. **About:** Documents the publication date (December 26, 2026), status-tracking instructions, and Knowledge Spaces FedRAMP deployment posture.

## Column Reference

The CSV file and the `Control Matrix` sheet share the following 8 columns:

| Column | Description |
| --- | --- |
| `Control ID` | Control identifier from `AG-01` through `AG-12`. |
| `Control Name` | Descriptive title of the runtime guardrail or audit-trail requirement. |
| `Runtime Requirement` | Technical enforcement rule that must execute before or during agent action and audit logging. |
| `Verification Evidence` | Concrete test output, signed manifest, log export, or verification run that proves the control operates as designed. |
| `Standards Mapping` | Relevant controls across NIST SP 800-53 (`AC-3`, `AC-6`, `AU-2`, `AU-9`, `CM-2`, `IR-4`, `IR-6`, `PT-2`, `SC-28`, `SI-10`), ISO/IEC 42001, NIST AI 600-1, NIST AI RMF, OMB M-25-21, and Federal Reserve SR 26-2. |
| `Owner` | Named engineering, security, or risk owner accountable for implementation and evidence collection. |
| `Status` | Readiness state (`Not Started`, `In Progress`, `Implemented`, or `Gap`). |
| `Evidence Link or Notes` | Repository path, ticket identifier, test report link, or remediation notes. |

## Usage Workflow

1. **Assign owners across all 12 controls:** Populate the `Owner` column for `AG-01` through `AG-12`, separating platform security owners from business workflow owners where human approval checkpoints (`AG-05`) apply.
2. **Run negative verification tests:** Execute the exact evidence checks in column 4 before marking any control `Implemented`. Verify that unlisted tool calls fail closed (`AG-01`), two users with different entitlements see different passages (`AG-02`), injected document instructions trigger a block and escalation (`AG-03`), and deliberate edits to an exported audit log break SHA-256 chain verification (`AG-10`).
3. **Track readiness automatically:** Update the `Status` column in Excel to monitor counts in cells `G18` through `G21` ahead of internal audit or ATO security reviews.
4. **Map log ingestion to SIEM:** Use the `Event Taxonomy & Sources` sheet to confirm that all six event categories stream cleanly to your organization's SIEM and immutable WORM storage (`AG-11`).

## Related Toolkits

- [Enterprise AI Control Plane Specification Checklist](enterprise-ai-control-plane-specification-checklist.md)
- [GenAI Model Risk Management Checklist](sprinklenet-genai-model-risk-checklist.md)
- [RAG Inside Your ATO Boundary Control Checklist](rag-ato-control-checklist.md)
- [Repository Index](../README.md)
