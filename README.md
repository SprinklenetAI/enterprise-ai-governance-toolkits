# Enterprise AI Governance Toolkits

Ungated enterprise and federal AI governance workbooks, control matrices, procurement checklists, and foundation model retirement tracking data published by [Sprinklenet](https://sprinklenet.com).

This repository packages all 15 Sprinklenet governance workbooks in both Microsoft Excel (`.xlsx`, with multi-sheet reference tables and live scoring or readiness formulas) and open CSV (`.csv`) formats, alongside the machine-readable [foundation model retirements dataset](data/model-retirements.json) (`91` models across seven commercial providers) and 16 structured Markdown reference guides under [`guides/`](guides/).

Every workbook and dataset is mirrored byte-for-byte from the canonical buyer guides published at [sprinklenet.com/insights/#guides](https://sprinklenet.com/insights/#guides) so Chief Information Officers, Chief Information Security Officers, Chief AI Officers, Model Risk Officers, Federal Contracting Officers, and Platform Engineers can version, diff, automate, and adapt these controls inside their own governance repositories.

## Toolkit Index

| # | Toolkit | Formats | Rows | XLSX Tabs | Reference Guide | Canonical Sprinklenet Guide | Hold the Controls Briefing |
| ---: | --- | --- | ---: | ---: | --- | --- | --- |
| 1 | Enterprise AI Control Plane Specification Checklist | [XLSX](data/xlsx/enterprise-ai-control-plane-specification-checklist.xlsx) / [CSV](data/csv/enterprise-ai-control-plane-specification-checklist.csv) | 13 | 4 | [Guide](guides/enterprise-ai-control-plane-specification-checklist.md) | [Buyer Guide](https://sprinklenet.com/enterprise-ai-control-plane/) | [Briefing](https://newsletter.sprinklenet.com/p/enterprise-ai-control-plane-permissions-audit-trails) |
| 2 | Agentic AI Audit Trail Control Matrix | [XLSX](data/xlsx/agentic-ai-audit-trail-control-matrix.xlsx) / [CSV](data/csv/agentic-ai-audit-trail-control-matrix.csv) | 13 | 4 | [Guide](guides/agentic-ai-audit-trail-control-matrix.md) | [Buyer Guide](https://sprinklenet.com/agentic-ai-guardrails-audit-trails/) | [Briefing](https://newsletter.sprinklenet.com/p/enterprise-ai-control-plane-permissions-audit-trails) |
| 3 | Federal AI Acquisition and ATO Readiness Workbook | [XLSX](data/xlsx/federal-ai-acquisition-ato-readiness-workbook.xlsx) / [CSV](data/csv/federal-ai-acquisition-ato-readiness-workbook.csv) | 19 | 4 | [Guide](guides/federal-ai-acquisition-ato-readiness-workbook.md) | [Buyer Guide](https://sprinklenet.com/federal-ai-acquisition-ato-playbook/) | [Briefing](https://newsletter.sprinklenet.com/p/federal-ai-inside-ato-boundary-gsa-mas-cui-rag) |
| 4 | Federal AI Use Case Inventory Template | [XLSX](data/xlsx/federal-ai-use-case-inventory-template.xlsx) / [CSV](data/csv/federal-ai-use-case-inventory-template.csv) | 30 | 5 | [Guide](guides/federal-ai-use-case-inventory-template.md) | [Buyer Guide](https://sprinklenet.com/federal-ai-use-case-inventory-template/) | [Briefing](https://newsletter.sprinklenet.com/p/federal-ai-inside-ato-boundary-gsa-mas-cui-rag) |
| 5 | AI Governance Board Charter Template and 90-Day CAIO Plan | [XLSX](data/xlsx/ai-governance-board-charter-template.xlsx) / [CSV](data/csv/ai-governance-board-charter-template.csv) | 30 | 4 | [Guide](guides/ai-governance-board-charter-template.md) | [Buyer Guide](https://sprinklenet.com/ai-governance-board-charter-template/) | [Briefing](https://newsletter.sprinklenet.com/p/iso-42001-copilot-erp-enterprise-ai-readiness) |
| 6 | GSA OneGov, USAi, and MAS AI Services Comparison | [XLSX](data/xlsx/gsa-onegov-usai-mas-comparison.xlsx) / [CSV](data/csv/gsa-onegov-usai-mas-comparison.csv) | 7 | 5 | [Guide](guides/gsa-onegov-usai-mas-comparison.md) | [Buyer Guide](https://sprinklenet.com/gsa-onegov-usai-vs-mas-ai-services/) | [Briefing](https://newsletter.sprinklenet.com/p/federal-ai-inside-ato-boundary-gsa-mas-cui-rag) |
| 7 | GSAR 552.239-7001 Prime-to-Subcontractor Flowdown Checklist | [XLSX](data/xlsx/gsar-552-239-7001-flowdown-checklist.xlsx) / [CSV](data/csv/gsar-552-239-7001-flowdown-checklist.csv) | 27 | 1 | [Guide](guides/gsar-552-239-7001-flowdown-checklist.md) | [Buyer Guide](https://sprinklenet.com/gsa-llm-clause-552-239-7001/) | [Briefing](https://newsletter.sprinklenet.com/p/federal-ai-inside-ato-boundary-gsa-mas-cui-rag) |
| 8 | ISO/IEC 42001 and NIST AI RMF 1.0 Crosswalk | [XLSX](data/xlsx/iso-42001-nist-ai-rmf-crosswalk.xlsx) / [CSV](data/csv/iso-42001-nist-ai-rmf-crosswalk.csv) | 73 | 3 | [Guide](guides/iso-42001-nist-ai-rmf-crosswalk.md) | [Buyer Guide](https://sprinklenet.com/iso-42001-nist-ai-rmf-crosswalk/) | [Briefing](https://newsletter.sprinklenet.com/p/iso-42001-copilot-erp-enterprise-ai-readiness) |
| 9 | Microsoft 365 Copilot Readiness Checklist for Regulated Data | [XLSX](data/xlsx/microsoft-365-copilot-readiness-checklist.xlsx) / [CSV](data/csv/microsoft-365-copilot-readiness-checklist.csv) | 17 | 2 | [Guide](guides/microsoft-365-copilot-readiness-checklist.md) | [Buyer Guide](https://sprinklenet.com/microsoft-365-copilot-regulated-data/) | [Briefing](https://newsletter.sprinklenet.com/p/iso-42001-copilot-erp-enterprise-ai-readiness) |
| 10 | OMB AI Requirements Comparison (M-25-21, M-25-22, M-26-04, GSAR 552.239-7001) | [XLSX](data/xlsx/omb-ai-requirements-comparison.xlsx) / [CSV](data/csv/omb-ai-requirements-comparison.csv) | 11 | 2 | [Guide](guides/omb-ai-requirements-comparison.md) | [Buyer Guide](https://sprinklenet.com/federal-ai-mandate-implementation-guide/) | [Briefing](https://newsletter.sprinklenet.com/p/federal-ai-inside-ato-boundary-gsa-mas-cui-rag) |
| 11 | Running RAG Inside Your ATO Boundary Control Checklist | [XLSX](data/xlsx/rag-ato-control-checklist.xlsx) / [CSV](data/csv/rag-ato-control-checklist.csv) | 17 | 2 | [Guide](guides/rag-ato-control-checklist.md) | [Buyer Guide](https://sprinklenet.com/rag-inside-your-ato-boundary/) | [Briefing](https://newsletter.sprinklenet.com/p/federal-ai-inside-ato-boundary-gsa-mas-cui-rag) |
| 12 | Enterprise RAG Platform Evaluation Checklist | [XLSX](data/xlsx/sprinklenet-enterprise-rag-evaluation-checklist.xlsx) / [CSV](data/csv/sprinklenet-enterprise-rag-evaluation-checklist.csv) | 13 | 4 | [Guide](guides/sprinklenet-enterprise-rag-evaluation-checklist.md) | [Buyer Guide](https://sprinklenet.com/enterprise-rag-platform-evaluation/) | [Briefing](https://newsletter.sprinklenet.com/p/enterprise-ai-control-plane-permissions-audit-trails) |
| 13 | GenAI Model Risk Management Checklist for Banks (SR 26-2) | [XLSX](data/xlsx/sprinklenet-genai-model-risk-checklist.xlsx) / [CSV](data/csv/sprinklenet-genai-model-risk-checklist.csv) | 22 | 3 | [Guide](guides/sprinklenet-genai-model-risk-checklist.md) | [Buyer Guide](https://sprinklenet.com/genai-model-risk-management-banks/) | [Briefing](https://newsletter.sprinklenet.com/p/bank-genai-model-risk-sr-26-2-control-layer) |
| 14 | NIST SI RMF 2.0 Initial Public Draft Comment Worksheet | [XLSX](data/xlsx/sprinklenet-si-rmf-2-0-ipd-comment-worksheet.xlsx) / [CSV](data/csv/sprinklenet-si-rmf-2-0-ipd-comment-worksheet.csv) | 73 | 3 | [Guide](guides/sprinklenet-si-rmf-2-0-ipd-comment-worksheet.md) | [Buyer Guide](https://sprinklenet.com/si-rmf-2-0-draft-summary/) | [Briefing](https://newsletter.sprinklenet.com/p/federal-ai-inside-ato-boundary-gsa-mas-cui-rag) |
| 15 | State Government AI Policy and Procurement Checklist | [XLSX](data/xlsx/state-ai-policy-procurement-checklist.xlsx) / [CSV](data/csv/state-ai-policy-procurement-checklist.csv) | 28 | 4 | [Guide](guides/state-ai-policy-procurement-checklist.md) | [Buyer Guide](https://sprinklenet.com/state-government-ai-policy/) | [Newsletter](https://newsletter.sprinklenet.com/) |
| 16 | Foundation Model Retirements Dataset (`verified: 2026-12-14`) | [JSON](data/model-retirements.json) | 91 | JSON | [Guide](guides/model-retirements.md) | [Model Continuity Check](https://sprinklenet.com/model-continuity-check/) | [Newsletter](https://newsletter.sprinklenet.com/) |

Row counts for the 15 CSV workbooks include the CSV header row. The `model-retirements.json` row count reflects the 91 model retirement objects across AWS, OpenAI, Microsoft, Anthropic, Google Cloud, xAI, and Google.

## Repository Layout

```text
enterprise-ai-governance-toolkits/
├── README.md
├── LICENSE
├── LICENSE-CONTENT
├── LICENSE-CODE
├── NOTICE
├── data/
│   ├── csv/                       # 15 UTF-8 CSV workbooks for diffing, GRC import, and scripts
│   ├── xlsx/                      # 15 multi-sheet Excel workbooks with formulas and source tabs
│   └── model-retirements.json     # 91 verified foundation model shutdown schedules
├── guides/                        # 16 structured Markdown reference guides (1 per toolkit)
├── scripts/
│   └── validate.py                # Automated schema, spreadsheet, link, and hygiene validator
└── .github/workflows/
    └── validate.yml               # Continuous integration validation workflow
```

## Working With These Files

- **Excel workbooks (`data/xlsx/`):** Open directly in Microsoft Excel, LibreOffice Calc, or Google Sheets for multi-tab stakeholder workshops, live `SUMPRODUCT` vendor scoring, and `COUNTIF` readiness tracking.
- **CSV files (`data/csv/`):** Import cleanly into GRC platforms, Jira, SQLite, pandas, or Git pull requests where line-by-line review of governance ownership and audit evidence matters.
- **Model retirement JSON (`data/model-retirements.json`):** Parse directly in CI/CD checks or AI inventory scripts to warn teams before pinned production models approach published provider shutdown dates.
- **Automated validation:** Install `openpyxl` and run `python3 scripts/validate.py` to verify all 31 data files, spreadsheet integrity, JSON schema, relative links, canonical references, and repository hygiene checks.

## Federal Procurement and GSA Multiple Award Schedule

Federal agencies and prime contractors can procure AI governance advisory, enterprise control-plane implementation, retrieval-augmented generation inside existing ATO boundaries, and managed AI operations through Sprinklenet under **GSA Multiple Award Schedule (MAS) Contract `47QTCA25D00F0`**.

- **Contract Vehicle:** GSA Multiple Award Schedule `47QTCA25D00F0`
- **Special Item Numbers (SINs):** `54151S` (Information Technology Professional Services), `541611` (Management and Financial Consulting, Acquisition and Grants Management Support, and Business Program and Project Management Services), and `OLM` (Order-Level Materials)
- **Business Size:** Small Business
- **NAICS Codes:** `541511` (primary), `541512`, and `541611`
- **Ordering Guidance:** [sprinklenet.com/gsa-schedule/](https://sprinklenet.com/gsa-schedule/) and [sprinklenet.com/government-solutions/](https://sprinklenet.com/government-solutions/)

## About Knowledge Spaces

[Knowledge Spaces](https://sprinklenet.com/knowledge-spaces/) is Sprinklenet's proprietary enterprise AI control plane and governed knowledge management platform, provided as a fully managed service or deployed inside a customer's own AWS, Azure, Google Cloud, government cloud, or scoped on-premises boundary under a commercial license. It enforces four-tier role-based access, retrieval-time document ACL propagation, multi-LLM routing across more than 16 foundation models from six provider families, PII and prompt-injection guardrails, and an append-only SHA-256 hash-chained audit trail covering more than 40 event types in alignment with NIST SP 800-53 AU-9.

Customers own their data, application layers, prompts, policies, and evaluation sets. Knowledge Spaces itself is a separate commercial service governed by a separate agreement with Sprinklenet.

## Sprinklenet Open-Source Ecosystem

This repository is part of Sprinklenet's public open-source portfolio on GitHub:

- [SprinklenetAI/enterprise-ai-governance-toolkits](https://github.com/SprinklenetAI/enterprise-ai-governance-toolkits): Ungated AI governance workbooks, regulatory crosswalks, procurement checklists, and foundation model retirement schedules (this repository).
- [SprinklenetAI/merlin-open-core](https://github.com/SprinklenetAI/merlin-open-core): Open-core AI governance workspace for use-case intake, risk register workflows, and ongoing monitoring built on Knowledge Spaces.
- [SprinklenetAI/knowledge-spaces-api-docs](https://github.com/SprinklenetAI/knowledge-spaces-api-docs): Public OpenAPI specification, developer guides, and streaming integration references for the Knowledge Spaces HTTP API.
- [SprinklenetAI/knowledge-spaces-sdk](https://github.com/SprinklenetAI/knowledge-spaces-sdk): Official zero-dependency TypeScript and Python SDKs for the Knowledge Spaces public API.
- [SprinklenetAI/knowledge-spaces-chat-ui](https://github.com/SprinklenetAI/knowledge-spaces-chat-ui): Production-hardened streaming chat frontend, inline citation rail, and zero-dependency Node proxy for Knowledge Spaces bots.
- [SprinklenetAI/knowledge-spaces-mcp](https://github.com/SprinklenetAI/knowledge-spaces-mcp): Model Context Protocol (MCP) server connecting Claude Desktop, Cursor, and coding agents to governed Knowledge Spaces bots.
- [SprinklenetAI/knowledge-spaces-connectors](https://github.com/SprinklenetAI/knowledge-spaces-connectors): Public TypeScript connector contracts and working USAspending.gov and eCFR public-data adapters for Knowledge Spaces.

## Licensing and Notices

This repository uses a dual license documented in [LICENSE](LICENSE):

- **Data and documentation (`data/`, `guides/`, `README.md`):** Creative Commons Attribution 4.0 International Public License ([LICENSE-CONTENT](LICENSE-CONTENT)).
- **Scripts and workflows (`scripts/`, `.github/`):** Apache License, Version 2.0 ([LICENSE-CODE](LICENSE-CODE)).

Attribution details and non-legal-advice disclaimers appear in [NOTICE](NOTICE). For executive briefings on governed AI in production, subscribe to [Hold the Controls](https://newsletter.sprinklenet.com/). To discuss a six-week pilot, enterprise deployment, or federal task order, visit [sprinklenet.com/contact/](https://sprinklenet.com/contact/) or call `+1.305.684.3725`.

Sprinklenet, `801 Brickell Ave, Miami, FL 33131`.
