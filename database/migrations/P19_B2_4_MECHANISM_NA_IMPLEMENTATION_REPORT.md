# P-19 B2.4 Mechanism `not_applicable` — Implementation Report

**Date:** 2026-09-01

**Authority:** Product HQ — `BLK-E23-B24-NA-R1-001`, approved with implementation authority

**Branch:** `governance/b2-4-mechanism-na-v1-6-2026-09-01`

**Pre-implementation ref:** `b23b6f982c747f23eb44472fbcadc139ec7999c8`

**Result:** `PASS — READY FOR SUCCESSOR BASELINE FREEZE`

## Implemented scope

- Methodological Constitution v1.6;
- Minimum V1 Model internal v1.2 at its governance-retained filename;
- base Coding Manual internal v1.2 at its governance-retained filename;
- Economic Reconstruction Coding Manual Addendum v1.6;
- Product Decision P-19;
- validator semantics `v1.1-p19-b2.4-mechanism-na`;
- governed test suite `v2.0-p19-b2.4-mechanism-na`;
- reproducible canonical/predecessor compatibility verifier.

The approved rule is represented without treating `not_applicable` as
`met`. Normative and validator permission is restricted to B2.4 on a
positively established Mechanism path. B2.1--B2.3, Vehicle B2.4 and
strict P-16/R12 retain their prior semantics.

## Validator implementation

R1 now derives by Object class and governed path:

- Vehicle: B2.1--B2.4 all `met`;
- Mechanism: B2.1--B2.3 all `met`, B2.4 `not_applicable`, and R12M valid.

R1A rejects `not_applicable` on B2.1--B2.3, a Vehicle, an unresolved
Object class or any unauthorised path. It also rejects Mechanism B2.4
`met` as the obsolete machine convention.

R12M requires a positive basis, structurally valid evidence and
resolvable B2.4 support drawn from the same B2.3 path. Machine validation
checks structure and reference integrity; human adjudication remains
responsible for whether evidence actually establishes the common rule
system and organising function.

## Regression result

Command:

```text
PYTHONDONTWRITEBYTECODE=1 python3 -B -m unittest -v database.schema.tests.test_p16_p17_validator
```

Result: **37/37 PASS**.

- 10/10 new B2.4 Mechanism applicability cases pass;
- 16/16 P-16 cases pass;
- 11/11 P-17 cases pass.

The negative suite proves that `not_applicable` fails on B2.1--B2.3,
Vehicles, unresolved classes, missing same-path support, missing basis,
missing evidence and Mechanism paths with unresolved/not-met required
conditions. The positive fixture proves that a valid Mechanism qualifies
with `met/met/met/not_applicable`.

## Complete canonical compatibility

Canonical machine gate:

```text
python3 -B database/schema/v1_migration_gate.py \
  database/source/batch_01_adjudicated.yaml \
  database/source/batch_02_adjudicated.yaml
```

Result:

- Batch 1: 9 Objects, 1 rejected/entity-only record, 0 violations;
- Batch 2: 11 Objects, 2 rejected/entity-only records, 0 violations.

Reproducible predecessor comparison:

```text
python3 -B database/migrations/verify_p19_compatibility.py
```

Result: **PASS**.

- canonical files: 2;
- canonical Objects: 20;
- Vehicles: 19;
- Mechanisms: 0;
- unresolved Object class: 1;
- canonical source bytes unchanged from the pre-implementation ref;
- predecessor/current validator output byte-identical on canonical Batch 1/2;
- existing canonical encoding changes: 0.

Canonical SHA-256:

| File | SHA-256 |
|---|---|
| `database/source/batch_01_adjudicated.yaml` | `63ba7af2e1616daad1054cff89b2885fbd6443d0cb932638582295ce9c6c75ed` |
| `database/source/batch_02_adjudicated.yaml` | `5b4f9284dc51f11bcb454faa2775528a5fbecc047b351a674fb5ef4c25799922` |

## Stop-condition review

- unexpected canonical-data impact: none;
- broader semantic consequence: none observed;
- Object/Leg/Entity architecture change: none;
- Vehicle P-16/R12 change: none;
- canonical data write: none;
- Batch 4: not created;
- canonical promotion/publication: not performed.

## Encoding-set gate

E-23/F-119 remains joined and `BLOCKED_PRESTART` until the successor
baseline freeze is created, validated and activated. No reader session,
source-access manifest or encoding step was started by this implementation.

Batch 3 remains `ADJUDICATION GATE / NOT PROMOTED`.
