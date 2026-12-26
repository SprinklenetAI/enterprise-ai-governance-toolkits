# Microsoft 365 Copilot Readiness Checklist for Regulated Data

## Files and Canonical References

- **Excel Workbook (2 sheets):** [data/xlsx/microsoft-365-copilot-readiness-checklist.xlsx](../data/xlsx/microsoft-365-copilot-readiness-checklist.xlsx)
- **CSV Dataset (16 readiness controls across 5 phases, 12 columns):** [data/csv/microsoft-365-copilot-readiness-checklist.csv](../data/csv/microsoft-365-copilot-readiness-checklist.csv)
- **Canonical Buyer Guide:** [Microsoft 365 Copilot for Regulated Data](https://sprinklenet.com/microsoft-365-copilot-regulated-data/)
- **Related Hold the Controls Briefing:** [ISO 42001, Microsoft 365 Copilot, and Enterprise AI Readiness](https://newsletter.sprinklenet.com/p/iso-42001-copilot-erp-enterprise-ai-readiness)

## Purpose and Intended Audience

This checklist defines 16 sequential data-governance, SharePoint oversharing, Microsoft Purview DLP, and workload-routing controls (`CR-01` through `CR-16`) that regulated organizations should verify before assigning Microsoft 365 Copilot licenses across teams handling protected health information, financial records, or confidential customer files. It grounds each control in official Microsoft Learn features and anchors regulatory controls to `23 NYCRR 500.7`, `45 CFR 164.502(b)` (HIPAA minimum necessary), and third-party risk management rules.

It is designed for Chief Information Security Officers, Microsoft 365 and SharePoint Administrators, Purview Compliance Architects, Healthcare Privacy Officers, and Financial Services Risk Leads governing enterprise Copilot rollouts.

## Workbook Structure (XLSX Tabs)

The Excel workbook contains two sheets:

1. **Readiness Checklist:** Lists all 16 controls (`CR-01` through `CR-16`, rows 5 through 20) organized into five phases: `Assess` (`CR-01` through `CR-03`), `Contain` (`CR-04` and `CR-05`), `Remediate` (`CR-06` through `CR-11`), `Operate` (`CR-12` through `CR-15`), and `Decide` (`CR-16`). Notes that sources were last verified December 13, 2026, and reminds administrators to confirm licensing tiers (such as Microsoft 365 E5 and SharePoint Advanced Management) and preview feature status in their tenant.
2. **Sources:** Indexes 11 authoritative URLs consisting of 6 Microsoft Learn URLs (covering Copilot privacy, foundational governance, SharePoint Data Access Governance reports, Restricted Content Discovery, Microsoft Purview AI controls, and DLP policies for Copilot) and 5 regulatory URLs covering NYDFS AI cybersecurity guidance, HIPAA eCFR sections (`45 CFR 164.312` and `164.502`), and Federal Register third-party risk management guidance.

## Column Reference

The CSV file and the `Readiness Checklist` sheet share the following 12 columns:

| Column | Description |
| --- | --- |
| `ID` | Control identifier (`CR-01` through `CR-16`). |
| `Phase` | Execution stage: `Assess`, `Contain`, `Remediate`, `Operate`, or `Decide`. |
| `Control` | Concise control title, from Baseline Site Permissions (`CR-01`) to Route Defined Regulated Workloads (`CR-16`). |
| `What To Do` | Specific administrative action to run in SharePoint Admin Center, Microsoft Purview, or the Microsoft 365 Admin Center. |
| `Microsoft Feature or Reference` | Named Microsoft capability or governance pattern, such as Data Access Governance reports, Restricted Content Discovery, Restricted Access Control, Purview DLP for Copilot, or Graph connector review. |
| `Source` | Direct Microsoft Learn documentation URL (or Sprinklenet practice reference for `CR-16`). |
| `Regulatory Anchor` | Applicable regulatory citation, including `23 NYCRR 500.7`, `23 NYCRR 500.7(a)(4)`, and `45 CFR 164.502(b)`. |
| `Owner` | Named M365, SharePoint, Purview, or security owner. |
| `Status` | Readiness state (initialized to `Not Started`). |
| `Target Date` | Target completion date before broad license assignment. |
| `Evidence Location` | Storage location for saved permission snapshots, site-owner access review sign-offs, and DLP policy exports. |
| `Notes` | Tenant licensing dependencies, preview caveats, or workload routing decisions. |

## Usage Workflow

1. **Assess and contain before turning on licenses:** Execute `CR-01` through `CR-05` first by running SharePoint Data Access Governance snapshots for broadly shared sites, mapping sites holding regulated records, applying Restricted Content Discovery to high-risk sites under review, and locking sensitive sites to named groups.
2. **Remediate permissions and enforce Purview exclusions:** Work through `CR-06` through `CR-11` by sending formal site access reviews to site owners, enforcing sensitivity labels and encryption, configuring E5 Purview DLP policies to block excluded labels and sensitive prompt data from Copilot grounding, and reviewing every agent and Graph connector before enablement.
3. **Operate recurring governance controls:** Complete `CR-12` through `CR-15` by verifying unified audit log forwarding to your SIEM, scheduling recurring access privilege reviews (annually at minimum under `23 NYCRR 500.7(a)(4)`), retesting regulated workflows against known-answer sets after Microsoft model updates, and maintaining third-party risk files.
4. **Separate Copilot workloads from dedicated control-plane workloads:** Complete `CR-16` by routing high-scrutiny regulated workloads that require fixed approved source lists, pinned model versions, or customer-VPC execution onto a governed enterprise AI control plane rather than a broad productivity assistant.

## Related Toolkits

- [Enterprise AI Control Plane Specification Checklist](enterprise-ai-control-plane-specification-checklist.md)
- [Enterprise RAG Platform Evaluation Checklist](sprinklenet-enterprise-rag-evaluation-checklist.md)
- [ISO/IEC 42001 and NIST AI RMF Crosswalk](iso-42001-nist-ai-rmf-crosswalk.md)
- [Repository Index](../README.md)
