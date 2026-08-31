# Batch 3 — P0 existing-corpus refresh proposals

**Date:** 2026-08-31

**Status:** PROPOSED UPDATES ONLY — no canonical file modified

**Research basis:** `research/OSTROM_BATCH_3_RESEARCH_DOSSIERS_AND_P0_CLOSURE_v1.md`

**Canonical files reviewed:**

- `database/source/batch_01_adjudicated.yaml` — F-10, F-37, F-128, F-134
- `database/source/batch_02_adjudicated.yaml` — F-12

**Governing boundary:** Frozen V1 Production Baseline, including P-13, P-14, P-16, P-17, the Object-boundary stopping rule, lifecycle minimum evidence and the rule that Lines are Claims.

No proposal below changes canonical data at this gate. Every change must be constructed in a separate staging copy and receive the normal validator, independent review and G3 treatment before any later authorised promotion.

## F-10 — Amazon Reforestation-Linked Outcome Bond

**Recommendation: no canonical semantic update.**

The refresh corroborates the current canonical representation:

- `F-10-L4` remains `contracted`; no completed milestone instalment is evidenced.
- `F-10-L5` remains `prospective`; the first CRU-linked receipt is expected in July 2028.
- the P-17 variable-coupon attribution remains prospective `attributable_to_specific_engine` / `instrument_mechanics` / `carbon_payment`.
- the bounded HSBC → IBRD Payer remains `unknown`.
- Microsoft remains a downstream project-level CRU buyer in `cross_level_observations`; it must not become the Payer of `F-10-L5` merely because its offtake helps explain the wider CRU economics.
- USD 36 million remains mobilised/project funding across 11 milestone-contingent instalments, not a realised payment amount.

The new search record may later be appended to source-access/negative-search provenance, but it supplies no state transition and should not be used to manufacture one.

## F-37 — BTG Pactual TIG Latin American Reforestation Strategy

**Recommendation: staged contextual/operational precision; no qualification, receipt or Investor Return state change.**

Proposed staging changes:

1. Add an evidence-bounded operating-company observation for Camapuã Agropecuária Ltda: more than 52,000 hectares acquired, with 12,000 hectares under restoration, and BNDES-approved R$200 million debt finance.
2. Add/refresh operational observations for more than eight million seedlings and restoration activity across more than 20,000 acres during 2024. Preserve the source units and periods; do not reconcile acres and hectares by assumption.
3. State the intended mixed operating model more precisely: commercial FSC tree farms on approximately half the portfolio and protection/restoration with carbon-credit generation on the balance.
4. Preserve Microsoft and Meta contracts as contracted carbon offtakes. Do not promote them to realised carbon receipts.

Canonical states that must remain:

- `vehicle_entity: null`; the named Camapuã company is an operating/portfolio entity, not proven to be the Strategy's own Vehicle entity.
- `b2_4: unresolved` and `qualification: unresolved`; the new evidence does not identify the contracting seller or establish that the Strategy entity receives/organises the offtakes.
- no timber `economic_support` Leg; no sale, buyer or receipt is established.
- no realised carbon receipt.
- `investor_return.form: unresolved`; no LP distribution relationship is established.
- no payment-to-LP bridge or source allocation.

The Camapuã acquisition, company debt and underlying forestry activity must remain cross-level/contextual unless a transaction document establishes a canonical relationship at the Strategy boundary.

## F-128 — TPUT / Carlshead Farm BNG habitat bank

**Recommendation: staged factual update to acquisition/deployment; projected and realised states remain separate.**

Proposed staging changes:

1. Update `F-128-L2.amount` from undisclosed/null to approximately GBP 6 million, retaining `economic_type: capital_deployed`, with the manager disclosure as basis. This is the farm acquisition/deployment amount, not realised Nature revenue or Investor Return.
2. Register NatureReturn as the evidenced operating partner in a contextual/operating-role observation. Do not replace TPUT as Vehicle or infer that NatureReturn receives BNG revenue.
3. Preserve the approximately 984 biodiversity units and approximately GBP 17 million over ten years as projected quantities/revenue only.
4. Preserve the base-case low-double-digit unlevered IRR as a modelled asset-level observation. Do not encode it as realised Investor Return, trust distribution or cash receipt.
5. Preserve existing agricultural income/residual land value as capital-preservation thesis/observation unless a concrete income Leg is independently evidenced.

Canonical states that must remain:

- `F-128-L1.realisation: prospective`.
- no released, allocated or sold Carlshead unit is established.
- no realised receipt or trust-to-investor distribution path is established.
- BNG mechanism demand does not prove a Carlshead sale.
- P-07/P-14 allocation boundary and the prohibition on attributing trust-level capital/revenue/return to the Carlshead allocation remain unchanged.

## F-134 — Sienna Biodiversity Private Credit Fund

**Recommendation: staged substantive operating/debt-service update; qualification remains unresolved.**

Proposed staging changes:

1. Register GreenPods as an Entity.
2. Add a realised `capital_deployment` Leg from an unresolved Fund-entity endpoint to GreenPods for the EUR 2 million mortgage-backed sustainability-linked loan. Use `deployment_class: ordinary_return_seeking_deployment` and preserve the specific planting/equipment/irrigation/soil-and-ecosystem-rehabilitation purpose in evidence.
3. Classify the GreenPods loan's organic/regenerative-agriculture margin adjustment as `nature_relationship: terms`, not an existence payment. The lower interest rate is a financing term, not a Nature-linked Payment.
4. Add a separate contracted `revenue_in` Leg from GreenPods to the unresolved Fund-entity endpoint for borrower interest/debt service, with `support_type: earned_revenue_or_payment`, `revenue_source: credit_service`, `nature_relationship: terms` and `realisation: contracted`. No realised interest receipt is evidenced.
5. Add the credit-service Leg to Object-level `economic_support` and update the Object operation state from unresolved to operating on the evidence of executed lending.
6. Preserve the Le Printemps des Terres and KEON financings as separately evidenced observations until the exact Fund share, counterparties and terms can be represented without aggregation or inference.

Canonical states that must remain:

- borrower crop, biomethane or customer revenue is not Fund revenue; the Fund-boundary source is borrower interest/debt service.
- `vehicle_entity` remains unresolved absent a named Fund legal entity.
- `b2_3`, `b2_4` and overall qualification remain unresolved: terms alone do not satisfy frozen R11, and no valid P-14 allocation/existence path is established.
- coupon, amortisation, maturity, realised payment performance and the exact Fund share of the KEON financing remain unresolved.
- no capital-provider distribution or return bridge is inferred.

## F-12 — Amazon Reforestation Fund

**Recommendation: staged Entity/provenance strengthening only; no Fund-level cash, credit-delivery or return Leg.**

Proposed staging changes:

1. Enrich `EN-AMAZON-REFORESTATION-FUND` with the evidenced legal identity `THE AMAZON REFORESTATION FUND FUNDO DE INVESTIMENTO EM PARTICIPAÇÕES MULTIESTRATÉGIA IS`, CNPJ 45.790.356/0001-04, with Mombak Gestora de Recursos Ltda as manager and TMF Brasil as administrator.
2. Strengthen the B2.1/entity evidence with CVM operating-fund and investee-holding records.
3. Add a bounded observation that Microsoft attributes supply of up to 1.5 million removals by 2032 to the Fund operated by Mombak, while other public wording describes Mombak as supplier/contracting party.

Canonical states that must remain:

- `b2_2`, `b2_3`, `b2_4` and qualification remain unresolved.
- no Microsoft → Fund cash-revenue Leg.
- no Fund → Microsoft credit-delivery Leg.
- no Fund/investee credit or cash ownership path.
- no LP distribution or payment-to-return attribution.

The exact contract signature, payment recipient, credit ownership and cash ownership across Fund, manager and investee companies remain missing. Public attribution to the Fund strengthens identity and association; it does not establish the directional contracting/payment/ownership path needed for a canonical Leg.

## P0 decision summary

| Record | Gate recommendation | Canonical state transition at this gate |
|---|---|---|
| F-10 | No semantic update; provenance/search note only if later staged | None |
| F-37 | Contextual/operational precision only | None |
| F-128 | Stage ~GBP 6m acquisition and NatureReturn role; preserve projections | None — staging proposal only |
| F-134 | Stage realised deployment + contracted Fund-boundary credit service | None — staging proposal only |
| F-12 | Stage legal-entity/provenance strengthening | None |

**Canonical edits performed:** NONE.
