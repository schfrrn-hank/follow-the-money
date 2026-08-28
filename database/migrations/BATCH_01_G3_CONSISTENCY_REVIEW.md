# Batch 1 — G3 cross-record consistency review

**Date:** 2026-08-28

**Review branch:** `review/batch-01-g3-consistency-2026-08-28`

**Construction base:** `implementation/full-batch-01-adjudicated-construction-2026-08-28` at
`11479340243b2a49ab0c03e403552e6d40238655`

**Scope:** complete `database/staging/batch_01_adjudicated.yaml`; current authoritative Methodology and
Product Decisions through P-17; consolidated P-16/P-17 validator; existing K3 construction log

**Boundary:** consistency and drift review only. No new research, substantive adjudication, promotion,
schema/Methodology/validator change, or reopening of P-15/P-16/P-17.

## 1. Method and gate result

G3 compared all ten authorised Batch-1 candidates across common fields and rules, then traced every
qualification support, economic-support reference, Investor Return reference and evidence pointer. It
reviewed record-level claims against their lifecycle, amount/quantity economic types, Payer semantics,
P-13 classification, P-07/P-14 allocation boundary and P-16/P-17 consequences. The cross-record items
explicitly deferred by `BATCH_01_K3_CONSTRUCTION.md` were treated as mandatory review inputs. Validator
success was used only as a floor and was followed by this semantic review.

```text
python3 database/schema/v1_migration_gate.py database/staging/batch_01_adjudicated.yaml
objects: 9   rejected/entity-only: 1   entities: 26   legs: 31   evidence pointers: 99
0 violations of implemented validation rules.

python3 -m unittest database.schema.tests.test_p16_p17_validator -v
Ran 27 tests
OK
```

## 2. Cross-record checks and findings

| Check | Classification | Finding |
|---|---|---|
| Evidence, linkage and confidence | PASS | All 99 evidence pointers contain non-empty source, linkage, statement and confidence fields. Differences in confidence follow stated source/evidence limits; no pointer is upgraded by G3. |
| Entity and endpoint normalisation | PASS | All identified endpoint references resolve to the 26-entity registry. Managers are not substituted for unresolved Vehicle entities. Repeated entities use the same identifiers. |
| B1/B2 and qualification | PASS | All nine Objects' four-state vectors derive their recorded verdicts. F-118 remains outside the Object population under B1/B3. |
| Lifecycle | PASS | `prospective`, `contracted`, `realised`, target and operating states remain distinct. Object operation is not inferred from a non-qualifying deployment or target. |
| P-13 Nature Relationship | PASS | Comparable Legs apply `existence`, `terms`, `none` and `unclear` by the object of the relationship, not by Object qualification or thematic label. |
| Payer and stopping rule | PASS | `existence`, `terms` and `unclear` Legs carry explicit Payer states; `none` Legs carry no Payer block. Identified/class/unknown/not-applicable states remain distinct, and conduits are not silently promoted to Payers. |
| Economic Support | PASS | Support types and engines are derived only from cited relationships. Carbon, biodiversity and credit-service sources remain distinct; no unsupported source is added to an unresolved record. |
| Investor Return and P-17 attribution | PASS | Return Legs remain separate from payment/revenue Legs. F-10 fixed and variable coupons remain separate; only the variable coupon is specifically attributed to the carbon-payment engine. Other records do not acquire a return form or attribution from vehicle type. |
| P-07/P-14 allocation boundary | PASS | F-128's designated allocation is represented at the narrow farm boundary and does not import trust-level capital, revenue or return. The allocation creates neither a synthetic Leg nor Payer. No thematic target elsewhere is converted into allocation. |
| P-16 Vehicle directionality | PASS | Qualifying Vehicles with B2.4 `met` have an eligible B2.3 path, matched Vehicle entity and separate directional evidence. F-03, F-37, F-73 and F-134 correctly preserve unresolved B2.4 where the strict path is incomplete. |
| Deployment classification | PASS | Ordinary return-seeking deployment, procurement-in-substance and downstream movement of an identified Nature payment are not conflated. Payer consequences follow the recorded economic substance. |
| Amounts, quantities, currencies and actuals | PASS | Conflicting F-03 facility size remains null; committed, raised, deployed, mobilised, projected and target figures are not aggregated or converted into actuals. Prospective F-114 quantities and F-128 projected revenue remain expressly prospective. |
| Evidence/reference integrity | PASS | Leg IDs are unique; all Entity, Leg, economic-support and Investor Return references resolve. F-128 qualification support resolves to its explicit designated-allocation object rather than to a fabricated Leg. |
| Bounded negative findings | PASS | Absence is preserved as unresolved unless affirmative evidence supports a scoped negative. F-118's issuance finding remains bounded to recovered programme publications and the stated 2017 horizon. |
| Rejected F-118 | PASS | One rejected candidate, zero Objects, zero Legs and no retained entities; preserved observations do not reverse the rejection. |
| Provenance and construction drift | PASS | The construction consumes authoritative post-adjudication states without modifying reader artefacts. Every G3-only item listed in K3 section 9.1 is closed by this review. |

No editorial normalisation was necessary or applied.

## 3. Per-record G3 status

| Record | G3 classification | Result |
|---|---|---|
| F-03 | empirical-unresolved-representation-valid | Vehicle; `met/met/unresolved/unresolved`; operating lifecycle; Nature-object path, B2.4, qualification and Investor Return remain unresolved without being converted into negatives. Provenance passes §4. |
| F-10 | PASS | Qualifying operating Vehicle. Fixed coupon, variable coupon, CRU receipt and investor-facing relationships remain separate; P-17 specific-engine attribution is bounded to economic support. |
| F-37 | empirical-unresolved-representation-valid | Vehicle; `met/met/met/unresolved`; contracted Microsoft and Meta carbon relationships remain separate. Vehicle entity and capital-return attribution remain unresolved; manager substitution is absent. |
| F-73 | empirical-unresolved-representation-valid | Vehicle; `met/met/met/unresolved`; `vehicle_entity` remains null under P-16. Gabon is identified only on the biodiversity-payment Leg; general-economics coupon support is not specific-engine attribution. |
| F-108 | empirical-unresolved-representation-valid | Vehicle; `met/unresolved/unresolved/unresolved`; existence and operation unresolved. No relationship, Payer or return is manufactured, and the operating-company GBP 25m is not attributed to the fund. |
| F-114 | empirical-unresolved-representation-valid | Class unresolved; `unresolved/met/met/unresolved`; prospective lifecycle. Three supplier-specific Petrobras observations remain separate and prospective; no executed contract, amount, Investor Return or Vehicle is invented. |
| F-121 | PASS | Qualifying operating Vehicle. Realised mécénat receipt and downstream deployment remain separate; `no_financial_return` and `not_applicable` are affirmative, source-bounded states rather than missing evidence. |
| F-128 | PASS | Qualifying Vehicle through the governed designated-allocation path. TPUT entity and directionality pass P-16; unit sales/revenue remain prospective and trust-level returns remain unresolved. |
| F-134 | empirical-unresolved-representation-valid | Vehicle; `met/met/unresolved/unresolved`; raising lifecycle with no evidenced deployment. Target, commitment and guarantee are distinct; no designated allocation, Payer, Vehicle entity or Investor Return is manufactured. |
| F-118 | empirical-unresolved-representation-valid | Rejected under B1/B3 with a scoped affirmative basis. Post-2017 issuance history remains unresolved and the negative claim is explicitly bounded; no Object/entity/Leg is retained. |

## 4. F-03 provenance integrity

The F-03 payload in the full Batch-1 file is field-for-field identical to the governed state-D Object in
`database/staging/batch_01_f03_post_review_canonical_d.yaml`, except for the added
`construction_provenance` block that identifies the source and separation of states. This is metadata, not
recoding. State A remains immutable at its archived byte-verified identity; state B is referenced only as
historical provenance and was not merged; state C was not reconstructed; state D is the sole encoded F-03
payload. The conflicting EUR 6m/EUR 2m commitment remains null and visible as a conflict. Nothing from the
Blind Reader state supplies an encoded fact.

## 5. Decision and blocker register

- **Editorial normalisations applied:** none.
- **Empirical unresolveds accepted as representation-valid:** the bounded states listed for F-03, F-37,
  F-73, F-108, F-114, F-134 and F-118 in §3. These are evidence states, not gate defects.
- **Product HQ decisions required to complete G3:** none.
- **Methodology decisions required to complete G3:** none.
- **Blocking inconsistencies:** none.
- **Promotion:** not performed. Product HQ retains the separate promotion decision.

## 6. G3 conclusion

**G3 PASS — READY FOR PRODUCT HQ PROMOTION DECISION**

The full Batch-1 adjudicated staging representation is cross-record consistent under the current frozen
model and authoritative decisions through P-17. Remaining unresolved values are empirically bounded and
representation-valid; they do not require silent adjudication or a Methodology/schema change.
