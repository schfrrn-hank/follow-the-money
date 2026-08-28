# Consolidated P-16 + P-17 validator sync — implementation report

**Status:** IMPLEMENTED AND TESTED

**Date:** 2026-08-28

**Authority:** `database/migrations/P16_VALIDATOR_IMPLEMENTATION_SPEC.md`

**Boundary:** validator and tests only; no Methodology, frozen-schema, adjudicated-record or source change

## A. Implementation summary

The migration gate now implements P-16's strict Vehicle-specific R12 sequence from B2.3 support only.
It reports stable, distinct failures for missing qualifying path, missing Vehicle entity, failed entity
match and missing structurally valid directional evidence. Endpoint matching proves party identity only;
the gate describes evidence as present for human adjudication and does not decide directionality.

The gate also implements P-17 structural validation for authored
`attributable_to_specific_engine` states: identified separate return form, canonical engine, allowed
link basis, resolvable return evidence, matching authored economic-support engine and non-empty
attribution basis. It does not parse prose, infer exclusivity or merge return/payment relationships.

## B–C. Validator and test files

- Validator changed: `database/schema/v1_migration_gate.py`
- Test file added: `database/schema/tests/test_p16_p17_validator.py`

## D. P-16 implementation result

Implemented:

- B2.3-only support resolution; B2.2 precedence removed.
- Existence Legs and structurally valid P-14/P-07 allocations are the only eligible paths.
- Null/unresolved `vehicle_entity` no longer skips R12 when B2.4 is `met`.
- Entity match checks all eligible paths without list-order precedence.
- Directional evidence is a separate cumulative structural check.
- B2.4 `unresolved` remains representable and does not trigger R12.
- Mechanisms remain exempt from Vehicle-specific R12.
- P-13 relationship labels are not changed.

## E. P-17 implementation result

Implemented stable structural errors:

- `R9_RETURN_FORM_MISSING`
- `R9_ENGINE_MISSING`
- `R9_LINK_BASIS_INVALID`
- `R9_ATTRIBUTION_SUPPORT_MISSING`
- `R9_RETURN_FORMS_MERGED` where multiple forms are explicitly represented in one item

The structural support check requires a non-empty attribution basis, resolved Investor Return Legs with
valid evidence pointers, and the same canonical engine authored in `economic_support` with resolved Legs.
This is support present for human adjudication, not machine proof of either P-17 evidentiary limb.

## F. Governed P-16 test results

| ID | Purpose | Result | Actual validator behaviour |
|---|---|---|---|
| P16-01 | Null Vehicle entity with B2.4 met | PASS | Emits `R12_MISSING_VEHICLE_ENTITY`. |
| P16-02 | Remove B2.2-first precedence | PASS | Emits `R12_MISSING_QUALIFYING_PATH`; B2.2 is not fallback. |
| P16-03 | Entity matches only B2.2 Leg | PASS | Rejects path as ineligible with `R12_MISSING_QUALIFYING_PATH`. |
| P16-04 | Vehicle entity matches no eligible B2.3 Leg | PASS | Emits `R12_ENTITY_MATCH_FAILED` with entity and checked refs. |
| P16-05 | Endpoint match but empty B2.4 evidence | PASS | Emits `R12_DIRECTIONAL_EVIDENCE_MISSING`. |
| P16-06 | Evidence describes party status only | PASS | Structural presence passes; validator makes no semantic/directional proof claim; human review remains required. |
| P16-07 | Only later B2.3 support matches | PASS | Checks all supports and passes independent of order. |
| P16-08 | F-121-style existence path | PASS | Existence Leg + entity match + separate evidence validates cleanly. |
| P16-09 | Terms/none/unclear cited by B2.3 | PASS | Emits R11 and `R12_MISSING_QUALIFYING_PATH`; P-13 is preserved. |
| P16-10 | Valid designated allocation | PASS | Accepts valid P-14/P-07 allocation as non-Leg path; creates no endpoint/Payer. |
| P16-11 | Allocation antecedent/boundary invalid | PASS | Emits R19 and treats allocation as R12-ineligible. |
| P16-12 | Allocation with no Vehicle entity | PASS | Emits `R12_MISSING_VEHICLE_ENTITY`; no synthetic endpoint. |
| P16-13 | Mechanism candidate | PASS | No Vehicle-specific R12 error. |
| P16-14 | B2.4 unresolved with null entity/path | PASS | Preserves unresolved state; emits no R12 error. |
| P16-15 | F-73 adjudicated vector | PASS | `met/met/met/unresolved` with authored `unresolved` verdict validates; never derives qualifies. |
| P16-16 | Existing non-R12 behaviour | PASS | Unchanged R6 regression fixture still emits R6 as expected. |

## G. Governed P-17 test results

| ID | Purpose | Result | Actual validator behaviour |
|---|---|---|---|
| P17-01 | F-10 variable coupon | PASS | Governed `outcome_linked_payment` / `carbon_payment` / `instrument_mechanics` structure validates. |
| P17-02 | Separate fixed coupon | PASS | Separate `coupon` / general-economics item remains valid and unmerged. |
| P17-03 | Missing/unresolved return form | PASS | Emits `R9_RETURN_FORM_MISSING`. |
| P17-04 | Missing engine | PASS | Emits `R9_ENGINE_MISSING`. |
| P17-05 | Disallowed link basis | PASS | Emits `R9_LINK_BASIS_INVALID`. |
| P17-06 | Metric indexation alone | PASS | Validator performs no prose semantics and makes no proof claim; human adjudication must reject insufficient substance. |
| P17-07 | Nature revenue without affirmative basis | PASS | Empty structural attribution basis emits `R9_ATTRIBUTION_SUPPORT_MISSING`. |
| P17-08 | No other observed engine | PASS | Does not manufacture attribution or exclusivity. |
| P17-09 | Explicitly merged fixed/variable forms | PASS | Emits `R9_RETURN_FORMS_MERGED` (and ordinary vocabulary consequences). |
| P17-10 | Payment and Investor Return separation | PASS | Distinct engine-receipt and capital-return Legs remain distinct and validate. |
| P17-11 | Non-specific governed states | PASS | Unresolved/no-financial-return cases remain unchanged; no P-17 state is manufactured. |

Command result: `Ran 27 tests ... OK`.

## H. Pre-existing regression results

No pre-existing automated test files were present under the repository's validator area. Test discovery now
runs the 27 governed tests and reports all PASS.

The pre-existing default pilot fixture was also run unchanged. It reports five expected new P-16 findings:

- F-134 — `R12_MISSING_QUALIFYING_PATH`
- F-04#MSLF2 — `R12_MISSING_QUALIFYING_PATH`
- F-116 — `R12_MISSING_QUALIFYING_PATH`
- F-108 — `R12_MISSING_QUALIFYING_PATH`
- F-82#fund-i — `R12_MISSING_QUALIFYING_PATH`

These are historical pilot representations with B2.4 `met` but no eligible B2.3 path under P-16. They are
expected governed failures, not unrelated regressions and not current Batch-1 construction inputs.

## I. Batch-1 reality check (not G3)

| Input | Result | Classification |
|---|---|---|
| `database/staging/batch_01_adjudicated.yaml` | 0 violations | Current partial adjudicated staging passes. F-121 and F-128 pass their governed paths; unresolved B2.4 records remain representable. |
| `database/staging/batch_01_f03_post_review_canonical_d.yaml` | 0 violations | F-03 governed unresolved state remains valid. |
| `database/staging/batch_01_fr1.yaml` | 1 violation | Expected historical/pre-adjudication F-73 failure: `R12_MISSING_VEHICLE_ENTITY`. F-10's actual authored P-17 structure passes. |

Expected failures/unresolved states: F-73's superseded FR-1 B2.4-met/null-entity state fails; current F-03,
F-37 and held-out/unresolved states do not receive forced R12 failures. F-114 remains a held-out
relationship observation rather than a validated Object.

Unexpected validator failures: none.

## J. Unexpected failures or representation problems

No unexpected failure was found. The current partial adjudicated file does not yet contain F-10 as a
constructed adjudicated Object; therefore the actual FR-1 F-10 representation and the governed fixture were
used to verify P-17 structure. This is a construction-state fact, not a validator or architecture defect.

## K. Normative or architecture contradiction

None exposed. The existing architecture supports structural presence checks only for directional evidence
and the two P-17 evidentiary limbs. The validator deliberately does not perform the human semantic judgement.

## L. Exact files changed

1. `database/schema/v1_migration_gate.py`
2. `database/schema/tests/test_p16_p17_validator.py`
3. `database/migrations/P16_P17_VALIDATOR_SYNC_REPORT.md`

## M. Branch / commit

Branch: `implementation/p16-p17-validator-sync-2026-08-28`

Commit: recorded in the final handoff after commit creation.

Not pushed pending 01 Database & Schema review.

## N. Recommendation

**READY FOR FULL BATCH-1 CONSTRUCTION.**

This recommendation concerns validator readiness only. It does not run G3, promote any record, authorise
Batch 2 or override any remaining record-level empirical blocker.
