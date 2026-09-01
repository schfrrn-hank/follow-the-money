# E-23/F-119 — Bounded QA Protocol §5 Corrective Re-review

```text
STATUS: COMPLETE — RESOLVABLE UNDER EXISTING GOVERNANCE
METHODOLOGY / SCHEMA / VOCABULARY STOP: NONE
K-3 CORRECTIONS REQUIRED: FOUR F-119 FIELD CONVENTIONS
BR: VALID AND IMMUTABLE
```

**Date:** 2026-09-01

**Authority:** Product HQ disposition on `BLK-F119-P236-BR-DIVERGENCE-001`

**Governance authority:** `fdecf98c42aa20bd7dcb7fcaad429addc0f795b8`

**Frozen pre-review K-3:** `debfa97a3a303decf0c5fe24fb938a047df71cff`

**Immutable Blind Reader:** `f63057f10d8428c45c15e71d5d4a997b47627b6e`

**Review request:** `database/migrations/E23_F119_QA5_CORRECTIVE_RE_REVIEW_REQUEST.md`

## 1. Scope and controls

The review used the existing governed Methodology, Minimum V1 Model, Coding Manual, Economic Reconstruction Addendum, QA Protocol, K-3, BR output, FR/SR records and already governed evidence only. It performed no new research and did not reopen any Product HQ hard boundary.

No K-3 value was selected merely to agree with BR. Each convention was assessed against the current rule and evidence threshold.

## 2. Five convention dispositions

### 2.1 `qualifying_payment_state` — retain K-3 `unresolved`

**Disposition:** K-3 is required; BR over-encodes `not_applicable`.

The state is a derived description of the qualifying Nature-payment lifecycle. F-119 qualifies solely through the P-14 designated allocation and carries no `existence` Nature-payment Leg under the binding Product HQ decision. The evidence does not positively establish that a qualifying payment concept can never apply; it fails to establish an eligible payment relationship. Under CM-94, absence/insufficiency is `unresolved`, not positive `not_applicable`.

Required basis: qualification rests on the designated allocation; no separate incoming or procurement Nature-payment `existence` Leg is established.

### 2.2 `mixed_economics` — correct K-3 to `false`

**Disposition:** BR is required; K-3 uses an over-broad local derivation.

Model Part 5.1 states that `mixed_economics` is derived from more than one `economic_support` entry; “mixed” is never authored. F-119 has exactly one supporting entry: conventional commercial operating revenue. The designated allocation and Nature-linked terms are not additional economic-support entries. They therefore cannot make this boolean `true`.

Required basis: one economic-support entry only; distinct allocation and return-term layers remain visible elsewhere without changing the derived support-count result.

### 2.3 Capital conditionality — correct both capital-in Legs to `none`

**Disposition:** BR is required; K-3 over-encodes performance conditionality on the capital advance.

Constitution C7 assigns `performance` only where the payment or exposure on that concrete relationship is contingent on a specified performance outcome. The investors supplied the USD25 million capital at issuance; the capital advance itself was not contingent on later runoff performance. Nature nevertheless changes the instrument's return/risk terms, so `nature_relationship: terms` remains. This is the same separation used by the governed F-10 capital-in pattern.

### 2.4 Return expectation — correct both capital-in Legs to `unresolved`

**Disposition:** BR is required; K-3 over-encodes `market`.

Model Part 6 and CM-39 require documented terms, a documented return target, instrument mechanics establishing the controlled expectation class, or equivalent. A 3.43% coupon establishes return-bearing debt, but the reviewed evidence does not benchmark the full expected return as market or concessional. Named institutional investors and private placement are not sufficient proxies. The expectation remains `unresolved`.

### 2.5 Conventional-revenue realisation/support — correct the supporting Leg to `unresolved`

**Disposition:** BR is required on realisation; K-3 remains required on the upstream boundary.

ER-10/CM-64 requires `continuing` only where realised payments on the relationship are evidenced across at least two periods. The official evidence identifies net DC Water system revenues as available support but does not provide covered-period transaction cashflows, audited bond-level receipts or a segregated account. The relationship may remain the sole `economic_support` entry, but its Leg-level realisation is `unresolved`.

The upstream endpoint remains `identity: unknown`. BR's customer/ratepayer class is prohibited by the already adjudicated stopping rule.

## 3. Relationship-completeness review

### E-23

**PASS — no correction.**

- `E23-L1` represents bilateral biodiversity-credit transactions at class/aggregate level.
- `E23-L2` represents the distinct Biodiversity Conservation Fund obligation-transfer charge route.
- `E23-L3` represents the downstream Trust credit-purchase/retirement route once, linked to `E23-L2` without a second Payer.
- The Biodiversity Conservation Fund, Biodiversity Stewardship Payments Fund and Total Fund Deposit remain distinct and are not collapsed.
- No stewardship-payment Leg is added: the reviewed guidance establishes the architecture but no executed site agreement, payment schedule or realised transfer sufficient for another governed economic relationship.
- No site, project, fund-balance or transaction look-through is imported.

### F-119

**PASS subject to the four convention corrections above.**

- Nine relationship types are represented once: two capital-in, one conventional support, two fixed coupon, two contingent outcome-return and two risk-cover relationships.
- P-14 allocation remains an attribute, not a duplicate Leg.
- No construction/procurement self-Payer Leg is added.
- No customer/ratepayer upstream endpoint is added.
- Project A remains an activity/performance reference rather than a second Object.
- Principal/tender settlement is not added as a return Leg: the reviewed evidence does not establish settlement or repayment realisation, and both reader records preserve it as unresolved rather than misclassifying principal restoration as coupon or positive return.

No omitted governed relationship, duplicate relationship, unsupported Payer or prohibited cross-boundary economic import is established.

## 4. Corrective encoding authority

Existing rules resolve all five convention questions. No Methodology, schema, controlled-vocabulary, validator or Product HQ decision is required.

Authorised K-3 changes are limited to:

1. both F-119 capital-in Legs: `conditionality: performance` → `none`;
2. both F-119 capital-in Legs: `return_expectation: market` → `unresolved`, with evidence-bounded uncertainty;
3. the F-119 conventional revenue-support Leg: `realisation: continuing` → `unresolved`;
4. F-119 `mixed_economics: true` → `false`, with corrected derivation basis.

Retain F-119 `qualifying_payment_state: unresolved` and every Product HQ hard boundary.

After the correction, re-run the mandatory K-3 gate, full regression and P-23.6 comparison against the unchanged BR output. G3 may begin only if the renewed P-23.6 review passes.

No Batch 4, promotion or publication is authorised. Batch 3 remains `ADJUDICATION GATE / NOT PROMOTED`.
