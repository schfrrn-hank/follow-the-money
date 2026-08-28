# Batch 2 — G3 cross-record consistency review

**Date:** 2026-08-28

**Review branch:** `review/batch-02-g3-consistency-2026-08-28`

**Corrected staging base:** `correction/batch-02-qa5-re-review-2026-08-28` at
`eec4a1119b2b7f0ac4a7ba41c777caadba5d0420`

**Frozen V1 Production Baseline:** `22912c2f9712513c3daab2468bebb05b0278e74a`

**Scope:** complete `database/staging/batch_02_adjudicated.yaml`; frozen V1 Production Baseline;
mandatory Migration QA Protocol; approved B2-A1–B2-A7 adjudications; P-14.6 and QA §5 corrective
review.

**Boundary:** cross-record consistency and drift review only. No new research, substantive
adjudication, promotion, canonical modification, schema/Methodology/validator change, Batch 3 or
Website/UX implementation.

## 1. Verdict

**G3 FAIL — BATCH-2-LOCAL CORRECTIVE ISSUE; STOP FOR PRODUCT HQ**

The corrected staging file is not safe to promote because eleven governed qualification `basis`
sentences are not preserved as scalar values after YAML parsing. Commas inside inline flow mappings
terminate the unquoted `basis` scalar, and the remainder of each sentence is parsed as one or more
unexpected mapping keys with null values.

This is a reproducibility / encoding-quality defect. It is not an empirical V1 representation failure,
does not reopen B2-A1–B2-A7, and does not supply a basis to change any qualification or unresolved
state. The issue is mechanically correctable by quoting or block-formatting the already-governed basis
sentences, but the authorised non-PASS stop condition applies before any correction or promotion.

## 2. Machine gate and governed tests

```text
python3 database/schema/v1_migration_gate.py database/staging/batch_02_adjudicated.yaml
objects: 11   rejected/entity-only: 2   entities: 21   legs: 24   evidence pointers: 70
0 violations of implemented validation rules.

python3 -m unittest database.schema.tests.test_p16_p17_validator -v
Ran 27 tests
OK
```

The machine result is only a floor. In this case it did not reject unexpected keys inside qualification
condition mappings and therefore did not detect the semantic truncation.

## 3. Blocking findings

| Object | Qualification condition | Parsed defect |
|---|---|---|
| `F-02#fund` | B2.3 | sentence tail after “thematic buyout exposure” becomes an unexpected key |
| `F-04#mslf2` | B2.3 | three sentence fragments become unexpected keys |
| `F-05#gaia` | B2.3 | sentence tail after “environmental science” becomes an unexpected key |
| `F-08#strategy` | B2.1 | unresolved legal-boundary sentence tail becomes an unexpected key |
| `F-08#strategy` | B2.3 | two sentence fragments become unexpected keys |
| `F-09#restore-2021` | B2.3 | allocation-basis sentence tail becomes an unexpected key |
| `F-09#restore-2023` | B2.3 | allocation-basis sentence tail becomes an unexpected key |
| `F-11#wcb` | B2.2 | relationship-separation sentence tail becomes an unexpected key |
| `F-12#amazon-reforestation-fund` | B2.2 | counterparty/recipient limitation becomes an unexpected key |
| `F-12#amazon-reforestation-fund` | B2.3 | fund-attribution limitation becomes an unexpected key |
| `F-12#amazon-reforestation-fund` | B2.4 | recipient/organiser limitation becomes an unexpected key |

The affected YAML source lines are 103, 122, 154, 215, 217, 237, 258, 277 and 353–355 in the
G3-reviewed staging file.

## 4. Scope and baseline impact check

The same structural check was run against canonical
`database/source/batch_01_adjudicated.yaml`. No qualification condition contained unexpected parsed
keys. The observed data defect is therefore Batch-2-local and does not itself undermine the canonical
Batch-1 payload.

The validator coverage gap is recorded as a governance observation only. The frozen validator was not
changed, and this G3 does not propose or authorise a baseline change.

## 5. Other G3 areas

The mandatory validator and P-16/P-17 suite passed, and preliminary cross-record inspection did not
identify an empirical representation failure. A final PASS was not issued for Object boundaries,
Entity boundaries, Leg semantics, P-13, lifecycle/realisation, Economic Source, Payer versus Capital
Provider, Investor Return, P-17 attribution, P-14 designated allocation, qualification, unresolved
states, rejected/entity-only dispositions, evidence pointers, omitted economically material
relationships or over-encoding because the blocking serialization defect prevents approval of the
staging record as the exact governed state.

## 6. Decision and stop state

- **Promotion:** not performed.
- **Canonical Batch 2:** not created.
- **F-10 Publication Readiness Review:** not performed.
- **Batch 3:** not begun.
- **Website/UX:** not implemented.
- **Empirical V1 representation failure:** none observed.
- **Product HQ action required:** authorise or direct the mechanical preservation correction and a new
  G3 run.
