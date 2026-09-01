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

Two legacy sources are imported as immutable snapshots in `database/legacy/` and neither has been transformed or modified in place: `nature_funds_register.yaml.md` (134 records) and `enabler_markets_register.yaml.md` (23 records, imported under P-08). They are migration input and history, never canonical data. See `database/legacy/README.md` for their terms.

`database/source/` is not empty. It contains the approved canonical Batch 1 and Batch 2 datasets in `source/batch_01_adjudicated.yaml` and `source/batch_02_adjudicated.yaml`.

## Current state of the V1 migration

| Artefact | Where | Status |
|---|---|---|
| Minimum V1 Model | `schema/MINIMUM_V1_MODEL_v1.0.md` | retained `_v1.0` filename; **FROZEN internal v1.2** |
| V1 Coding Manual | `schema/V1_CODING_MANUAL_v1.0.md` | retained `_v1.0` filename; **FROZEN internal v1.2** |
| Migration gate | `schema/v1_migration_gate.py` | **MANDATORY** — no record enters canonical data without a clean run |
| Active production baseline | `migrations/V1_PRODUCTION_BASELINE_FREEZE_P19_P23.md` | **FROZEN AND ACTIVE** — P-19 semantic lineage with unique P-01…P-23 governance identity and immutable predecessors |
| QA protocol | `migrations/V1_MIGRATION_QA_PROTOCOL.md` | mandatory |
| Migration plan | `migrations/V1_MIGRATION_PLAN.md` | v1.0 |
| Pilot data | `staging/v1_pilot_reencoded.yaml` | **NON-CANONICAL, DO NOT PUBLISH** — a deliberately adversarial 16-record selection; no corpus count may be inferred from it |

Everything in `audits/` prefixed `v1_pilot_` is a dated record of a pilot iteration, not a current specification.
