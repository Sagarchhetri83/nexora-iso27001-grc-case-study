"""Local training exercise: restore a synthetic customer record and verify integrity."""
import hashlib
import json
import shutil
import tempfile
from pathlib import Path

def sha256(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

with tempfile.TemporaryDirectory(prefix="nexora-lab-") as root:
    root = Path(root)
    source = root / "synthetic-record.csv"
    backup = root / "backup.csv"
    recovered = root / "restored.csv"
    source.write_text("customer_id,service_status\nDEMO-0001,active\nDEMO-0002,inactive\n", encoding="utf-8")
    original_hash = sha256(source)
    shutil.copy2(source, backup)
    source.unlink()
    assert not source.exists()
    shutil.copy2(backup, recovered)
    restored_hash = sha256(recovered)
    tampered = root / "tampered.csv"
    tampered.write_bytes(recovered.read_bytes() + b"DEMO-0003,active\n")
    result = {
        "exercise": "EVD-LAB-001",
        "provenance": "Executed in isolated local workspace with two fictional records; no real Nexora or user VM data.",
        "original_sha256": original_hash,
        "restored_sha256": restored_hash,
        "restored_matches_original": restored_hash == original_hash,
        "tampered_sha256": sha256(tampered),
        "tamper_detected": sha256(tampered) != original_hash,
        "limitations": "File-level exercise only. Does not establish production backup coverage, retention, AWS RTO/RPO, or control effectiveness."
    }
    print(json.dumps(result, indent=2))
    assert result["restored_matches_original"] and result["tamper_detected"]
