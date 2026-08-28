# Batch 1 — P-17 / PH-K2 operational adjudication

**Status:** authoritative Batch-1 operational adjudication; K-2 operationally closed; G3 not run; no promotion

**Authority:** Methodological Constitution v1.5; Economic Reconstruction Coding Manual Addendum v1.5;
P-16 — Strict R12 / B2.4 Vehicle test; P-17 — Specific-engine return attribution threshold; P-17 integration
commit `da9d6ed28b2b3ef05cdf8a2dfab4b79d39e68982`.

**Evidence boundary:** existing Batch-1 evidence and artefacts only. No source was reopened and no new research
was performed.

## 1. P-17 registered without reinterpretation

`attributable_to_specific_engine` requires both an affirmative evidence statement that receipts from an
identified engine fund or support a specified Investor Return form and corresponding instrument mechanics
connecting performance of that same engine to the amount or existence of that return. The state establishes
only economic support. It does not establish exclusivity, full magnitude, legal funding source, one-to-one
pass-through, segregated proceeds, realised payment or complete contractual/settlement mechanics.

Indexation alone, Nature revenue alone, a Nature mandate, outcome variation alone, thematic proximity and the
absence of another observed engine are insufficient.

## 2. F-10 before → after

| Element | Before operational P-17 | After P-17 |
|---|---|---|
| variable-coupon attribution | K-2 hold between FR-1 `attributable_to_specific_engine` / `instrument_mechanics` and SR-1 `unresolved` / `not_established` | `attributable_to_specific_engine` |
| variable-coupon `link_basis` | contested | `instrument_mechanics` |
| variable-coupon engine | FR-1 `carbon_payment`; SR-1 unresolved | `carbon_payment` |
| scope of finding | unresolved | CRU/carbon-payment engine economically supports the specified prospective variable coupon; no stronger cash-flow or legal claim |
| fixed coupon | `supported_by_general_vehicle_economics` / `instrument_mechanics` | unchanged and separate |
| P-16 / qualification | B2.4 met on F-10-L4/L5; `qualifies`; record held out solely on K-2 | unchanged; K-2 removed, but no promotion and no G3 |

The current Batch-1 operational encoding is therefore the FR-1 structure for the two separate return forms,
with the variable-coupon basis narrowed to the P-17 finding below. The historical FR-1 and SR-1 files and the
partial K-3 construction are not overwritten. The later clean full Batch-1 construction must consume this
adjudication.

## 3. Exact existing evidence pointers

### Affirmative funding connection

- `F-10-L5.independent_evidence_basis` and `F-10-L5.evidence[0]`, source pointer
  **“World Bank case study (opened 2026-08-26)”**: Mombak's CRU revenues flow to “IBRD (through HSBC) which
  will be used to fund the bonds variable coupon”.
- `F-10.economic_support[0]` resolves that receipt to `F-10-L5`, `support_type:
  earned_revenue_or_payment`, `revenue_source: carbon_payment`.

This supports only the proposition that the CRU/carbon-payment engine economically supports the specified
variable coupon.

### Matching instrument mechanics

- `F-10-L3.evidence[0]`, source pointer **“World Bank case study (opened 2026-08-26)”**: “If Mombak
  underperforms in CRU production, investors will earn a lower than expected (or no) CRU-linked coupon”; first
  payments are expected July 2028.
- `F-10-L3` separately identifies the Investor Return form as `outcome_linked_payment`, with
  `conditionality: performance` and `realisation: prospective`.

Together, these pointers satisfy P-17's two cumulative limbs. They do not establish a realised payment or the
complete contractual formula.

## 4. Final return encoding and separation

Variable coupon:

```yaml
form: outcome_linked_payment
legs: [F-10-L3]
attribution:
  state: attributable_to_specific_engine
  link_basis: instrument_mechanics
  engines: [carbon_payment]
```

The attribution basis is limited to economic support by the CRU/carbon-payment engine. It must not state or
imply exclusivity, magnitude, legal source of payment, one-to-one pass-through, proceeds segregation,
realisation or complete contractual mechanics.

Fixed coupon remains separately:

```yaml
form: coupon
legs: [F-10-L2]
attribution:
  state: supported_by_general_vehicle_economics
  link_basis: instrument_mechanics
```

The CRU receipt/payment at F-10-L5 and investor-facing variable coupon at F-10-L3 remain separate economic
relationships. The fixed and variable return forms are not merged.

## 5. Control check

| Record | Existing outcome | P-17 result |
|---|---|---|
| F-37 | Investor Return form and attribution unresolved because no capital-return relationship is evidenced | unchanged; carbon revenue alone cannot manufacture Investor Return or attribution |
| F-121 | `no_financial_return` / `not_applicable` on affirmative evidence | unchanged; Nature-linked philanthropic receipts do not create Investor Return |
| F-128 | Investor Return and attribution unresolved; no separate unit-holder return evidence | unchanged; biodiversity revenue alone is insufficient |
| F-134 | Investor Return and attribution unresolved; no evidenced capital-return or revenue relationship | unchanged; no specific-engine attribution is available |

No actual inconsistency with P-17 and no empirical contradiction was found in existing Batch-1 evidence.

## 6. K-2 closure and construction implications

K-2 operational closure: **YES**. The K-2 hold is removed. F-10's P-16 result and `qualifies` state are unchanged.
F-10 is not promoted and has not passed G3.

Remaining Batch-1 blockers before consolidated validator implementation and G3:

1. implement and test the consolidated P-16 + P-17 validator specification in a separately authorised change;
2. complete F-114's second read under P-15;
3. construct the intended clean full Batch-1 adjudicated encoding from all authoritative decisions, including
   the F-10 basis limitation recorded here and the P-16 F-73 result;
4. close the remaining cross-record and G3 consistency items in `BATCH_01_K3_CONSTRUCTION.md`; and
5. run G3 only after those blockers are cleared.

## 7. Scope confirmations

- no new research;
- no Methodology, frozen-schema or validator-code modification;
- no reopening of P-16/K-1 or P-17/K-2 semantics;
- no G3 run;
- no promotion; and
- no Batch 2 work.
