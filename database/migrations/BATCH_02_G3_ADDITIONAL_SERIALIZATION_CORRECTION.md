# Batch 2 — additional G3 serialization correction

**Date:** 2026-08-28

**Branch:** `correction/batch-02-g3-yaml-serialization-2026-08-28`

**Input finding:** `database/migrations/BATCH_02_G3_RERUN_CONSISTENCY_REVIEW.md` at `48e951c`

## Scope and result

Exactly six additional comma-driven inline-YAML serialization defects were repaired by quoting their
already-intended scalar values:

- `F-04-L2.to_entity.class_basis`
- `F-09#restore-2021.designated_allocation.basis`
- `F-09#restore-2021.designated_allocation.nature_object`
- `F-09#restore-2023.designated_allocation.basis`
- `F-09#restore-2023.designated_allocation.nature_object`
- `F-11-L4.payer.basis`

For each item, the pre-correction parsed scalar head was joined with its accidental null-valued key
fragment using the original comma and space. The reconstructed value matched the post-correction parsed
scalar exactly in all six cases.

A recursive parsed-structure scan found zero remaining mapping keys containing prose punctuation or
spaces. All eleven Object qualification payloads are unchanged. Counts remain 11 Objects, 2
rejected/entity-only candidates, 21 Entities and 24 Legs.

No semantic content, adjudication, evidence pointer, lifecycle state, Nature Relationship, payment
classification, Investor Return treatment, schema, Methodology, Product Decision, validator semantic or
frozen-baseline component was changed.

