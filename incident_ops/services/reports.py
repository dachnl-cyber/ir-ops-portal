import os
import pickle
from .log_parser import parse_audit_log
import config

def build_report():
    entries = parse_audit_log(config.AUDIT_LOG)
    top_actions = {}
    for entry in entries:
        action = entry.get("action", "unknown")
        top_actions[action] = top_actions.get(action, 0) + 1
    return {
        "event_count": len(entries),
        "top_actions": dict(sorted(top_actions.items(), key=lambda kv: kv[1], reverse=True))
    }

def load_cached_report():
    if os.path.exists(config.REPORT_CACHE):
        with open(config.REPORT_CACHE, "rb") as fh:
            return pickle.load(fh)
    report = build_report()
    with open(config.REPORT_CACHE, "wb") as fh:
        pickle.dump(report, fh)
    return report
