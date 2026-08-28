# Batch 1 — n=10 economic reconstruction product test

**Date:** 2026-08-28

**Status:** Product HQ-authorised product test complete; no new adjudication or research

**Canonical dataset:** `database/source/batch_01_adjudicated.yaml`

**Canonical promotion commit:** `abb9881aecd4c1f29dfbc312da8821f10ca512e3`

**Test universe:** exactly the ten canonical Batch-1 candidates: three qualifying Objects, six
unresolved/representation-valid Objects, and rejected candidate F-118

## 1. Test boundary and reading rules

This test asks whether the canonical V1 representation can reconstruct each candidate's economic story.
It is not adjudication, research, a completeness exercise, or a review of Methodology, schema or validator
semantics. It changes no canonical record. Every statement below is derived only from the promoted YAML.

Each stage is classified `ESTABLISHED`, `UNRESOLVED` or `NOT_APPLICABLE`. `ESTABLISHED` means that the
canonical record represents the stage; it does not imply that an amount is known, a relationship is
realised, or the Object qualifies. A prospective or contracted relationship can therefore establish a
stage when canonical evidence establishes that relationship in that state. `UNRESOLVED` is retained
where the canonical record stops. `NOT_APPLICABLE` is used only where canonical economics affirmatively
make a stage inapplicable, including no financial return, or where rejection before Object formation means
there is no applicable Object-level chain to test.

The stages remain distinct. A Capital Provider is not treated as a Payer merely because it supplies
capital. An economic source is not treated as a Nature-linked payment. A Nature-linked payment is not
treated as support for Investor Return without the governed attribution link. The Investor Return stage
tests whether return is represented; the separate batch linkage metric tests whether a Nature-linked
payment supports that return.

## 2. Record reconstructions

### F-03 — Rewilding Europe Capital

**Qualification state:** `unresolved` (`met / met / unresolved / unresolved`)

| Stage | State | Canonical support |
|---|---|---|
| Capital Provider | ESTABLISHED | EIB is identified on contracted capital-in F-03-L1; Dutch Postcode Lottery is identified on unresolved-support capital-in F-03-L2. Amount and terms remain unresolved. |
| Structure | ESTABLISHED | F-03#rec is an identifiable Vehicle; `vehicle_entity` is Rewilding Europe Capital and lifecycle existence is established. |
| Deployment | ESTABLISHED | F-03-L3 records EUR 2.3m of realised ordinary return-seeking loans from the facility. |
| What is financed | ESTABLISHED | F-03-L3 identifies the recipient class as enterprises that received a Rewilding Europe Capital loan; the canonical record does not establish the financed object as Nature as such. |
| Economic Source | ESTABLISHED | `economic_support` derives credit-service revenue from borrower interest and principal on F-03-L4. Realised receipt is unresolved. |
| Payment Counterparty | ESTABLISHED | F-03-L4 identifies the borrower class constituted by 22 evidenced loans. |
| Nature-linked Payer / Payment | UNRESOLVED | B2.3 is unresolved: no Nature-payment component, designated allocation or qualifying Nature-object relationship is established; the loan deployment's Payer state is `not_applicable`. |
| Investor Return | UNRESOLVED | `investor_return.form` and attribution are unresolved; no capital-return Leg is evidenced. |

**First material break:** `evidence_missing` — at Nature-linked Payer / Payment, because canonical evidence
does not establish a Nature-payment component or other B2.3 path.

**Economic reconstruction:** EIB and Dutch Postcode Lottery support enter the identifiable facility, which
has deployed EUR 2.3m in loans to enterprises and is economically supported by borrower credit-service
payments, but the evidence does not establish a Nature-linked payment or an Investor Return path.

### F-10 — World Bank (IBRD) Amazon Reforestation-Linked Outcome Bond, due 31 July 2033

**Qualification state:** `qualifies` (`met / met / met / met`)

| Stage | State | Canonical support |
|---|---|---|
| Capital Provider | ESTABLISHED | F-10-L1 identifies the class of institutional subscribers and records USD 225m realised at issuance. |
| Structure | ESTABLISHED | The named IBRD bond is an identifiable operating Vehicle with IBRD as `vehicle_entity`. |
| Deployment | ESTABLISHED | F-10-L4 records contracted USD 36m mobilisation from IBRD to Mombak as procurement in substance. |
| What is financed | ESTABLISHED | F-10-L4 establishes support for Mombak's reforestation activity and carbon outcome. |
| Economic Source | ESTABLISHED | `economic_support` derives prospective carbon-payment revenue on F-10-L5. |
| Payment Counterparty | ESTABLISHED | HSBC is the identified immediate counterparty delivering CRU revenue to IBRD on F-10-L5; whether it is principal or conduit remains unresolved. |
| Nature-linked Payer / Payment | ESTABLISHED | F-10-L4 establishes a contracted Nature payment by the investor class through foregone coupon economics; the later F-10-L5 carbon-payment Payer remains unknown and is not silently resolved to Microsoft. |
| Investor Return | ESTABLISHED | F-10-L2 establishes the fixed coupon; F-10-L3 establishes a prospective outcome-linked coupon specifically attributed to the carbon-payment engine. |

**First material break:** `NONE` — the full applicable chain is established, while phase-specific Payer
identity and amounts remain bounded unresolved details.

**Economic reconstruction:** Institutional investors fund the USD 225m IBRD bond, whose foregone-coupon
economics mobilise USD 36m for Mombak reforestation, while prospective CRU revenue through HSBC supports
the variable outcome-linked coupon alongside the fixed coupon.

### F-37 — BTG Pactual Timberland Investment Group — Latin American Reforestation Strategy

**Qualification state:** `unresolved` (`met / met / met / unresolved`)

| Stage | State | Canonical support |
|---|---|---|
| Capital Provider | ESTABLISHED | F-37-L1 identifies the limited-partner class and USD 1.24bn raised at final close. |
| Structure | ESTABLISHED | The Latin American Reforestation Strategy is an identifiable Vehicle; its vehicle entity remains unresolved and the manager is not substituted. |
| Deployment | UNRESOLVED | No capital-deployment Leg is represented. |
| What is financed | UNRESOLVED | The strategy describes reforestation/timberland activity, but no deployment relationship establishes the financed endpoint in the chain. |
| Economic Source | ESTABLISHED | `economic_support` derives carbon-payment revenue from F-37-L2 and F-37-L3. |
| Payment Counterparty | ESTABLISHED | Microsoft and Meta are identified counterparties on separate contracted offtake Legs. |
| Nature-linked Payer / Payment | ESTABLISHED | Microsoft and Meta are identified Payers for contracted carbon-removal-credit payments. |
| Investor Return | UNRESOLVED | No capital-return Leg or distribution mechanism is evidenced; return form and attribution remain unresolved. |

**First material break:** `evidence_missing` — at Deployment, because no deployment relationship is
represented.

**Economic reconstruction:** Limited partners supplied USD 1.24bn to the identifiable strategy and
Microsoft and Meta contracted separately for carbon removals, but the canonical story cannot connect that
capital through an evidenced deployment or onward to Investor Return.

### F-73 — Gabon Blue Bond — debt conversion for ocean conservation, August 2023

**Qualification state:** `unresolved` (`met / met / met / unresolved`)

| Stage | State | Canonical support |
|---|---|---|
| Capital Provider | UNRESOLVED | F-73-L1 records USD 500m realised capital-in, but its provider endpoint is unknown. |
| Structure | ESTABLISHED | The Gabon Blue Bond is an identifiable Vehicle; its `vehicle_entity` remains unresolved. |
| Deployment | ESTABLISHED | F-73-L2 records realised ordinary return-seeking deployment to Gabon. |
| What is financed | ESTABLISHED | F-73-L2 and contractual-term F-73-L5 represent refinancing with marine-conservation terms; the separate Nature payment is not collapsed into deployment. |
| Economic Source | ESTABLISHED | `economic_support` derives credit-service revenue from Gabon's contracted debt-service Leg F-73-L6. |
| Payment Counterparty | ESTABLISHED | Gabon is the identified counterparty supplying debt service on F-73-L6, although the receiving Vehicle endpoint remains unknown. |
| Nature-linked Payer / Payment | ESTABLISHED | F-73-L3 identifies Gabon as Payer of contracted USD 5m annual biodiversity contributions. |
| Investor Return | ESTABLISHED | F-73-L7 establishes a contracted coupon supported by general Vehicle economics. No link to the conservation payments is established. |

**First material break:** `counterparty_unidentified` — at Capital Provider, whose endpoint is unknown on
F-73-L1.

**Economic reconstruction:** An unidentified capital-provider class funded the USD 500m blue-bond
structure, which deployed financing to Gabon, while Gabon owes both debt service and separate conservation
payments and investors receive a coupon not attributed to those Nature-linked payments.

### F-108 — Rebalance Earth — RE(Darwin) UK catchment fund

**Qualification state:** `unresolved` (`met / unresolved / unresolved / unresolved`)

| Stage | State | Canonical support |
|---|---|---|
| Capital Provider | UNRESOLVED | No capital-in relationship is evidenced at fund level. |
| Structure | ESTABLISHED | RE(Darwin) is identifiable as a Vehicle, while lifecycle existence and operation remain unresolved. |
| Deployment | UNRESOLVED | The Object has no Legs; no fund-level deployment is evidenced. |
| What is financed | UNRESOLVED | Catchment outcomes and target activities are described, but no financed relationship is established. |
| Economic Source | UNRESOLVED | No `economic_support` entry exists; three stated revenue mechanisms are not executed relationships. |
| Payment Counterparty | UNRESOLVED | No executed payment counterparty is represented. |
| Nature-linked Payer / Payment | UNRESOLVED | No executed Nature-linked payment or Payer is represented. |
| Investor Return | UNRESOLVED | Target return does not establish a return; form and attribution are unresolved. |

**First material break:** `evidence_missing` — at Capital Provider, because no fund-level capital-in
relationship is evidenced.

**Economic reconstruction:** RE(Darwin) is identifiable as a proposed catchment-fund Vehicle with stated
revenue mechanisms, but reconstruction stops before capital entry because no fund-level relationship is
evidenced.

### F-114 — ProFloresta+ Amazon restoration credit auction (Petrobras / BNDES)

**Qualification state:** `unresolved` (`unresolved / met / met / unresolved`)

| Stage | State | Canonical support |
|---|---|---|
| Capital Provider | ESTABLISHED | F-114-L4 identifies BNDES as the prospective concessional finance provider to awarded suppliers; amount is unresolved. |
| Structure | UNRESOLVED | B2.1 is unresolved: canonical evidence does not settle whether ProFloresta+ is one identifiable Mechanism or a programme containing separate supplier transactions. |
| Deployment | UNRESOLVED | No capital-deployment Leg is represented; F-114-L4 is prospective capital-in to suppliers. |
| What is financed | ESTABLISHED | The canonical supplier Legs concern prospective Amazon restoration carbon credits, and F-114-L4 concerns finance for awarded restoration-credit suppliers. |
| Economic Source | UNRESOLVED | No qualified Object-level `economic_support` entry is derived because Object identity and receiving-side qualification remain unresolved. |
| Payment Counterparty | ESTABLISHED | Systemica, brCarbon and re.green are separate identified prospective suppliers/counterparties on F-114-L1–L3. |
| Nature-linked Payer / Payment | ESTABLISHED | Petrobras is the identified prospective Payer for restoration carbon credits on all three supplier Legs. |
| Investor Return | UNRESOLVED | Return form is unresolved; attribution is `not_applicable` because no capital-return form exists to attribute. |

**First material break:** `evidence_missing` — at Structure, because canonical evidence does not settle
whether the programme is one identifiable Mechanism.

**Economic reconstruction:** BNDES is expected to finance three separately identified suppliers whose
prospective restoration credits Petrobras would purchase, but the reconstruction cannot settle the
programme's Object boundary or derive Object-level economic support and Investor Return.

### F-121 — WWF France — Nature Impact

**Qualification state:** `qualifies` (`met / met / met / met`)

| Stage | State | Canonical support |
|---|---|---|
| Capital Provider | ESTABLISHED | F-121-L1 identifies the class of French corporate and major-donor contributors and EUR 2m raised. These contributors are non-return funders, not investors. |
| Structure | ESTABLISHED | Nature Impact is an identifiable operating Vehicle with WWF France as `vehicle_entity`. |
| Deployment | ESTABLISHED | F-121-L2 establishes realised downstream payments to selected forest owners/project holders. |
| What is financed | ESTABLISHED | The payments compensate owners for maintaining or improving forest biodiversity; F-121-L3 establishes the associated ORE contractual terms. |
| Economic Source | ESTABLISHED | `economic_support` derives a philanthropic grant from F-121-L1. |
| Payment Counterparty | ESTABLISHED | The contributing French companies and major donors form the evidenced payment-counterparty class. |
| Nature-linked Payer / Payment | ESTABLISHED | The contributor class is the Nature Payer for realised biodiversity-outcome funding; downstream deployment does not create a second Payer. |
| Investor Return | NOT_APPLICABLE | Canonical `investor_return.form` is `no_financial_return`, with attribution `not_applicable`. |

**First material break:** `NONE` — the full applicable chain is established and Investor Return is
affirmatively not applicable.

**Economic reconstruction:** French corporate and major-donor contributors provided EUR 2m without
financial return to WWF France's Nature Impact Vehicle, which passes the identified biodiversity payment
downstream to forest owners under environmental obligations.

### F-128 — Threadneedle Property Unit Trust — Carlshead Farm BNG habitat bank

**Qualification state:** `qualifies` (`met / met / met / met`)

| Stage | State | Canonical support |
|---|---|---|
| Capital Provider | NOT_APPLICABLE | The canonical record is a governed allocation within a pre-existing open-ended trust; lifecycle capital formation is `not_applicable`, and P-07 forbids importing trust-level capital into the allocation without separate evidence. |
| Structure | ESTABLISHED | TPUT is the identified Vehicle and the 365-acre Carlshead Farm habitat-bank allocation supplies the governed qualification path. |
| Deployment | ESTABLISHED | F-128-L2 records realised acquisition of the farm by TPUT at an undisclosed price. |
| What is financed | ESTABLISHED | The record bounds the Nature activity to 365 acres allocated for approximately 984 biodiversity units; F-128-L3 records a contracted conservation covenant. |
| Economic Source | ESTABLISHED | `economic_support` derives prospective biodiversity-unit revenue from F-128-L1. |
| Payment Counterparty | ESTABLISHED | F-128-L1 identifies the statutory class of BNG-liable developers required to buy off-site units. |
| Nature-linked Payer / Payment | ESTABLISHED | The developer class is the Payer for prospective biodiversity-unit purchases; GBP 17m is projected, not realised. |
| Investor Return | UNRESOLVED | Unit-holder return form and attribution are unresolved, and trust-level return is not imported into the allocation. |

**First material break:** `return_unresolved` — at Investor Return, the first unresolved stage in the
applicable chain.

**Economic reconstruction:** TPUT acquired Carlshead Farm and allocated 365 acres to a contracted habitat
bank expected to sell biodiversity units to BNG-liable developers, but no unit-holder return is evidenced
or attributed to that revenue.

### F-134 — Sienna IM — Sienna Biodiversity Private Credit Fund

**Qualification state:** `unresolved` (`met / met / unresolved / unresolved`)

| Stage | State | Canonical support |
|---|---|---|
| Capital Provider | ESTABLISHED | F-134-L1 identifies Malakoff Humanis and its contracted EUR 100m commitment; EIF separately provides EUR 60m risk cover on F-134-L2. |
| Structure | ESTABLISHED | The fund is an identifiable launched Vehicle, while `vehicle_entity` remains unresolved and the manager is not substituted. |
| Deployment | UNRESOLVED | No loan, borrower or deployment is evidenced. |
| What is financed | UNRESOLVED | The Nature mandate is stated, but canonical evidence does not establish what the fund finances at loan level. |
| Economic Source | UNRESOLVED | The Object has no `economic_support` entry. |
| Payment Counterparty | UNRESOLVED | No borrower payment or revenue counterparty is represented. |
| Nature-linked Payer / Payment | UNRESOLVED | No Nature-linked payment or Payer is represented; the EIF guarantor is not treated as a Payer. |
| Investor Return | UNRESOLVED | No capital-return or revenue relationship is evidenced; form and attribution remain unresolved. |

**First material break:** `evidence_missing` — at Deployment, because no loan, borrower or deployment is
evidenced.

**Economic reconstruction:** Malakoff Humanis committed EUR 100m and EIF supplied EUR 60m risk cover to
the identifiable private-credit fund, but reconstruction stops at deployment because no borrower, loan,
financed activity, revenue or Investor Return is evidenced.

### F-118 — RE.bound Resilience Bond (Program)

**Qualification state:** `does_not_qualify`; disposition `rejected_no_entity_retained`

| Stage | State | Canonical support |
|---|---|---|
| Capital Provider | NOT_APPLICABLE | Rejection under B1/B3 leaves no Object-level capital chain; no specific transaction is established. |
| Structure | NOT_APPLICABLE | The programme report affirmatively says it describes no specific financial transaction; the framework is not an identifiable Vehicle or governed Mechanism under B1. |
| Deployment | NOT_APPLICABLE | No Object or transaction exists in the canonical representation through which capital can be deployed. |
| What is financed | NOT_APPLICABLE | The conceptual resilience-rebate design is preserved as an observation, not encoded as a financed relationship. |
| Economic Source | NOT_APPLICABLE | No Object-level economic-support relationship applies. |
| Payment Counterparty | NOT_APPLICABLE | No Object-level payment counterparty applies; programme participants are not retained as Entities. |
| Nature-linked Payer / Payment | NOT_APPLICABLE | The conceptual sponsor/rebate observation is not an evidenced transaction or Nature payment. |
| Investor Return | NOT_APPLICABLE | No issued instrument or Object-level investor-return relationship applies. |

**First material break:** `not_applicable` — the candidate is affirmatively rejected before an applicable
Object-level reconstruction chain exists.

**Economic reconstruction:** RE.bound remains a conceptual resilience-bond framework whose own recovered
programme evidence establishes no specific transaction, so no canonical Object-level economic chain is
applicable.

## 3. Batch-level results

All metrics are descriptive of these ten candidates only.

| Metric | Result | Basis |
|---|---:|---|
| n tested | 10/10 | 3 qualifying Objects + 6 unresolved Objects + rejected F-118 |
| Full applicable chain established | 2/10 | F-10 and F-121; `NOT_APPLICABLE` Investor Return on F-121 is a complete applicable chain, not a break |
| Capital → Deployment established | 3/10 | F-03, F-10 and F-121 have Capital Provider, Structure and Deployment established; F-128 has established Structure/Deployment but Capital Provider is correctly `NOT_APPLICABLE` at the allocation boundary |
| Economic Source established | 6/10 | F-03, F-10, F-37, F-73, F-121 and F-128 |
| Nature-linked Payment established | 6/10 | F-10, F-37, F-73, F-114, F-121 and F-128 |
| Investor Return established where applicable | 2/8 | F-10 and F-73 established; F-121 and F-118 are excluded as `NOT_APPLICABLE`; the other six are unresolved |
| Nature-linked Payment → Investor Return linkage established where applicable | 1/5 | F-10 only among F-10, F-37, F-73, F-114 and F-128; F-121 has no applicable Investor Return |

### First-material-break distribution

| Approved reason | Count | Records |
|---|---:|---|
| `NONE` | 2 | F-10, F-121 |
| `evidence_missing` | 5 | F-03, F-37, F-108, F-114, F-134 |
| `counterparty_unidentified` | 1 | F-73 |
| `return_unresolved` | 1 | F-128 |
| `not_applicable` | 1 | F-118 |
| `payer_unresolved` | 0 | — |
| `economic_source_unresolved` | 0 | — |
| `return_attribution_unresolved` | 0 | — |
| `other_existing_model_reason` | 0 | — |

### Qualification distribution

| Canonical qualification state | Count | Records |
|---|---:|---|
| `qualifies` | 3 | F-10, F-121, F-128 |
| `unresolved` | 6 | F-03, F-37, F-73, F-108, F-114, F-134 |
| `does_not_qualify` / rejected | 1 | F-118 |

### Recurring pattern and recurring evidence break

**Recurring reconstruction pattern:** Within n=10, V1 repeatedly keeps capital, deployment, Nature-linked
payments, general economic support and Investor Return as separate relationships. This is most visible in
F-10, F-73 and F-121, where a Nature-linked payment can be shown without treating every capital provider,
conduit, deployment or return as the same flow.

**Recurring evidence break:** The dominant first-break reason is `evidence_missing` (5/10), most often
because an evidenced or identifiable structure lacks the next relationship needed to continue through
deployment or the Nature-payment path. Separately, Investor Return is unresolved in six of the eight
candidates where it is applicable, and only F-10 establishes Nature-payment-to-return attribution.

## 4. Empirical model failure test

**NO.** No Batch-1 candidate contains an economically material relationship needed for this reconstruction
that the V1 representation cannot express. The stopping points above are represented as governed
unresolved, not-applicable or rejected states. F-118's avoided-loss/resilience-rebate observation poses an
empirical and methodological question, but canonical evidence does not establish a transaction or the
ecological mediation needed to make that relationship a required represented fact in this test.

**NO EMPIRICAL V1 REPRESENTATION FAILURE OBSERVED IN BATCH 1.**

## 5. Secondary homepage demonstrator observation

These are promising records for further Product HQ consideration, not publication-ready selections.

| Record | Why promising | Strongest visible directory-vs-FTM distinction | Relevant unresolved/negative finding | Material limitation |
|---|---|---|---|---|
| F-10 — Amazon Reforestation-Linked Outcome Bond | The complete applicable chain includes named structure, capital, deployment, carbon-payment economics and two distinct return components. | FTM separates the bondholders' capital, foregone-coupon deployment, HSBC-facing CRU flow, unknown later-phase Payer and the variable coupon instead of presenting one undifferentiated “green bond” flow. | Later-phase carbon-payment Payer identity and amount remain unresolved; payments are prospective. | The two-phase Payer logic and fixed-versus-variable return need careful visual explanation. |
| F-121 — WWF France Nature Impact | A short, realised and complete non-return story is understandable without extensive Methodology. | FTM shows contributors as Nature Payers without relabelling them as investors, and shows downstream forest-owner payment without inventing a second Payer. | Payer benefit and deployment conditionality remain unresolved; contributors receive no financial return. | It demonstrates philanthropic Nature finance rather than an investable-return case. |
| F-128 — Carlshead Farm BNG habitat bank | The allocation boundary, statutory payer class, financed habitat and prospective revenue form a legible story with a meaningful stopping point. | FTM distinguishes the 365-acre governed allocation from the whole trust and refuses to import trust-level capital or return into it. | No executed biodiversity-unit sale or unit-holder return is evidenced; payer benefit is unresolved. | Prospective revenue and the allocation/trust boundary could be mistaken for realised fund performance without prominent state labels. |

## 6. Product limitations observed

The model holds, but the test exposes a material product/usability limitation before Production Baseline
Freeze: an eight-stage linear display can imply a single continuous flow even when V1 correctly represents
parallel phases, different counterparties, non-return capital, or an allocation boundary. A product view
must therefore show relationship identity and lifecycle state, surface `UNRESOLVED` and `NOT_APPLICABLE`
as first-class results, and display Nature-payment-to-Investor-Return attribution separately from the
existence of either element. Otherwise F-10 could imply Microsoft is the proven Payer on the HSBC flow,
F-73 could imply conservation payments support the coupon, F-121 could turn donors into investors, and
F-128 could import trust economics into the farm allocation.

This is a presentation and comprehension limitation revealed by the product test, not an empirical V1
representation failure and not a request to change Methodology, schema or canonical data.

## 7. Verdict

**B — PASS WITH MATERIAL PRODUCT LIMITATION — model holds but output reveals material product/usability
limitation needing Product HQ attention before Production Baseline Freeze.**

V1 reconstructs or explicitly stops the ten heterogeneous stories without empirical representation
failure. Two full applicable chains are established; the other records stop at evidence-bounded unresolved,
not-applicable or rejected states. The material limitation is the risk that a linear product presentation
collapses relationships and thereby implies unsupported continuity, Payer identity or return attribution.

No Production Baseline Freeze, Batch 2, corpus migration, further research or corpus-wide claim was begun.
