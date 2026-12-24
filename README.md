# Nexora Technologies | ISO/IEC 27001:2022 GRC & ISMS Case Study

A hands-on, documentation-based portfolio project exploring how a junior Governance, Risk and Compliance (GRC) analyst would support an information security management system (ISMS) readiness assessment, from understanding the business to tracking remediation.

**Project owner:** Sagar Chhetri  
**Scenario:** Fictional SaaS organization | **Baseline:** 20 December 2026 | **Review:** 25 December 2026

> **Important:** Nexora Technologies is a fictional company created for learning. Risks, assets, business details, proposed controls and readiness findings are simulated. This is not a real client engagement, formal audit, certification assessment or claim of ISO compliance. The project is AI-assisted; independent learner exercises are clearly distinguished from the completed practice checks.

## Contents

- [Project overview](#1-project-overview)
- [Repository guide](#2-repository-guide)
- [Getting started](#3-getting-started)
- [Step-by-step implementation](#4-step-by-step-implementation)
- [Worked risk assessment example](#5-worked-risk-assessment-example)
- [Baseline findings](#6-baseline-findings)
- [Practical validation](#7-practical-validation)
- [Individual learning and contribution guide](#8-individual-learning-and-contribution-guide)
- [Workbook previews](#9-workbook-previews)
- [Skills and references](#10-skills-and-references)
- [License](#11-license)

## 1. Project overview

### Business scenario

| Item | Simulated environment |
|---|---|
| Organization | Nexora Technologies Pvt. Ltd. |
| Business | Software as a Service (SaaS) |
| Size | 150 employees |
| Infrastructure | AWS-hosted services, corporate endpoints and offices |
| Information in scope | Customer and employee data, business records and supporting systems |
| Assessment approach | Asset-based cybersecurity risk assessment and ISO/IEC 27001:2022 readiness review |

The business challenge is to understand which information security risks require attention, what controls may address them, how evidence should be collected, and how management can monitor improvement.

### Learning objectives

- Establish an ISMS scope, responsibilities and information security objectives.
- Connect assets, threats and vulnerabilities to business consequences.
- Calculate and explain inherent and residual risk using a 5 × 5 matrix.
- Propose treatment decisions and map risks to relevant Annex A references.
- Draft a Statement of Applicability (SoA) and identify evidence gaps.
- Track findings, corrective actions, deadlines and management review.
- Test spreadsheet calculations and practice collecting reproducible evidence.

### Assessment workflow

```mermaid
flowchart TD
    A[Business context and ISMS scope] --> B[Asset inventory]
    B --> C[Threats and vulnerabilities]
    C --> D[Inherent risk assessment]
    D --> E[Existing controls and residual risk]
    E --> F{Within risk appetite?}
    F -->|Yes| G[Document owner approval or treatment]
    F -->|No| H[Prioritize treatment and escalation]
    G --> I[Control mapping and draft SoA]
    H --> I
    I --> J[Evidence collection and gap assessment]
    J --> K[Findings and corrective actions]
    K --> L[Management review and reassessment]
    L --> E
```

## 2. Repository guide

| File | How to use it |
|---|---|
| [Nexora_ISMS_Master_Workbook.xlsx](Nexora_ISMS_Master_Workbook.xlsx) | Main working document: 25 linked worksheets for risk, governance, compliance and audit readiness. |
| [Nexora_ISMS_Implementation_Handbook.docx](Nexora_ISMS_Implementation_Handbook.docx) | Editable implementation guide and 13 proposed policies. Read alongside the workbook. |
| [Nexora_ISMS_Executive_Report.pdf](Nexora_ISMS_Executive_Report.pdf) | Management-facing summary of the baseline exposure and priorities. Read first for a quick overview. |
| [RISK-REVIEW.md](RISK-REVIEW.md) | Detailed challenge of five baseline risk ratings, additional control references and recommendations. |
| [SOA-REVIEW.md](SOA-REVIEW.md) | 93 draft scope-specific SoA justifications, intended for learner and owner review. |
| [VALIDATION-LOG.md](VALIDATION-LOG.md) | Expected and observed calculation tests and backup/restore exercise. |
| [formula-results.json](formula-results.json) | Recorded results from nine spreadsheet recalculation checks. |
| [lab-restore.py](lab-restore.py) | Reproducible isolated Python backup/restore exercise. |
| [lab-restore-results.json](lab-restore-results.json) | Captured result of the completed local practice run. |
| [Dashboard](ExecutiveDashboard.png), [matrix](RiskMatrix.png), [SoA](StatementofApplicability.png), [roadmap](RemediationRoadmap.png) | Visual previews of the workbook. |

The original workbook, handbook and report preserve the dated baseline. The review files supplement them; proposed changes are **not** represented as implemented controls or approved new risk ratings.

## 3. Getting started

### Requirements

- Microsoft Excel (desktop recommended) to work with formulas, validation and charts.
- A Word-compatible editor and a PDF viewer.
- Python 3 for the optional local practical exercise; no external packages are needed.
- Git (optional) to track your own changes.

Download the workbook directly from its file page using GitHub's download option. Alternatively, clone the repository:

```bash
git clone https://github.com/Sagarchhetri83/nexora-iso27001-grc-case-study.git
cd nexora-iso27001-grc-case-study
```

No application server or database is required. This is a GRC documentation and analysis project, not a full-stack application.

### Recommended reading order

1. Open the executive report to understand the business scenario and major findings.
2. Read the methodology and scoring criteria in the workbook before changing any values.
3. Follow the risk register from asset identification to treatment and review.
4. Read the control mapping, draft SoA and evidence requirements.
5. Work through the detailed risk review and validation log.
6. Repeat the practical exercises on your own copy and document your observations.

**Keep the original baseline intact.** Save a working copy of the Excel file before editing inputs. Avoid replacing cells containing calculated formulas; use the worksheet's designated input fields. Review results after recalculation.

## 4. Step-by-step implementation

The 25 worksheets are organized into four workstreams: risk management, governance, compliance, and audit/improvement. The following phases explain how to use those modules rather than treating them as unrelated templates.

### Phase 1 — Establish the ISMS context and scope

**Open:** methodology, organizational context, interested parties, ISMS objectives, RACI and policy register.

- Define the services, assets, processes and people included in the assessment.
- Identify relevant stakeholders and their security expectations.
- Assign accountable roles and define measurable security objectives.
- Review the proposed policies in the implementation handbook.

**Output:** documented scope, objectives, responsibilities and policy requirements. In a real organization these would require management review and approval.

### Phase 2 — Build the asset inventory

**Open:** asset inventory and data classification.

- Give each information asset a unique identifier.
- Identify an owner, business purpose and sensitivity.
- Consider confidentiality, integrity and availability when judging criticality.
- Link assets to business services and dependencies.

**Output:** an inventory of 20 simulated assets. For example, a customer database is important because unauthorized disclosure could harm customers and business operations.

### Phase 3 — Identify threats and vulnerabilities

**Open:** threat and vulnerability register.

Separate the threat (a potential harmful event), vulnerability (a weakness) and business impact (the consequence).

| Asset | Threat | Vulnerability | Potential consequence |
|---|---|---|---|
| Customer database | Unauthorized access | Incomplete privileged MFA coverage | Exposure of sensitive customer information |
| Backup service | Recovery failure | Restore capability not tested | Extended outage and possible data loss |
| Production server | Exploitation | Unpatched exposed services | Service disruption or data compromise |

These are illustrative scenario assumptions, not vulnerabilities discovered in a real business.

### Phase 4 — Assess inherent and residual risk

**Open:** likelihood and impact criteria, risk matrix and risk register.

- Assign likelihood and impact on the defined integer scale of 1–5.
- Calculate the inherent score before considering existing controls.
- Assess existing control coverage and effectiveness assumptions.
- Reassess likelihood and impact for the residual score; do not automatically deduct points just because a control exists.
- Record the rationale and identify evidence needed to support it.

**Risk score = Likelihood × Impact**

| Score | Severity | Baseline decision | Review cadence |
|---:|---|---|---|
| 1–4 | Low | Accept with owner approval | Annual |
| 5–9 | Medium | Accept or mitigate with approval | Semiannual |
| 10–16 | High | Treat or escalate | Quarterly |
| 17–25 | Critical | Urgent action and executive escalation | Monthly |

These thresholds are fictional organization-defined rules, not scoring bands mandated by ISO 27001. Reassess sooner after material change. A residual score of 9 or less is potentially acceptable only with an authorized owner's documented decision.

### Phase 5 — Select and track risk treatments

**Open:** risk treatment plan and risk review tracker.

Consider mitigation, avoidance, transfer/sharing or acceptance according to the scenario. For each proposed action record what must change, the responsible owner, the due date, expected outcome, and evidence needed.

A **target risk** is an intended future score, not the current residual score. Update the latter only after reviewing the implemented treatment and supporting evidence.

**Output:** prioritized treatment actions and scheduled risk reassessments.

### Phase 6 — Map controls and prepare the Statement of Applicability

**Open:** ISO control mapping, draft SoA and [SOA rationale review](SOA-REVIEW.md).

- Link a specific risk or business need to relevant controls.
- Determine applicability within the defined scope.
- Document why a control is necessary or why an exclusion is proposed.
- Record implementation status separately from applicability.
- Identify owner responsibility and evidence requirements.
- Validate mappings and exclusion justifications using authorized reference material.

The baseline includes 93 Annex A reference rows: 92 draft applicable and one draft not applicable. The proposed exclusion is A.8.30 (outsourced development), subject to confirmation of actual supplier and development arrangements. A complete SoA also considers any other necessary controls beyond the Annex A reference set.

**Output:** a draft SoA, not a certified compliance declaration.

### Phase 7 — Assess readiness and collect evidence

**Open:** clause-topic assessment, Annex A gap assessment, evidence tracker and internal audit checklist.

| Control area | Example evidence to request | Example review question |
|---|---|---|
| Privileged access | Account inventory, MFA configuration and exception approval | Is every in-scope privileged account covered? |
| Backup and restore | Backup logs, restoration test results, approved recovery objectives | Can the required data be recovered within agreed objectives? |
| Vulnerability management | Scan results, patch tickets and retest records | Were priority findings remediated and verified? |
| Test information | Test dataset inventory and approval records | Are sensitive production records kept out of unauthorized test environments? |

Distinguish proposed evidence, actual evidence, and evidence reviewed. A draft policy or a missing artifact alone does not establish operating effectiveness. Record the limitation instead of inventing evidence.

The workbook uses an internal readiness metric: met = 1, partial = 0.5, not met/not assessed = 0, with not-applicable entries excluded. It is not an official ISO certification score.

### Phase 8 — Document findings and manage improvement

**Open:** findings, corrective actions, remediation roadmap, management review and risk review tracker.

- Describe the condition, requirement or expectation, and supporting evidence.
- Identify the impact and investigate the root cause.
- Assign corrective actions, owners and deadlines.
- Request verification evidence and reassess before closing an action.
- Communicate unresolved high and critical risks to management.

**Output:** a practical improvement backlog and an executive-level summary. The case study contains six open corrective actions; no real corrective action closure or management approval is implied.

## 5. Worked risk assessment example

**RSK-008 — Backup restoration failure (AST-008)**

| Assessment field | Simulated rationale |
|---|---|
| Risk statement | Critical service recovery could fail because restore capability is not verified. |
| Inherent likelihood | 4 — untested recovery creates credible failure exposure. |
| Inherent impact | 5 — a failed critical restore could extend service interruption. |
| Inherent score | 4 × 5 = 20 (Critical) |
| Existing control assumption | Snapshots are available, but representative restoration evidence is absent. |
| Residual likelihood | 3 — snapshots are assumed to reduce likelihood, but recovery remains unverified. |
| Residual impact | 5 — serious business consequences remain possible. |
| Residual score | 3 × 5 = 15 (High) |
| Treatment | Perform a representative restore and compare recovery time, recovery point and data integrity against approved objectives. |
| Control references | A.8.13 (backup); A.8.14 as a related availability/redundancy reference. |
| Evidence | Restore logs, integrity checks, timing, scope, reviewer and remediation of exceptions. |

A temporary scenario of likelihood = 1 gives a target score of 5. That is a sensitivity test, not proof that the risk has reduced. Evidence and owner approval are required before adopting a new rating.

See [RISK-REVIEW.md](RISK-REVIEW.md) for the other four detailed assessments: database account compromise, ransomware, production server exploitation and sensitive production data in testing.

## 6. Baseline findings

Snapshot: 20 December 2026. All figures are from the simulated assessment.

| Metric | Result |
|---|---:|
| Information assets | 20 |
| Cybersecurity risks | 25 |
| High or critical residual risks | 18 |
| Critical residual risks | 1 |
| Annex A reference rows | 93 |
| Draft applicable / not applicable | 92 / 1 |
| Selected clause-topic readiness | 36% |
| Annex A readiness | 12.0% |
| Open corrective actions | 6 |
| Proposed security policies | 13 |

### Recommended priorities

1. Escalate RSK-015 (production server exploitation), residual score 20, and verify exposure and patch status.
2. Address privileged identity coverage and protection of sensitive data in testing.
3. Verify backup recovery with representative evidence before lowering ratings.
4. Collect evidence for the 69 unassessed applicable controls rather than describing them as confirmed failures.
5. Align remediation milestones and review dates with owners, then reassess residual exposure.

## 7. Practical validation

### A. Reproduce the Excel calculation checks

Open a **working copy** in Excel. Navigate to the Risk Register worksheet, confirm the baseline values and change one input at a time. The tested cells below are residual likelihood inputs in the published baseline.

| Test | Input cell | Temporary change | Expected score and severity |
|---|---|---|---|
| T01: RSK-001 | L7 | 3 → 1 | 15 → 5, Medium |
| T02: RSK-005 | L11 | 3 → 2 | 12 → 8, Medium |
| T03: RSK-008 | L14 | 3 → 1 | 15 → 5, Medium |
| T04: RSK-015 | L21 | 4 → 3 | 20 → 15, High |
| T05: RSK-019 | L25 | 3 → 1 | 15 → 5, Medium |

Check the score and severity, Review Tracker and Executive Dashboard after each change. Restore the exact original input before moving to the next test. For invalid inputs (0, 6, blank, 2.5), observe whether Excel blocks the entry or gives the expected unassessed result if it reaches the formula.

**Recorded result:** all nine tests passed in an independent in-memory spreadsheet calculation engine (five valid changes and four invalid cases). Desktop Excel was not used for that run. See [formula-results.json](formula-results.json) and [validation log](VALIDATION-LOG.md).

### B. Reproduce a local backup and restore exercise

**Evidence ID:** EVD-LAB-001 | **Related risk:** RSK-008 | **Control:** A.8.13

Run in your own authorized training environment:

```bash
python lab-restore.py
```

On systems where Python is invoked as `python3`, use `python3 lab-restore.py`.

The script creates two synthetic records in a disposable temporary folder, hashes the source, creates a backup, deletes the synthetic source, restores the copy and compares SHA-256 hashes. It also changes a separate copy to check whether the modification is detected.

Expected result:

```json
{
  "restored_matches_original": true,
  "tamper_detected": true
}
```

The completed local run passed both checks. The full output is in [lab-restore-results.json](lab-restore-results.json). This is file-level recovery and integrity practice, not evidence of AWS backup coverage, RTO/RPO achievement or a real Nexora control.

To keep your own output, run:

```bash
python lab-restore.py > my-lab-results.json
```

Record your execution date, scope and observed result. Use synthetic data only; never publish actual customer records, credentials, private keys or sensitive screenshots.

## 8. Individual learning and contribution guide

The next objective is to independently understand and reproduce the work, not to present AI-generated documentation as personal execution.

| Exercise | Required learner output | Status |
|---|---|---|
| Challenge at least five risk ratings | Personal likelihood and impact rationales, supporting assumptions and evidence needs | Pending |
| Validate control references | Notes from authorized material, including any corrected mappings | Pending |
| Review SoA decisions | Own justification for selected inclusions and the proposed exclusion | Pending |
| Execute a lab test | Date, command, sanitized output and interpretation | Pending |
| Test desktop Excel | Expected vs observed results, screenshots or notes | Pending |
| Reflect on findings | Own recommendations, priorities and remaining uncertainties | Pending |
| Track changes in Git | Meaningful commits with an explanation of what was personally changed | Pending |

For each review entry, use this template:

```text
Date:
Risk / control ID:
Original rating or decision:
My assessment and rationale:
Evidence reviewed or still required:
Expected result:
Observed result:
Recommended action:
Limitations / reviewer:
```

Suggested version-control workflow after completing your own changes:

```bash
git switch -c learner-review
git status
# Stage only the reviewed files; replace this example with the actual path.
git add my-lab-results.json
git commit -m "Record independent backup and restore exercise"
git push -u origin learner-review
```

Review changes before merging. If you cloned someone else's repository, work in your own fork or obtain permission to push. Preserve the published baseline, and clearly label any revised assessment with its date and assumptions.

## 9. Workbook previews

### Executive dashboard

![Executive dashboard](ExecutiveDashboard.png)

### 5 × 5 risk matrix

![Risk matrix](RiskMatrix.png)

### Statement of Applicability

![Statement of Applicability](StatementofApplicability.png)

### Remediation roadmap

![Remediation roadmap](RemediationRoadmap.png)

## 10. Skills and references

### Skills practiced

ISMS documentation, asset-based cybersecurity risk assessment, risk prioritization, risk treatment planning, Annex A mapping, SoA drafting, audit evidence planning, gap assessment, corrective action tracking, executive reporting, Excel formulas and Git version control.

### Reference material

- [ISO/IEC 27001 official overview](https://www.iso.org/standard/27001)
- [BIS public IS/ISO/IEC 27001:2022 reference, Annex A](https://www.services.bis.gov.in/tmp/LITD23420436_29122022_1.pdf#page=20)
- [Detailed mapping reference notes](RISK-REVIEW.md)

Five risk-specific mapping sets have been reference-checked against public material. The entire SoA and clause-level assessment have not been validated against a licensed full standard and do not establish conformity. Obtain authorized material and qualified review for organizational implementation.

### Project history

- **Baseline:** master Excel workbook, implementation handbook, executive report and visual previews.
- **Version 2:** risk-rating challenges, scope-specific SoA draft rationales, nine calculation checks and reproducible local lab evidence; original baseline retained.
- **Guided README:** consolidated instructions for understanding, reproducing and extending the case study.

## 11. License

Copyright © 2026 Sagar Chhetri, to the extent rights are held.

| Material | License |
|---|---|
| Original documentation, Excel workbook, Word and PDF reports, Markdown guides and project-created visuals | [CC BY 4.0](LICENSE-CC-BY-4.0.txt) |
| Original Python scripts and standalone source code | [MIT](LICENSE-MIT.txt) |

See the [dual-license notice](LICENSE) for scope and suggested attribution. CC BY 4.0 requires appropriate credit, a license link and an indication of changes. The MIT license applies to code; preserve its copyright and permission notices. Both allow commercial reuse under their terms.

Third-party materials, ISO/IEC standards and trademarks are excluded. The license applies only to rights held by the licensor; it does not establish ownership of AI-generated material or imply ISO endorsement.

**Portfolio owner:** [Sagar Chhetri](https://github.com/Sagarchhetri83) — B.Tech CSE (Cybersecurity), developing practical skills in Governance, Risk and Compliance.
