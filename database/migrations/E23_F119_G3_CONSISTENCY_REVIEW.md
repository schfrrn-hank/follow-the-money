# E-23/F-119 — Joined-Set G3 Consistency Review

```text
STATUS: G3 PASS — CANONICAL-READINESS INPUTS COMPLETE
PROMOTION: NOT AUTHORISED / NOT PERFORMED
PUBLICATION: NOT AUTHORISED / NOT PERFORMED
BATCH 4: NOT AUTHORISED
BATCH 3: ADJUDICATION GATE / NOT PROMOTED
```

**Date:** 2026-09-01

**Owner:** 01 — Database & Schema

**Governance authority:** `fdecf98c42aa20bd7dcb7fcaad429addc0f795b8`

**Operative K-3:** `59ab3429c3188c84786c9b2d7f85310563fcb524` — `database/staging/e23_f119_k3.yaml`

**Product HQ P-23.6 process adjudication:** `95ef415252fc4b6565731cd0fca2c011061a45ff`

**Immutable Blind Reader:** `f63057f10d8428c45c15e71d5d4a997b47627b6e`

## 1. Verdict

**G3 PASS — CANONICAL-READINESS INPUTS COMPLETE; PROMOTION NOT AUTHORISED.**

The Team 01-corrected joined E-23/F-119 K-3 is cross-record consistent under the operative governance authority and P-23.6 process adjudication. No new material issue, architectural contradiction, Methodology decision, Coding Manual gap, representation failure or unresolved semantic question was discovered.

Raw cross-reader comparison remains `FAIL`; governed divergence resolution remains `PASS`. The Blind Reader remains valid and immutable. No convergence was manufactured.

## 2. Machine and baseline floor

- K-3 gate: 2 Objects, 0 rejected/entity-only candidates, 5 Entities, 12 Legs, 61 evidence pointers, 0 violations;
- P-16/P-17/P-19 regression: 37/37 PASS;
- P-19 canonical compatibility: PASS;
- Product Decision uniqueness: 23/23, P-01 through P-23 exactly once;
- Product Decision integration: PASS;
- canonical Batch 1: 9 Objects, 1 rejected/entity-only candidate, 31 Legs, 105 evidence pointers, 0 violations;
- canonical Batch 2: 11 Objects, 2 rejected/entity-only candidates, 24 Legs, 70 evidence pointers, 0 violations;
- canonical Batch 1/2 bytes: unchanged;
- validator, baseline, legacy inputs, schema, Methodology and canonical source files: unchanged.

Validator success was treated only as a floor.

## 3. Structural and reference integrity

PASS:

- 2/2 Object IDs and 12/12 Leg IDs are unique;
- all identified endpoints resolve to the five-Entity registry;
- every Leg belongs to its recorded Object;
- qualification support resolves to governed Legs or `F119-A1`;
- all economic-support and Investor Return references resolve;
- 61/61 source pointers resolve to the joined source registry;
- unexpected or prose-like YAML mapping keys: 0;
- legacy-field leakage outside `legacy_snapshot`: 0;
- serialization/null-fragment defects: 0;
- BR content imported into K-3: 0.

## 4. Cross-record semantic review

| Check | Result | Finding |
|---|---|---|
| Object boundaries | PASS | E-23 remains one common-rule-system Mechanism. F-119 remains the bounded 2016 DC Water EIB Vehicle; Project A is an activity/performance reference, not a second Object. |
| Relationship completeness | PASS | E-23 retains three non-duplicative relationships. F-119 retains nine governed relationship types: two capital-in, one conventional support, two coupon return, two contingent outcome-return and two risk-cover relationships. |
| Nature Relationship | PASS | E-23 uses three `existence` relationships. F-119 uses six `terms` and three `none` relationships. |
| Qualification | PASS | E-23 `met/met/met/not_applicable` derives `qualifies` on the Mechanism path. F-119 `met/met/met/met` derives `qualifies` on the Vehicle/allocation path. |
| Allocation | PASS | `F119-A1` is the sole B2.3 path and is bounded to USD25m allocated to Project A. It creates no procurement/self-Payer Leg, second Object or vehicle-wide attribution. |
| Lifecycle | PASS | Leg distribution: 1 continuing, 2 prospective, 2 realised, 2 contracted, 4 not_realised and 1 unresolved. Distinct states remain distinct. |
| Amounts/aggregation | PASS | E-23 AUD105.1m and AUD63.3m are separate period volumes. USD25m allocation and USD3.3m non-additive contingent exposure remain separate. At-entry and at-delivery are not summed. |
| Payer boundaries | PASS | E23-L3 points upstream to E23-L2 without a second Payer. F-119 support stops at DC Water with unknown upstream identity; no ratepayer/customer/taxpayer look-through occurs. |
| Economic support | PASS | F-119 has exactly one support entry: `commercial_operating_revenue` through F119-L10. Allocation and performance terms do not become support entries. |
| Investor Return | PASS | Fixed coupon and contingent outcome return remain separate and supported by general Vehicle economics. No Nature-payment engine is asserted. `market` remains on F119-L1/L2. |
| Negative findings | PASS | 19.56%, Tier 2 and USD0 in both directions are affirmative and source-bounded. USD3.3m is not a realised transfer. |
| Cross-boundary import | PASS | No individual E-23 transaction/site/agreement/fund balance and no DC Water-wide incidence, project financing, construction, tender settlement or refinancing economics is imported. |

## 5. Evidence distribution

Across the joined set:

- linkage: 61/61 `explicit`;
- statement: 39 `explicit_fact`, 15 `derived_classification`, 7 `analyst_interpretation`;
- confidence: 56 `high`, 5 `medium`.

Because this sharply exceeds the pilot shares, G3 investigated the distribution. It passes because this small calibration set uses official claim-level guidance and transaction sources, no pointer was upgraded during G3, inaccessible sources are unused, and the high-confidence analyst interpretations are confined to the already adjudicated F-119 Object boundary. The distribution may not be extrapolated as a corpus confidence profile.

## 6. Vocabulary first use

PASS without vocabulary change:

- `object_class: mechanism` under P-19/P-20 and R12M;
- `economic_type: mechanism_market_volume` for separate E-23 official period aggregates;
- `revenue_source: commercial_operating_revenue` for bounded DC Water support with unknown upstream identity;
- `realisation: not_realised` for the affirmatively evidenced zero contingent transfers;
- `payer_benefit: permission` for legal offset-obligation discharge;
- lifecycle states `continuing`, `open`, `realised` and `closed_to_new_investors` with explicit bases.

## 7. Drift and unresolved states

PASS. This is a deliberately selected two-record calibration set and its 2/2 qualification result is not a completeness signal. Both records preserve their named unresolved items. F119-L10 remains `realisation: unresolved`; `qualifying_payment_state: not_applicable` and `return_expectation: market` are governed positive conclusions rather than gap suppression. Reader separation and the valid immutable BR remain documented.

## 8. Permanent P-23.6 QA findings

The following remain permanently recorded and prohibited from import:

1. Do not import BR `DC Water system customers / ratepayers`; F-119 upstream identity remains unknown and attribution stops at DC Water.
2. Preserve 19.56% runoff reduction, Tier 2 and USD0 in both directions; do not generalise them to the BR's as-expected-band wording.
3. Preserve F119-L1/L2 `return_expectation: market`; do not import BR `unresolved`.

The raw comparison remains `FAIL`; governed divergence resolution remains `PASS`. This is not a claim of cross-reader convergence.

## 9. Permitted and prohibited joined-set claims

Permitted only with the joined set as explicit denominator:

- 2 Objects: one Mechanism and one Vehicle;
- 2/2 qualify under distinct governed paths;
- 12 Legs, 5 Entities and the stated evidence distribution;
- E-23 has a continuing qualifying-payment state;
- F-119 qualifies through an allocation-only path and has `qualifying_payment_state: not_applicable`;
- named per-record unresolved and negative findings.

Prohibited:

- extrapolating 2/2 as a corpus, prevalence or market rate;
- treating E-23 volumes as complete scheme or corpus coverage;
- adding E-23 period volumes or at-entry/at-delivery values;
- adding USD25m allocation and USD3.3m exposure;
- calling USD25m a Nature payment or USD3.3m a realised transfer;
- claiming ratepayers/customers fund the EIB;
- claiming Nature payments fund investor return;
- claiming complete tender, refinancing, settlement, investor allocation or biodiversity outcomes;
- claiming BR/K-3 convergence.

## 10. Halt and escalation review

No QA §8 halt condition is newly triggered. There is no architectural contradiction, validator bypass, legacy mutation, information-barrier breach, prohibited claim, representation failure, Methodology decision or Coding Manual gap. The Product HQ record-specific P-23.6 process adjudication governs the earlier raw divergence without rewriting the protocol.

## 11. Per-record result

- **E-23: PASS.** Qualifying Mechanism; three non-duplicative relationships; valid R12M/B2.4 `not_applicable` path; continuing bilateral credit-market payment state; fund/downstream route remains prospective where receipts are unevidenced; no Investor Return or cross-boundary site/agreement claim.
- **F-119: PASS WITH PERMANENT ADJUDICATED QA FINDINGS.** Qualifying Vehicle through F119-A1; nine governed relationships; bounded conventional support and Investor Return; exact result and zero contingent transfers preserved; no ratepayer look-through; unresolved settlement/refinancing and cashflow retained.

## 12. G3 conclusion and authority boundary

**G3 PASS.** Canonical-readiness inputs are complete. No further Product HQ or Methodology adjudication is required before Product HQ decides whether and how to authorise a later canonicalisation/promotion step.

No canonical source file was changed. No promotion, publication, Batch 4 action, new research or BR mutation occurred. G3 itself grants none of those authorities.
