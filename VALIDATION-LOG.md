# Validation and practical exercise log

25 December 2026. AI-assisted training exercise. Baseline original documents remain as published.

## Spreadsheet checks

An independent in-memory import of the published workbook was used. Input cells were changed one at a time, recalculated with Artifact Tool, and restored. Observed values were checked in Risk Register, Risk Review Tracker and Executive Dashboard. Desktop Microsoft Excel was not used. No change was saved to the original workbook.

| Test | Temporary change | Expected and observed score | Observed outcome |
|---|---|---|---|
| T01 | RSK-001, L7: 3 → 1 | 15 → 5 | Medium; above-appetite count 18 → 17 |
| T02 | RSK-005, L11: 3 → 2 | 12 → 8 | Medium; 18 → 17 |
| T03 | RSK-008, L14: 3 → 1 | 15 → 5 | Medium; 18 → 17 |
| T04 | RSK-015, L21: 4 → 3 | 20 → 15 | High; count remains 18 |
| T05 | RSK-019, L25: 3 → 1 | 15 → 5 | Medium; 18 → 17 |
| T06–09 | RSK-001 L7: 0, 6, blank, 2.5 | Blank (unscored) | Unassessed; unscored count 1, high/critical count 17 |

All nine checks passed. The five valid test cases also restored the original score and dashboard totals. The full observed results are in [formula-results.json](formula-results.json). These input changes are hypothetical sensitivity checks, not implemented risk reductions.

## EVD-LAB-001 — backup and restore practice (related to RSK-008 / A.8.13)

- Scope: isolated, disposable training directory with two fictional customer IDs.
- Procedure: create source, calculate SHA-256, copy backup, remove source, restore from backup, compare hashes. Deliberately alter another recovered copy and confirm the hash mismatch.
- Acceptance criteria: restored hash matches the original and modified copy is detected.
- Result: both acceptance criteria passed in the local execution. See [script](lab-restore.py) and [captured output](lab-restore-results.json).
- Limitations: this tests basic file recovery and integrity only. It does not verify AWS configuration, business RTO/RPO, operational backups, or a real Nexora control. It also did not run in the learner's Kali/Metasploitable environment.

**Next learner exercise:** run the script independently on your own isolated lab, record the date and output, then explain how a real restore test would measure recovery time, recovery point, access, and evidence retention. Add your own verified evidence. Do not upload actual company/customer data or credentials.
