# Database

The database is organized by lifecycle state so that provisional, authoritative, and derived material cannot be confused.

## Ingest lifecycle

```text
Research / Ingest
       ↓
    Staging
       ↓
   Validation
       ↓
 Canonical YAML
       ↓
Derived Explorer Dataset
       ↓
     Website
```

1. **Research / Ingest** — collect source material and candidate facts in `research/`, `sources/`, or an ingest workspace. Nothing is canonical at this stage.
2. **Staging** — normalize candidate records in `database/staging/`. Incomplete fields, unresolved identities, and review notes are expected here.
3. **Validation** — check staged records against the schemas in `database/schema/`, methodology rules, source requirements, identifiers, and cross-record consistency. Record QA evidence in `database/audits/` where appropriate.
4. **Canonical YAML** — after review, promote accepted records to `database/source/`. These YAML files are the authoritative database.
5. **Derived Explorer Dataset** — reproducibly transform canonical YAML into application-ready output in `database/generated/`. Never hand-edit generated output.
6. **Website** — publish only derived, validated output. The website is a consumer, not a database authoring surface.

## Directory responsibilities

- `legacy/` — immutable pre-canonical datasets retained as migration inputs and history; imported files must remain unchanged
- `source/` — future or current canonical migrated YAML records after review and approval
- `staging/` — provisional ingest and normalization work
- `schema/` — machine-readable schemas and validation rules
- `migrations/` — ordered, reproducible transformations of canonical formats or data
- `generated/` — reproducible product outputs derived from canonical data for the Explorer and other consumers
- `audits/` — validation reports, QA evidence, and release checks

## Migration boundary

No legacy Obsidian database has been imported, transformed, or modified by this setup. When an exact legacy source becomes available, place its unchanged snapshot in `database/legacy/`. Treat that snapshot as immutable migration input and history, not as canonical data. A future migration should be designed, reviewed, and executed separately, with source snapshots and audit evidence preserved; approved migrated YAML belongs in `database/source/`.
