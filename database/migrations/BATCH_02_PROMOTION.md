# Batch 2 — canonical V1 promotion

**Date:** 2026-08-28

**Status:** Product HQ-authorised conditional promotion completed; no new adjudication or research

**Promotion branch:** `implementation/batch-02-canonical-promotion-2026-08-28`

**Canonical dataset:** `database/source/batch_02_adjudicated.yaml`

**Source staging dataset:** `database/staging/batch_02_adjudicated.yaml`

**QA §5 corrective base:** `eec4a1119b2b7f0ac4a7ba41c777caadba5d0420`

**Qualification-scalar correction:** `2ef38c0`

**Additional scalar correction:** `a24840b`

**Final G3 governance commit:** `3101e2d`

**Frozen V1 Production Baseline:** `22912c2f9712513c3daab2468bebb05b0278e74a`

## Promotion boundary

This promotion is a lifecycle state transition from the G3-approved staging data to the canonical V1
data layer. It performs no research, adjudication or substantive recoding and changes no Methodology,
schema, Product Decision, validator rule or frozen-baseline component.

The canonical parsed payload is identical to the staging payload after excluding promotion-only
metadata. The canonical file adds only:

- a canonical-status header;
- `batch.information_state`;
- `batch.promotion_status`; and
- `batch.promotion_provenance`.

All Objects, rejected/entity-only candidates, Entities, Legs, evidence pointers, qualification states,
unresolved states, amounts, lifecycle states, P-13 Nature Relationships, P-14 allocation boundaries,
Payer classifications and P-17 Investor Return representations are unchanged.

## Verification

```text
python3 database/schema/v1_migration_gate.py database/source/batch_02_adjudicated.yaml
objects: 11   rejected/entity-only: 2   entities: 21   legs: 24   evidence pointers: 70
0 violations of implemented validation rules.

python3 -m unittest database.schema.tests.test_p16_p17_validator -v
Ran 27 tests
OK
```

Parsed substantive identity after removing promotion-only metadata: **PASS**.

SHA-256:

- staging: `2dcd6aa84d80cd7ab346933dea8c3bcab1eaa885b6209af56a68ebe80953f861`
- canonical: `5b4f9284dc51f11bcb454faa2775528a5fbecc047b351a674fb5ef4c25799922`

Canonical counts:

- legacy records: 12
- Objects: 11
- rejected/entity-only candidates: 2
- Entities: 21
- Legs: 24
- evidence pointers: 70

## Decision

**BATCH 2: PROMOTED**

Batch 3 was not begun. F-10 Publication Readiness is the next authorised task.

