# Batch 2 — G3 cross-record consistency review rerun

**Date:** 2026-08-28

**Review branch:** `correction/batch-02-g3-yaml-serialization-2026-08-28`

**Corrected staging commit:** `2ef38c0` (`database: preserve Batch-2 qualification basis scalars`)

**Frozen V1 Production Baseline:** `22912c2f9712513c3daab2468bebb05b0278e74a`

**Scope:** fresh G3 review of `database/staging/batch_02_adjudicated.yaml` after the exactly
authorised eleven qualification-basis serialization corrections.

## 1. Verdict

**G3 FAIL — ADDITIONAL BATCH-2-LOCAL MECHANICAL SERIALIZATION DEFECTS; STOP FOR PRODUCT HQ**

The eleven authorised qualification-basis corrections are exact and mechanically valid. The fresh
whole-file semantic scan nevertheless found six additional comma-driven YAML flow-mapping defects
outside the authorised correction scope. The staging file therefore still does not parse as the full
intended governed content and cannot be promoted.

This is a Batch-2-local encoding-quality defect, not an empirical V1 representation failure. It does not
reopen adjudication, Methodology, schema, Product Decisions, validator semantics or canonical Batch 1.

## 2. Corrected-state gate results

```text
python3 database/schema/v1_migration_gate.py database/staging/batch_02_adjudicated.yaml
objects: 11   rejected/entity-only: 2   entities: 21   legs: 24   evidence pointers: 70
0 violations of implemented validation rules.

python3 -m unittest database.schema.tests.test_p16_p17_validator -v
Ran 27 tests
OK
```

All eleven Object qualification verdicts remain unchanged. The eleven authorised qualification
condition mappings now contain exactly `state`, `basis`, `qualification_support` and `evidence`; their
intended basis sentences are preserved exactly.

## 3. New blocking findings

| YAML line | Element | Parsed defect |
|---|---|---|
| 140 | `F-04-L2.to_entity.class_basis` | “agroforestry and sustainable forestry” becomes an unexpected null-valued endpoint key |
| 240 | `F-09#restore-2021.designated_allocation.basis` | “restoration and carbon-removal investments.” becomes an unexpected null-valued allocation key |
| 240 | `F-09#restore-2021.designated_allocation.nature_object` | “ecosystem restoration and carbon removal” becomes an unexpected null-valued allocation key |
| 261 | `F-09#restore-2023.designated_allocation.basis` | “restoration and carbon-removal investments.” becomes an unexpected null-valued allocation key |
| 261 | `F-09#restore-2023.designated_allocation.nature_object` | “ecosystem restoration and carbon removal” becomes an unexpected null-valued allocation key |
| 331 | `F-11-L4.payer.basis` | “not a separate payment for Nature.” becomes an unexpected null-valued payer key |

These findings were detected by recursively scanning the parsed staging payload for mapping keys that
contain prose punctuation or spaces, then tracing each key to its inline-flow source scalar. The frozen
machine gate does not reject these unexpected nested keys.

## 4. Scope and stop state

The six defects are mechanically correctable by scalar quoting, but they were not among the exactly
eleven corrections authorised by Product HQ. No attempt was made to correct them.

- **G3:** FAIL.
- **Promotion:** not performed.
- **Canonical Batch 2:** not created.
- **F-10 Publication Readiness Review:** not performed.
- **Batch 3:** not begun.
- **Website/UX:** not implemented.
- **Empirical V1 representation failure:** none observed.
- **Product HQ action required:** authorise or direct correction of these six additional serialization
  defects and a further fresh G3 run.

