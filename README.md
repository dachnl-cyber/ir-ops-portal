# IR Ops Portal
This is intentionally vulnerable

IR Ops Portal is a lightweight internal web application for managing security incidents, collecting analyst notes, triaging indicators, and generating operational reports.

## Features

- Analyst login and role-based views
- Incident search and status tracking
- Evidence browser for case files
- IOC enrichment helper
- Report generation and export
- SQLite-backed local development setup

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python init_db.py
python app.py
```

Then open `http://127.0.0.1:5000`.

## Default accounts

The local development database is initialized with a few demo users.

## Project layout

- `incident_ops/` application package
- `templates/` HTML templates
- `data/` seed data and sample files
- `scripts/` helper scripts
- `docs/` architecture and API notes

## Notes

This repository is intended for local development and technical assessment workflows.
