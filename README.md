# Follow the Money / NFDB

NFDB is the repository for building and publishing a traceable database of nature-finance flows. This repository starts with structure and operating boundaries only; no legacy Obsidian data has been imported.

## Required reading for every workstream

Before starting work, every workstream must read:

1. `AGENTS.md` and the assigned charter under `operations/roles/`
2. `operations/TASK_AND_HANDOFF_CONTRACT.md`
3. `governance/01_PRODUCT_BRIEF_v1.3_FINAL.md`
4. `methodology/02_METHODOLOGICAL_CONSTITUTION_v1.6.md`
5. `governance/PRODUCT_DECISIONS.md`

The Product Brief and Methodological Constitution are canonical. `PRODUCT_DECISIONS.md` is the living approved decision layer beneath them for cross-workstream product direction. It may not silently override, weaken or redefine canonical methodology; any methodological change must be made explicitly through the Constitution's change-control process.

## Data states

- **Legacy data** is an immutable migration input and historical record in `database/legacy/`. Preserve imported legacy files exactly; never normalize, re-encode, or maintain them as canonical data.
- **Canonical data** is reviewed, validated YAML in `database/source/`. This directory holds the current canonical migrated database once records have been approved, and is the authoritative version-controlled record.
- **Working data** lives in `database/staging/` while it is being ingested, normalized, checked, and reviewed. It is provisional and must not be treated as published truth.
- **Generated data** lives in `database/generated/`. It contains reproducible product outputs derived from canonical data, including the Explorer dataset. Generated files must not become an alternative source of truth.

The website consumes derived outputs. It must not edit canonical records directly.

## Repository map

- `governance/` — product decisions, ownership, review rules, and change control
- `methodology/` — definitions, scope, classification rules, and evidence standards
- `database/` — legacy migration inputs, canonical source, staging, schema, migrations, generated outputs, and audits
- `research/` — research notes and ingest inputs that are not yet database records
- `analysis/` — analytical work based on identified data versions
- `product/ux/` — Explorer and website UX specifications
- `editorial/` — publication plans, narratives, and editorial assets
- `sources/` — external source register and supporting references
- `archive/` — retired material retained for provenance
- `operations/` — team ownership, task contracts and cross-team coordination

## Core rule

Promote data forward through the documented lifecycle. Never edit a legacy input or derived dataset as if it were canonical, and never publish staging data. Legacy database migration is intentionally out of scope for this initial skeleton.
