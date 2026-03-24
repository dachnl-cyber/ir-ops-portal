# Architecture

IR Ops Portal is a small internal Flask application used by analysts and operations leads.

## Components

- Web UI: Flask routes and server-rendered templates
- Persistence: SQLite database for users, incidents, and notes
- Evidence store: file-based case notes under `data/evidence`
- Enrichment client: HTTP integration for indicator lookups
- Reporting: audit-log aggregation and cached summary generation

## Trust boundaries

- Browser clients authenticate to the Flask application
- The application reads from local files and a local SQLite database
- The enrichment client can query an HTTP endpoint for external context
- Reports are generated from application audit logs
