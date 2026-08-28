# Batch 2 — QA Protocol §5 Corrective Re-review

```
STATUS: COMPLETE — CORRECTIVE INTEGRATION VALIDATED — G3 NOT RUN
```

**Date:** 2026-08-28  
**Authority:** Product HQ acceptance of P-14.6 `FAIL — MATERIAL READER DIVERGENCE` and authorisation of the mandatory QA Protocol §5 corrective Batch-2 re-review  
**Branch:** `correction/batch-02-qa5-re-review-2026-08-28`  
**Corrected staging file:** `database/staging/batch_02_adjudicated.yaml`  
**Review inputs:** already governed Batch-2 FR-2, SR-2, reconciliation, accepted B2-A1–B2-A7 adjudication, clean integration, BR-2-F01 and P-14.6 artefacts only  
**New research:** none  
**Frozen components changed:** none  
**G3 / promotion / Batch 3:** not performed

## 1. Corrective re-review status

Complete. The review was limited to omitted economically material relationships. It did not reopen reader interpretation, qualification, Object boundaries, schema, Methodology, Product Decisions, validator or the frozen baseline. One relationship was encoded once where multiple governed pointers supported the same economic relationship. No continuous chain was manufactured.

## 2. F-01 required determinations

| Relationship | Established | Correct representation | Source → target | Lifecycle / realisation | Nature Relationship | Evidence State and governed pointer | Unresolved elements |
|---|---|---|---|---|---|---|---|
| Fund → bond issuer deployment | Yes | `F-01-L2`, `capital_deployment`, `ordinary_return_seeking_deployment` | identified fund → class-identified eligible corporate bond issuers | `realised`; deployment lifecycle `realised` | `unclear` | explicit fact / high; Goldman Sachs Biodiversity Bond prospectus | Mixed labelled/unlabelled portfolio prevents one Nature classification; no continuity to issuer use of proceeds is inferred. |
| Bond issuer → fund credit service | Yes | `F-01-L3`, `revenue_in`, `earned_revenue_or_payment / credit_service`; `F-01-ES1` | class-identified portfolio corporate bond issuers → identified fund | `realised`; payments lifecycle remains `unresolved` | `none` | analyst interpretation / medium; Goldman Sachs Biodiversity Bond prospectus | Transaction-level coupon and principal receipts are not evidenced. |
| Fund → investor return | Yes | `F-01-L4`, `capital_return`, `fund_distribution`; investor-return attribution `supported_by_general_vehicle_economics / instrument_mechanics` | identified fund → class-identified fund investors | `realised`; investor-return lifecycle `realised` | `none` | explicit fact / high; governed Goldman Sachs KID and factsheet pointers | Principal and positive return are not separately quantified; no specific Nature-engine or payment-to-return attribution is established. |

F-01 remains B2.3 `unresolved`, B2.4 `unresolved`, qualification `unresolved`. No designated allocation was added.

## 3. Additional omitted relationships established elsewhere

| Record | Omitted relationship | Why economically material | Corrected representation | Evidence State | Qualification impact |
|---|---|---|---|---|---|
| F-02 | Fund → environmental-solution portfolio companies | This is the principal use of the buyout fund's raised capital. | `F-02-L2`, continuing ordinary return-seeking capital deployment, Nature Relationship `none` | explicit fact / high; Eurazeo newsroom release 2025-03-03 | none; remains unresolved |
| F-04 | MSLF2 → eligible sustainable-land investments | This is the deployment side of the adjudicated bounded allocation and the use of received GCF/co-financing capital. | `F-04-L2`, continuing ordinary return-seeking capital deployment, Nature Relationship `existence` | explicit fact / high; GCF FP263 and Mirova 2025 coalition release | none; remains qualifies under B2-A2 |
| F-05 | Gaia fund → bioscience/environmental-science portfolio companies | This is the evidenced intended use of committed venture capital. | `F-05-L2`, contracted ordinary return-seeking capital deployment, Nature Relationship `none` | explicit fact / high; NWF release 2024-03-20 | none; remains unresolved |
| F-07 | Solutions → contracted conservation projects | The Vehicle is expressly described as channelling collected corporate payments into long-term performance-based conservation contracts. | `F-07-L2`, continuing downstream movement of identified Nature payment, upstream `F-07-L1`, Nature Relationship `existence` | explicit fact / high; Lestari About page and conservation-finance case study | none; remains qualifies |
| F-08 | Strategy → listed circular-economy/bioeconomy companies | The listed-equity deployment is the principal use of investor capital at the retained strategy boundary. | `F-08-L2`, realised ordinary return-seeking capital deployment, Nature Relationship `none` | explicit fact / high; Lombard Odier Circular Economy product page | none; remains unresolved |
| F-09 (2021) | 2021 phase → forestry/restoration projects | This is the phase-specific deployment of Apple's committed capital; omission hid the phase's investment side. | `F-09-2021-L2`, realised ordinary return-seeking capital deployment, Nature Relationship `existence` | explicit fact / high; Apple 2021 and 2024 primary materials | none; remains qualifies |
| F-09 (2023) | 2023 phase → forestry/restoration projects | This is the separate phase-specific deployment and must not be merged with 2021. | `F-09-2023-L2`, continuing ordinary return-seeking capital deployment, Nature Relationship `existence` | explicit fact / high; Apple 2023 and 2024 primary materials | none; remains qualifies |
| F-14 | Nature Transformation Fund → curated nature projects | The fund is expressly described as channelling pooled donations to biodiversity and restoration projects. | `F-14-L2`, continuing downstream movement of identified Nature payment, upstream `F-14-L1`, Nature Relationship `existence` | explicit fact / high; Milkywire NTF pages | none; remains qualifies |

No additional relationship was added for F-11 because its four relationships already cover investor capital, foregone-coupon support, GEF success payment and investor return. No fund Leg was added for F-12 because B2-A6 expressly leaves attribution of the Microsoft–Mombak offtake to the fund unresolved. F-06 and F-13 remain rejected/entity-only boundaries; company or manager activity was not converted into synthetic Object relationships.

No investor-return Leg was added merely from a market return expectation. Outside F-01, the governed evidence did not establish a distinct return relationship or mechanics at sufficient specificity. No carbon-payment-to-investor-return continuity was inferred for F-09 or any other record.

## 4. Corrected Batch-2 counts

- Legacy records represented: 12
- Objects: 11
- Rejected/entity-only candidates: 2
- Entities: 21
- Legs: 24 (13 before; 11 added)
- Evidence pointers: 70 (59 before; 11 added), per mandatory validator

## 5. Records changed

Nine Objects across eight legacy records: `F-01#fund`, `F-02#fund`, `F-04#mslf2`, `F-05#gaia`, `F-07#solutions`, `F-08#strategy`, `F-09#restore-2021`, `F-09#restore-2023`, `F-14#ntf`.

## 6. Records unchanged

Four legacy records: `F-11#wcb`, `F-12#amazon-reforestation-fund`, rejected candidate `F-06`, and rejected candidate `F-13`.

## 7. Qualification states before / after

No changes:

- `unresolved`: F-01, F-02, F-05, F-08, F-12
- `qualifies`: F-04, F-07, F-09 2021, F-09 2023, F-11, F-14
- `does_not_qualify` at rejected/entity-only boundary: F-06, F-13

B2-A1–B2-A7 remain applied exactly as recorded in the clean integration. In particular, F-01 B2.3/B2.4 and qualification remain unresolved; F-12 B2.2–B2.4 remain unresolved; no rejected boundary or split decision changed.

## 8. Unresolved states affected

No governed unresolved qualification state was resolved or changed. F-01's new deployment keeps Nature Relationship `unclear`; transaction-level issuer receipts remain unevidenced; principal/positive investor return amounts and specific Nature-engine attribution remain unresolved. F-05 completed portfolio investments remain unevidenced beyond the contracted/intended deployment. F-08's exact legal vehicle remains unresolved. F-09 payment-to-return attribution remains unestablished. F-12 fund-counterparty attribution remains unresolved.

## 9. Validator result

Mandatory whole-file validator after corrective integration:

```text
python3 database/schema/v1_migration_gate.py database/staging/batch_02_adjudicated.yaml
objects: 11   rejected/entity-only: 2   entities: 21   legs: 24   evidence pointers: 70
0 violations of implemented validation rules.
```

## 10. Durability and provenance

P-14.6 commit `c78671801dedcb9cc1e8d3c43b2356f149560c9b` was pushed to `origin/review/batch-02-p14-6-2026-08-28`; local HEAD and remote advertised branch HEAD were verified identical before the corrective branch was created. Unrelated working-tree material was preserved and excluded.

Corrective integration is committed on the dedicated branch named above. Product HQ explicitly authorised only the P-14.6 push, so the corrective branch remains local-only unless separate normal governance authorises publication.

## 11. Empirical V1 representation failure

No.

## 12. Product HQ adjudication required

No. Every correction is representable under frozen V1 and leaves accepted qualification states unchanged.

## 13. G3 recommendation

Recommend **G3 ready for separate authorisation** because the targeted corrective review is complete and the whole-file validator is clean. This is not G3 authorisation: G3 was not run, Batch 2 was not promoted, and Batch 3 was not begun.
