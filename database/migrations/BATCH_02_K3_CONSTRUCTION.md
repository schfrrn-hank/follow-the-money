# Batch 2 — construction of the adjudicated encoding (K-3)

```
STATUS: COMPLETE STAGING CONSTRUCTION — G1 CLEAN — NOT PROMOTED
```

**Date:** 2026-08-28
**Branch / starting ref:** `migration/batch-02-corpus-2026-08-28` @ `36e7423`
**Owner role / session:** clean non-reader integration owner, `/root/batch02_clean_integration`
**Artefact produced:** `database/staging/batch_02_adjudicated.yaml`

The file is Batch 2's governed record of encoding under QA §9/P-13. It is a staging artefact only. This construction does not perform P-14.6, blind comparison, G3, promotion, new research, baseline modification or Methodology change.

## 1. Information state and inputs

The producing session was post-reconciliation and post-approved-adjudication, and pre-blind-reader-comparison. It did not open, search, inspect, diff or use the Batch-2 blind-reader YAML, blind-reader log, or any blind-reader output/result. It performed no new research and did not open prior pilot encodings.

| Input | Path | Git object |
|---|---|---|
| FR-2 independent encoding | `database/staging/batch_02_fr2.yaml` | `55b6bd2e0463e09c4ebdcffe7f70bc05936a1127` |
| SR-2 independent assessment | `database/staging/batch_02_sr2.yaml` | `d76fb4281b4a0db94515da8b2a2cf1c8db586b85` |
| FR log | `database/migrations/BATCH_02_FR2_LOG.md` | governed repository input |
| SR log | `database/migrations/BATCH_02_SR2_LOG.md` | governed repository input |
| Reconciliation | `database/migrations/BATCH_02_RECONCILIATION.md` | `b552a7b3640cb26cc4a2fa275361fde962303371` |
| Accepted adjudication | Product HQ rulings A1–A7 supplied to this integration owner | recorded below |
| Frozen rules | production baseline, migration plan and QA protocol at the starting ref | unchanged |

Neither reader artefact was modified and neither was treated as canonical by default.

## 2. Construction rule

Elements were resolved in this order: exact reader agreement; non-material reconciliation; accepted adjudication for material disagreement; otherwise explicit unresolved state. No value was completed merely to improve apparent completeness. The approved rulings were applied as follows:

| Ruling | Integrated disposition |
|---|---|
| A1 / F-01 | FR state retained: B2.3 and B2.4 unresolved. Eligibility or thematic policy was not converted into all P-14 antecedents. |
| A2 / F-04 | MSLF2 only. A bounded designated allocation was recorded; B2.3 and B2.4 are met at that evidenced entity/direction boundary. Mirova, MSLF1, full fund capital and downstream economics are excluded. |
| A3 / F-08 | One renamed LO Funds Natural Capital / Circular Economy strategy Object retained. Legal vehicle, sub-fund, share class and qualification remain unresolved; no substitute product was introduced. |
| A4 / F-09 | Two Objects were constructed for the 2021 and 2023 phases, each with its own relationship and up-to-USD-200-million amount. No USD 400 million single-Object amount exists. |
| A5 / F-11 | Foregone coupons are `other_evidenced_support` without `revenue_source`; the GEF success payment is `earned_revenue_or_payment` / `biodiversity_payment`; the investor-facing outcome return is a separate Leg and return entry. |
| A6 / F-12 | Amazon Reforestation Fund reconstructed as the candidate Object; Mombak retained as operator. No company capital transfer was made. Because the existing evidence does not expressly establish the fund entity as payment counterparty/recipient, the Microsoft offtake is not made a fund Leg and B2.2–B2.4 remain unresolved. |
| A7 / F-14 | Nature Transformation Fund retained as the Object and Milkywire as operator. Platform aggregate, Climate Transformation Fund and inherited economics are excluded. |

The reconciled F-02, F-05, F-06, F-07 and F-13 dispositions were carried with only the recorded narrow integration adjustment to F-07 payer-benefit wording: obligation discharge is stated, with no broader benefit inferred.

## 3. Resulting staging state

- 12 legacy records represented across 11 Objects and 2 rejected/entity-only candidates.
- F-09 is the sole split legacy record and produces two phase Objects.
- F-06 and F-13 remain rejected/entity-only candidates under P-05.
- F-12 is no longer rejected at the company boundary; the named fund candidate is represented with explicit unresolved states.
- No architectural contradiction or frozen-model representation failure was encountered.

Current integrated-file Git object before any later governance step: `a126b8269d6e2e14084bf0d2d3c941a8fc215887`.

## 4. G1 machine gate

```text
python3 database/schema/v1_migration_gate.py database/staging/batch_02_adjudicated.yaml
objects: 11   rejected/entity-only: 2   entities: 21   legs: 13   evidence pointers: 59
0 violations of implemented validation rules.
```

The first run found one integration-level R17 omission: F-11's derived `mixed_economics: true` lacked its required basis. The basis was added without changing the adjudicated economic classification, and the whole-batch gate then exited 0. Per CM-93, this is a floor and not evidence that the Coding Manual was followed or a quality claim.

## 5. Boundary of this stage

P-14.6 cross-reader consistency review remains the next blocking governance step because it was expressly outside this integration task. Blind comparison must remain subsequent to this clean construction, followed by G3 only if the governed sequence allows it. No file was promoted to `database/source/`, and no commit was made because the QA protocol does not require a commit at K-3 construction.
