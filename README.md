# Follow the Money / NFDB

NFDB is the repository for building and publishing a traceable database of nature-finance flows. This repository starts with structure and operating boundaries only; no legacy Obsidian data has been imported.

## Data states

- **Canonical data** is reviewed, validated YAML in `database/source/`. It is the authoritative version-controlled record.
- **Working data** lives in `database/staging/` while it is being ingested, normalized, checked, and reviewed. It is provisional and must not be treated as published truth.
- **Generated data** lives in `database/generated/`. It is reproducible output derived from canonical data, including the Explorer dataset. Generated files must not become an alternative source of truth.

The website consumes derived outputs. It must not edit canonical records directly.

## Repository map

- `governance/` — product decisions, ownership, review rules, and change control
- `methodology/` — definitions, scope, classification rules, and evidence standards
- `database/` — source, staging, schema, migrations, generated outputs, and audits
- `research/` — research notes and ingest inputs that are not yet database records
- `analysis/` — analytical work based on identified data versions
- `product/ux/` — Explorer and website UX specifications
- `editorial/` — publication plans, narratives, and editorial assets
- `sources/` — external source register and supporting references
- `archive/` — retired material retained for provenance

## Core rule

Promote data forward through the documented lifecycle. Never edit a derived dataset as if it were canonical, and never publish staging data. Legacy database migration is intentionally out of scope for this initial skeleton.
