# E-23/F-119 FR/SR Reconciliation

```text
STATUS: RESOLVED — PRODUCT HQ OPTION A
K-3: AUTHORISED TO PROCEED
BR: NOT STARTED
```

**Date:** 2026-09-01

**Authority:** `fdecf98c42aa20bd7dcb7fcaad429addc0f795b8`

**FR:** `6d8fd354ec5b666017b344327b0506993b4b5c1b`

**SR:** `bc27916fd7797364475932925e026b58e9fcfa68`

**Integration owner:** `IO-E23F119-01` — non-reader; no BR material seen at adjudication

**Human adjudication:** Product HQ approved Option A under `BLK-F119-B23-REPRESENTATION-001`; see `E23_F119_HUMAN_ADJUDICATION_OUTCOME.md`.

## 1. Agreed governed results

Both readers independently agree on:

- `E-23`: one common NSW Biodiversity Offsets Scheme Mechanism; B2 `met / met / met / not_applicable`; derived `qualifies`;
- `F-119`: one bounded 2016 DC Water Environmental Impact Bond Vehicle; Rock Creek Project A is the financed activity/performance reference, not a second financing Object; B2 `met / met / met / met`; derived `qualifies`;
- capital providers are not automatically Payers;
- the contingent performance layer is `terms`, not an incoming Nature-payment engine;
- the fixed coupon and contingent outcome-return forms remain separate;
- zero contingent transfer occurred in either direction;
- final tender/refinancing and complete settlement remain unresolved;
- no Batch 4, promotion or publication follows from the reads.

Both reader files pass the current migration gate with zero violations.

## 2. E-23 differences and conservative reconciliation

### Non-material representation differences

- different local Object/entity identifiers;
- Department versus Trust as the single `operating_entity` pointer;
- differing source-pointer density and confidence calibration;
- different placement of market-volume observations.

These are serialization/editorial differences. They do not alter qualification, the common Mechanism boundary, B2.4 `not_applicable`, or the required separation of scheme substructures.

### Lifecycle differences

- FR records the BCF charge route and downstream Trust purchase as `prospective` absent realised receipts/purchases.
- SR records the BCF route as `contracted` and the downstream purchase route as `continuing` from current scheme guidance.

The access floor contains no individual or aggregate realised BCF receipt, purchase, retirement or stewardship-payment record. The safe K-3 treatment is therefore to retain these specific realised states as unresolved/prospective rather than promote current guidance into realised cash flow. This does not affect the qualifying bilateral credit-market path or the Mechanism verdict.

No human adjudication is requested for this conservative unresolved treatment.

## 3. F-119 material B2.3 conflict

### FR representation

- creates `F119-A1`, a P-14 designated allocation of the identifiable USD25 million 2016 bond capital base to Rock Creek Project A green-infrastructure construction;
- classifies investor capital-in Legs as `terms`, not Nature-payment `existence`;
- additionally proposes a realised construction/procurement `existence` Leg with DC Water as self-Payer and unknown contractors;
- supports B2.3/B2.4 through the allocation and proposed procurement path.

### SR representation

- creates no designated-allocation block;
- classifies the aggregate investor-to-DC-Water capital-in Leg itself as `existence` because the proceeds supplied upfront capital for the green-infrastructure practices;
- supports B2.3/B2.4 through that capital-in Leg;
- creates no separate construction/procurement Leg.

### Why this is material

The difference changes:

- the governed B2.3 support path;
- whether Nature is represented through P-14 allocation semantics or as an `existence` Nature Relationship on investor capital;
- whether a construction/procurement payment is written as a separate qualifying relationship;
- Payer treatment on that possible procurement path;
- allocation and relationship claims exposed to future users.

The two encodings agree on qualification but are not semantically interchangeable. The integration owner may not select one or combine them without the governed human adjudication required for material B2.3, Payer and relationship-representation disagreement.

## 4. Accepted boundaries already in force

The previously accepted downstream-readiness package states:

- F-119 qualification basis is the bounded designated allocation of the identifiable capital base to green stormwater infrastructure;
- the contingent performance adjustment is a separate `terms` relationship and does not independently establish B2.3;
- Payer attribution stops at DC Water;
- there is no ratepayer look-through;
- 19.56% runoff reduction, Tier 2 and zero contingent payment in either direction must be preserved.

That accepted language strongly supports Option A below, but the current FR/SR conflict still requires an explicit K-3 representation ruling because neither prior statement expressly adjudicates whether a separate construction/procurement `existence` Leg should also be written or whether the capital-in Leg itself may be `existence`.

## 5. Human/Product HQ decision requested

### Option A — recommended

- retain the P-14 designated allocation as the sole B2.3 qualifying path;
- code investor capital-in as `terms`, not `existence`;
- do not write the disputed construction/procurement `existence` Leg at K-3;
- keep the contingent return/risk relationships as `terms` and `not_realised`;
- stop repayment-support and Payer attribution at DC Water; no ratepayer look-through.

This most closely preserves the already accepted qualification basis and avoids manufacturing a separate procurement-payment claim from summary evidence.

### Option B

- no designated-allocation block;
- code the investor capital-in relationship as `existence` and use it for B2.3/B2.4;
- no separate procurement Leg.

### Option C

- retain the designated allocation;
- also encode a separate construction/procurement `existence` Leg with DC Water as self-Payer;
- determine whether the capital-in Legs remain `terms`.

## 6. Other F-119 reconciliation dispositions

- The revenue-support Leg must stop at an unidentified/general DC Water net-system-revenue source. It must not identify utility customers/ratepayers as the upstream source absent relationship-level allocation evidence.
- The exact realised result must record 19.56% runoff reduction, Tier 2, zero outcome payment and zero investor risk-share payment.
- The USD3.3 million is non-additive contingent exposure, not issue size or realised payment.
- Tender settlement, principal repayment, later refinancing, investor allocations and executed agreement terms remain unresolved.

## 7. Product HQ disposition

Product HQ selected Option A. K-3 must therefore:

- use `F119-A1`, the P-14 designated allocation, as the sole F-119 B2.3 qualifying path;
- retain the USD25 million investor capital-in relationships as `terms`, not `existence`;
- treat Rock Creek Project A as the financed activity/performance reference, not a second financing Object;
- omit the disputed DC Water self-Payer construction/procurement `existence` Leg;
- retain contingent performance/return relationships as `terms` and `not_realised`;
- record 19.56% runoff reduction, Tier 2, and zero contingent payment in both directions;
- treat USD3.3 million as non-additive contingent exposure; and
- stop repayment-support and Payer attribution at DC Water, with no ratepayer look-through.

All agreed E-23 dispositions remain unchanged. This resolves the material FR/SR disagreement and authorises continuation from K-3. Any new material disagreement returns to Product HQ.

## 8. Pre-adjudication stop record

- no K-3 file existed before Product HQ adjudication;
- no reconciliation choice was encoded before Product HQ adjudication;
- no BR basis, session, output or comparison exists;
- the integration owner has seen no BR material;
- no staging into an existing batch, canonicalisation, promotion or publication occurred;
- this set is not Batch 4;
- Batch 3 remains `ADJUDICATION GATE / NOT PROMOTED`.
