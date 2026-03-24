from pathlib import Path
import config

def read_evidence_file(name: str) -> str:
    target = Path(config.EVIDENCE_ROOT) / name
    return target.read_text(encoding="utf-8", errors="ignore")
