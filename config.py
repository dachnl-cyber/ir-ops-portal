import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
INSTANCE_DIR = BASE_DIR / "instance"
INSTANCE_DIR.mkdir(exist_ok=True)

SECRET_KEY = os.environ.get("IR_SECRET_KEY", "dev-secret-key-change-me")
DATABASE_PATH = os.environ.get("IR_DB_PATH", str(INSTANCE_DIR / "ir_ops.db"))
REPORT_CACHE = os.environ.get("IR_REPORT_CACHE", str(INSTANCE_DIR / "report_cache.pkl"))
EVIDENCE_ROOT = os.environ.get("IR_EVIDENCE_ROOT", str(DATA_DIR / "evidence"))
AUDIT_LOG = os.environ.get("IR_AUDIT_LOG", str(DATA_DIR / "audit.log"))
DEFAULT_ENRICHMENT_URL = os.environ.get(
    "IR_ENRICHMENT_URL",
    "http://127.0.0.1:5000/internal/threat-feed"
)
