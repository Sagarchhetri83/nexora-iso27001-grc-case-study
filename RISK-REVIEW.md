# Intern learning review — five cybersecurity risks

Review date: 25 December 2026 | Baseline: 20 December 2026 | AI-assisted practice, pending learner validation.

Nexora is fictional. These are reasoned estimates challenged against the 5×5 criteria in the master workbook, not observed probabilities. The original baseline is retained. Risk appetite is residual score ≤9 with owner approval. Proposed target scores are conditional on evidence and are not current residual ratings.

| Risk and asset | Why inherent L × I | Why current residual L × I remains | Proposed next action and validation |
|---|---|---|---|
| RSK-001 database account compromise, AST-001 | 4 × 5 = 20. Privileged credentials have substantial exposure and a database compromise could expose restricted customer records at scale. | 3 × 5 = 15. Named accounts and partial MFA reduce opportunity but uncovered accounts remain. Impact stays 5 because data sensitivity is unchanged. | Enforce privileged MFA, inspect all admin identities and approved exceptions. A lower likelihood (e.g., 1) is a hypothesis only; require verified coverage and access review. |
| RSK-005 ransomware, AST-005 | 4 × 5 = 20. Many endpoints create exposure through attachments and downloads. Broad encryption could interrupt staff and service operations. | 3 × 4 = 12. Endpoint detection is incomplete; cloud storage could limit data loss, but recovery proof is absent. If recovery is not validated, impact 5 remains a defensible conservative alternative (15). | Reconcile endpoint agents against inventory, sample recovery and isolation. Target 2 × 4 = 8 only after evidence and owner review. |
| RSK-008 restore failure, AST-008 | 4 × 5 = 20. Untested recovery creates credible failure exposure; a failed critical restore could prolong service outage. | 3 × 5 = 15. Snapshots lower assumed probability; untested restore capability leaves maximum impact. If backup job success records are absent, retain L4 as a conservative sensitivity. | Observe a representative restore, reconcile data integrity, compare elapsed time and recovery point to approved objectives. Run a file-level practice test separately. |
| RSK-015 production server exploitation, AST-015 | 5 × 5 = 25. The exercise assumes exposed, unpatched services and possible severe service/data consequences. L5 (over 80% over 12 months) is unverified and must be challenged with exposure and threat evidence. | 4 × 5 = 20. Scans and firewall restrictions reduce estimated opportunity, but the backlog leaves material exposure. | Escalate immediately, verify exposed assets and remediate according to risk, rescan. Even L3 would yield 15 and require treatment. Align ACT-015 with CAPA-002 or document their different milestones. |
| RSK-019 production records in test, AST-019 | 4 × 5 = 20. Copying real data into a lower environment creates plausible broad disclosure of sensitive records. | 3 × 5 = 15. Separate accounts limit reach but do not prevent copying. Impact remains severe while sensitive data remains available. | Prohibit unapproved production copies, inventory test datasets and check synthetic/masked data, separation and access. A target L1 is contingent on verified enforcement. |

## Control reference review

I checked the control identifiers and their general intent against the public BIS Annex A reference (Table A.1, pages 20–21 of the PDF) and ISO's standard overview. This is a reference check, not a licensed full-standard conformity assessment. The mappings below are original, risk-specific suggestions for owner review.

| Risk | Existing primary reference | Proposed additional reference | Reason |
|---|---|---|---|
| RSK-001 | A.8.5 | A.8.2 | Privileged access scope and sign-in assurance must both be addressed. |
| RSK-005 | A.8.7 | A.8.1, A.8.13 | Endpoint coverage, malware prevention and recoverability are distinct concerns. |
| RSK-008 | A.8.13 | A.8.14 | Backup restoration and redundancy address different availability failures. |
| RSK-015 | A.8.8 | A.8.9 | Patch governance and secure configuration complement each other. |
| RSK-019 | A.8.11 | A.8.33, A.8.31 | Test-information protection is the most direct additional mapping, with masking and environment separation supporting it. |

References:
- [ISO/IEC 27001:2022 official overview](https://www.iso.org/standard/27001)
- [BIS IS/ISO/IEC 27001:2022 reference, Annex A](https://www.services.bis.gov.in/tmp/LITD23420436_29122022_1.pdf#page=20)
- [BIS reference, later technological controls](https://www.services.bis.gov.in/tmp/LITD23420436_29122022_1.pdf#page=21)

## Findings and recommendations

1. Prioritize RSK-015 because it is the only critical residual risk. Confirm exposure and action timing before claiming remediation.
2. Treat privileged identity and test-data protection as next priorities. Do not mark a control complete from a draft policy.
3. Collect evidence for the 69 unassessed applicable controls; distinguish missing evidence from confirmed control failure.
4. Resolve the restore action timing: immediate restore drill in the first 30 days and the recurring quarterly program by the later CAPA milestone; confirm and document owner agreement.
5. Reassess the risk register only after the controls operate and evidence is reviewed; maintain the dated baseline for comparison.

## Learning reflection (for learner completion)

- Which one of the five ratings would you change and why?
- What evidence from your own authorized lab can support the proposed treatment?
- Which controls would you test first, and what would be your pass/fail criteria?
- Date, learner decision and supporting rationale: **Pending learner input.**
