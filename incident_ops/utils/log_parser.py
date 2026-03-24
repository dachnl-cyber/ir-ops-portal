def parse_audit_log(path: str):
    entries = []
    with open(path, "r", encoding="utf-8", errors="ignore") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split("|")
            if len(parts) != 5:
                continue
            ts, actor, action, target, src = parts
            entries.append(
                {
                    "timestamp": ts,
                    "actor": actor,
                    "action": action,
                    "target": target,
                    "src_ip": src,
                }
            )
    return entries
