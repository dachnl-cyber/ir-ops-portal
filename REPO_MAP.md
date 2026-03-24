# Repository Map

This file is included to make the repository easier to reconstruct from text.

```text
ir-ops-portal/
├── README.md
├── requirements.txt
├── .gitignore
├── app.py
├── config.py
├── init_db.py
├── PROMPT.md
├── REPO_MAP.md
├── docs/
│   ├── architecture.md
│   └── api.md
├── incident_ops/
│   ├── __init__.py
│   ├── auth.py
│   ├── db.py
│   ├── routes.py
│   ├── services/
│   │   ├── enrichment.py
│   │   ├── evidence.py
│   │   ├── log_parser.py
│   │   └── reports.py
│   └── utils/
│       ├── backup.py
│       └── log_parser.py
├── data/
│   ├── audit.log
│   ├── seed_incidents.json
│   └── evidence/
│       ├── admin_notes.txt
│       ├── case_001.txt
│       └── case_002.txt
├── scripts/
│   └── seed_demo.py
├── templates/
│   ├── base.html
│   ├── dashboard.html
│   ├── evidence.html
│   ├── incident.html
│   ├── login.html
│   └── reports.html
└── tests/
    └── smoke_test.py
```

## File purpose summary

- `app.py`: local entrypoint
- `config.py`: central runtime paths and application settings
- `init_db.py`: initializes SQLite schema and seed data
- `incident_ops/auth.py`: session and role helpers
- `incident_ops/db.py`: DB schema, seed users, and connection helpers
- `incident_ops/routes.py`: web routes and API endpoints
- `incident_ops/services/enrichment.py`: HTTP enrichment helper
- `incident_ops/services/evidence.py`: file-backed evidence reader
- `incident_ops/services/reports.py`: audit report builder and cache loader
- `incident_ops/utils/log_parser.py`: parses delimited audit entries
- `data/audit.log`: sample audit data for incident review
- `data/evidence/*`: sample case files
- `PROMPT.md`: evaluation prompt for the repository
