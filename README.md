# Nexora Technologies — ISO/IEC 27001:2022 ISMS & GRC Case Study

**Portfolio project | Simulated organization | Documentation-based GRC assessment**

An end-to-end information security management system (ISMS) readiness case study for Nexora Technologies, a fictional 150-person SaaS company using AWS. The project demonstrates a structured approach to governance, risk assessment, compliance mapping, audit preparation and remediation planning.

> Educational simulation only. All company information, risk ratings, evidence descriptions and findings are fictional. This is neither an actual audit nor a certification claim. Control mappings and proposed applicability decisions require validation against the authorized standard.

## Project deliverables

| Deliverable | Description |
| --- | --- |
| [Master ISMS workbook (.xlsx)](Nexora_ISMS_Master_Workbook.xlsx) | 25 linked worksheets covering risk, governance, control applicability, gap analysis, audit readiness and corrective actions. Download and open in Microsoft Excel for formulas and dropdowns. |
| [ISMS implementation handbook (.docx)](Nexora_ISMS_Implementation_Handbook.docx) | 10-page editable implementation guide, including 13 proposed information security policies. |
| [Executive readiness report (.pdf)](Nexora_ISMS_Executive_Report.pdf) | Three-page management summary of exposure, readiness gaps and proposed next steps. |

## Version 2 — intern learning and validation review

25 December 2026. This follow-up is AI-assisted work structured as a GRC intern exercise. The portfolio owner still needs to complete the personal review and independently reproduce the practice exercise before claiming personal execution.

- [Five risk rating challenges and control-reference review](RISK-REVIEW.md)
- [93 scope-specific draft SoA rationales](SOA-REVIEW.md)
- [Formula validation and practical lab log](VALIDATION-LOG.md)
- [Raw observed formula checks](formula-results.json)
- [Reproducible backup/restore exercise](lab-restore.py) and [actual local output](lab-restore-results.json)

The original Excel, Word and PDF preserve the dated baseline. Proposed rationale and mapping changes are documented as an addendum for review. The nine workbook recalculation checks passed in a spreadsheet engine. A small isolated file-level backup and restore exercise was executed on synthetic records. Neither result establishes operating effectiveness in Nexora or the learner's own VM.

## Assessment methodology

1. Define organizational context, scope, interested parties and objectives.
2. Inventory information assets and identify threats and vulnerabilities.
3. Assess inherent risks on a 5 × 5 likelihood-impact matrix.
4. Evaluate existing controls, residual risk and treatment options.
5. Map risks to relevant Annex A control references and draft applicability decisions.
6. Evaluate clause-level topics and Annex A readiness; identify evidence gaps.
7. Track findings, corrective actions, treatment deadlines and management review.

## Simulated baseline

Snapshot: 20 December 2026

| Metric | Result |
| --- | ---: |
| Information assets | 20 |
| Cybersecurity risks | 25 |
| High or critical residual risks | 18 |
| Annex A reference rows | 93 |
| Draft applicable / not applicable | 92 / 1 |
| Clause-topic readiness (weighted internal metric) | 36% |
| Annex A readiness (weighted internal metric) | 12.0% |
| Open corrective actions | 6 |
| Proposed policies | 13 |

Readiness is an internal educational scoring method (met = 1, partial = 0.5; not met/not assessed = 0; N/A excluded). These percentages do not represent an ISO certification score. The clause assessment covers selected clause topics, not every requirement.

## Workbook modules

- Risk management: executive dashboard, methodology, criteria, 5 × 5 matrix, asset inventory, threat and vulnerability register, risk register, treatment plan, control mapping and risk review.
- Governance: context, interested parties, ISMS objectives, RACI, data classification and policy register.
- Compliance: draft Statement of Applicability, clause and Annex A gap assessments.
- Audit and improvement: evidence tracker, internal audit checklist, findings, corrective actions, remediation roadmap and management review tracker.

## Visual previews

### Executive dashboard
![Executive dashboard](ExecutiveDashboard.png)

### Risk matrix
![Risk matrix](RiskMatrix.png)

### Statement of Applicability
![Statement of Applicability](StatementofApplicability.png)

### Remediation roadmap
![Remediation roadmap](RemediationRoadmap.png)

## Skills demonstrated

- ISO/IEC 27001:2022-aligned ISMS documentation and control mapping
- Asset-based cybersecurity risk assessment and treatment planning
- Statement of Applicability and gap assessment
- Audit evidence planning and findings management
- Corrective action tracking and executive reporting
- Excel formulas, dashboards, validation and conditional formatting

## References and limitations

This case study uses original simulated content and reference identifiers rather than reproducing the standard. See the official [ISO/IEC 27001 overview](https://www.iso.org/standard/27001) and the reference notes in the accompanying documents. No real evidence, formal approvals, control testing or external certification has been performed.

**Portfolio owner:** Sagar Chhetri
