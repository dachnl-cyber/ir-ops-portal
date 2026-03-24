# API Notes

## GET /api/enrich

Query params:
- `value`: indicator value
- `source`: optional override URL for enrichment feed

Returns a JSON document with basic confidence and tag metadata.

## GET /api/audit

Returns parsed audit entries for admin users.

## GET /admin/export

Returns all incidents as JSON for operational export workflows.
