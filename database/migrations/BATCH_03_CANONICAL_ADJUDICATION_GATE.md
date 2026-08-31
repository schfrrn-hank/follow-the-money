# BATCH 3 CANONICAL ADJUDICATION GATE

**Date:** 2026-08-31

**Authority:** Product HQ authorisation to 01 Database & Schema

**Branch:** `adjudication/batch-03-canonical-gate-2026-08-31`

**Gate staging:** `database/staging/batch_03_adjudication_gate.yaml`

**P0 proposed updates:** `database/migrations/BATCH_03_P0_EXISTING_CORPUS_REFRESH_PROPOSALS.md`

**Research basis:** `research/OSTROM_BATCH_3_RESEARCH_DOSSIERS_AND_P0_CLOSURE_v1.md`

**Frozen baseline:** `database/migrations/V1_PRODUCTION_BASELINE_FREEZE.md`

**Promotion status:** **NOT PERFORMED**

**Reserves activated:** NONE. NYC Catskill/Delaware Watershed Protection, Belize Blue Bond/debt conversion and Even Flow remain inactive.

## 1. LCF3 `fund_distribution` semantic ruling

**OUTCOME A — MEDIUM-NEUTRAL. Proceed under existing V1.**

### Exact governing V1 text

`methodology/02_METHODOLOGICAL_CONSTITUTION_v1.5.md`, **E13. Financial Investor Return**:

> **Financial Investor Return** is financial value contractually expected or actually received by a capital provider because of its capital relationship with the Object, excluding the mere restoration of that provider's original principal.

E13 expressly distinguishes “dividend or distribution” and separately excludes non-financial/impact outcomes. It does not restrict financial value to cash.

`database/schema/MINIMUM_V1_MODEL_v1.0.md`, **Part 5.2 — Question B: how do capital providers receive return?**:

> `investor_return_form` on `capital_return` Legs: `fund_distribution`, `coupon`, `outcome_linked_payment`, `no_financial_return`, `unresolved`.

`methodology/V1_CODING_MANUAL_ECONOMIC_RECONSTRUCTION_ADDENDUM_v1.5.md`, **ER-06 — Financial Investor Return is capital-side**:

> Distinguish in basis and amount semantics: … dividend/distribution …

and:

> Impact is not Financial Investor Return. Principal repayment alone is not positive return on capital. Where a distribution combines principal and return without separation, do not classify the whole amount as return.

### Ruling and reasoning

The controlling definition is economic-function based: financial value received because of the capital relationship. Neither E13, Part 5.2 nor ER-06 adds a cash-only settlement condition. `fund_distribution` therefore types the fund-to-capital-provider distribution function independently of settlement medium.

An evidenced in-kind distribution of transferable carbon credits may be represented as:

- `function: capital_return`;
- `investor_return_form: fund_distribution`;
- evidence-specific settlement-medium text (`in-kind carbon credits`) carried as a descriptive attribute, not as a new controlled-vocabulary value;
- the relationship's actual prospective/contracted/realised state; and
- explicit uncertainty where principal and positive return are not separable.

This does not turn the in-kind return into cash, a Nature-linked Payment, realised delivery or a new return-form value. For LCF3 the direct in-kind distribution has `attribution: not_applicable`, because the credit distribution is itself the Investor Return relationship and no separate Nature-linked payment-to-return engine is claimed. The two cash entitlements remain separate `fund_distribution` Legs supported prospectively by the carbon-payment engine.

**LCF3 empirical representation failure:** NONE.

## 2. Adjudication results — eight approved candidates

### 2.1 Yuba I Forest Resilience Bond

**Object:** Vehicle — FRB Yuba Project I LLC.

**Qualification:** `qualifies` (`met / met / met / met`).

**Basis:** A named approximately USD 4 million Vehicle has external lenders, NFF implementation, CAL FIRE reimbursement and Yuba Water service-payment counterparties. CAL FIRE reimbursement for eligible restoration work and Yuba Water's ecologically mediated service payments provide two existence relationships; the Vehicle is the receiving/organising entity.

**Representation:** Five Legs keep lender capital, NFF deployment, CAL FIRE public reimbursement, Yuba Water ecosystem-service payment and lender return separate. Avoided wildfire/sediment/water-supply costs remain payer rationale, not a payment or source.

**Payer / source:** CAL FIRE pays the bounded public reimbursement; Yuba Water pays the bounded service relationship. Capital providers are not substituted as Payers. Sources are non-return public funding plus ecosystem-service payment.

**Lifecycle:** qualifying payments realised; all investor capital reported returned in 2023. Final source-to-principal/interest/fee allocation remains unresolved.

**Representation issue:** ordinary loan/private-credit interest and principal repayment cannot be typed faithfully under the frozen Investor Return vocabulary. See §4.

### 2.2 Costa Rica FONAFIFO PES

**Object:** Mechanism — national statutory PSA programme.

**Qualification:** `qualifies` (`met / met / met / met`).

**Basis:** Law, regulations, manuals, contract rules, monitoring and FONAFIFO governance establish the P-15 rule system. The evidenced 2025 round has 622 contracts, CRC 2.5 billion and monitored forest environmental-service obligations.

**Representation:** Public-revenue funding into FONAFIFO and FONAFIFO-to-landholder programme payments are separate. Fuel purchasers/taxpayers and water users are upstream sources/incidence classes; they are not substituted as Payers on landholder contracts.

**Payer / source:** FONAFIFO is the contractual programme Payer. The Government public-revenue pool provides non-return public funding. No Investor Return applies.

**Lifecycle:** continuing programme/payment activity. Current source split, contract-specific performance and additionality remain unresolved.

### 2.3 &Green Fund

**Object:** Vehicle — Stichting andgreen.fund.

**Qualification:** `unresolved` (`met / met / unresolved / unresolved`).

**Basis:** The Fund, capital instruments, actual lending and audited interest receipts are established. Landscape Protection Plans and environmental/social conditions establish Nature-related lending terms. They do not, on the reviewed evidence, establish an existence payment whose object is Nature as such or all four P-14 antecedents for a designated allocation. A mandate, eligibility criteria or Nature terms cannot be silently promoted into an allocation.

**Representation:** Capital in, ordinary return-seeking loan deployment and realised borrower interest remain separate.

**Payer / source:** At the Fund boundary, borrower interest/debt service is `credit_service`. Borrower commodity revenue is not imported. Nature affects terms; borrower debt service is not a Nature-linked Payment and has no Nature Payer.

**Lifecycle:** Fund/lending operations and 2023 interest receipts realised. Capital-provider rights/distributions, post-2023 consolidated performance and a qualifying existence/allocation path remain unresolved.

### 2.4 Livelihoods Carbon Fund #3

**Object:** Vehicle — LCF3 sub-fund of the Luxembourg SICAV-RAIF.

**Qualification:** `qualifies` (`met / met / met / met`).

**Basis:** The EUR 150 million first-close capital base is assigned to a disclosed 24-year Nature-based carbon-project portfolio. The P-14 allocation antecedents and P-07 boundary are satisfied at LCF3; no narrower financing Vehicle is evidenced.

**Representation:** Corporate-investor capital, financial-investor capital and GEF equity remain separate. Deployment, prospective carbon-payment receipts, corporate in-kind credit distribution, financial-investor cash distribution and GEF cash repayment are separate Legs. LCF1/2 and F-10/F-12 economics are excluded.

**Return:** `fund_distribution` is medium-neutral under §1. The in-kind credit entitlement is not cash and has no separate payment-to-return attribution. Cash distribution and GEF repayment are prospectively attributed to carbon-payment monetisation under evidenced instrument mechanics.

**Lifecycle:** capital formation and deployment are established; LCF3-specific issuance, credit delivery, offtake, cash distribution and GEF repayment remain prospective/unresolved.

### 2.5 US Clean Water Act §404 mitigation banking

**Object:** Mechanism — bounded federal compensatory-mitigation bank pathway.

**Qualification:** `qualifies` (`met / met / met / met`).

**Basis:** The 2008 Rule and implementing regulations establish participant classes, economic object, formation/release rules, service areas, ledgers, conditions and transfer of mitigation responsibility.

**Representation:** One class-level continuing transfer Leg represents actual permittee-to-approved-bank-sponsor credit purchases under the rule system. One separate term Leg represents release, monitoring, protection, assurance and enforcement rules. No fictitious bank-specific transaction, national price or market volume is authored.

**Payer / source:** The permittee purchasing credits to satisfy remaining §404 obligations is the class-identified Payer. Sale receipts are biodiversity-payment revenue to sponsors; the regulator is not the Payer and the Mechanism does not prescribe investor return.

**Lifecycle:** operating/continuing at Mechanism level. Sponsor costs, bank-specific releases, price/volume and distributions remain unresolved.

### 2.6 Bluefield Ranch Environmental Mitigation Bank

**Object:** Vehicle — Bluefield Ranch Environmental Mitigation Bank LLC.

**Qualification:** `qualifies` (`met / met / met / met`).

**Basis:** The independent LLC, permits, bank acreage and external counterparties establish a bank Vehicle. The City of Doral record evidences a USD 96,250 qualifying mitigation-credit payment to Bluefield.

**Representation:** The realised Doral relationship is separate from Port St. Lucie's prospective USD 93,500 estimate. Proposed/reservation evidence is not promoted to an executed payment.

**Payer / source:** Doral is the identified Payer on the realised transaction; Port St. Lucie is only the named prospective buyer. The source is biodiversity-payment revenue.

**Lifecycle:** at least one qualifying payment realised. Capital stack, released/sold-credit series, Port St. Lucie settlement, receipt allocation and Investor Return remain unresolved. Even Flow remains inactive.

### 2.7 New Zealand ETS permanent post-1989 forestry

**Object:** Mechanism — statutory permanent-forestry sub-mechanism effective 1 January 2023.

**Qualification:** `qualifies` (`met / met / met / met`).

**Basis:** Mandatory stock-change accounting, 50-year minimum commitment, restricted clear-felling, tagged NZUs and surrender/penalty rules establish the P-15 rule system and conditional transfer entitlement.

**Representation:** Crown issuance of tagged NZUs is non-cash `other_evidenced_support`, not a cash payment. No secondary-sale Leg is authored without a named permanent-category transaction.

**Payer / source:** Payer is `not_applicable` on Crown issuance. A later buyer could become a carbon-payment Payer only on separately evidenced trade facts.

**Lifecycle:** statutory entitlement contracted; a named permanent-category issuance/sale, price, financing and return remain unresolved.

### 2.8 Palau Pristine Paradise Environmental Fee

**Object:** Mechanism — statutory USD 100 ticket-linked fee and allocation rule.

**Qualification:** `qualifies` (`met / met / met / met`).

**Basis:** Law establishes passenger class, carrier collection/remittance, recipient shares and transfer rules. Only the separately quantified USD 40 per fee allocated to fisheries protection, marine-sanctuary administration and Green Fee/PAN is treated as Nature-directed. The other USD 60 is excluded.

**Representation:** Fee collection, three statutory downstream allocations and final expenditure remain separate. The USD 2 million FY2025 budget/availability figure and USD 626,000 FY2023 appropriation are not converted into receipt or expenditure.

**Payer / source:** International passengers are the class-identified Payers; carriers are intermediaries. The source is fee revenue. Downstream allocations refer to the upstream Payer Leg and do not double-count a Payer.

**Lifecycle:** fee collection realised; recipient allocations are contracted under statute; current recipient receipts and audited final conservation expenditure remain unresolved.

## 3. Qualification summary

| Candidate | Object class | B2 vector | State | Concise basis |
|---|---|---|---|---|
| Yuba I FRB | Vehicle | met/met/met/met | qualifies | realised restoration reimbursement and ecosystem-service payments at the SPV boundary |
| FONAFIFO PES | Mechanism | met/met/met/met | qualifies | statutory rules plus actual monitored public PES contracts/payments |
| &Green | Vehicle | met/met/unresolved/unresolved | unresolved | credit-service economics and Nature terms established; no valid P-14 allocation/existence path established |
| LCF3 | Vehicle | met/met/met/met | qualifies | valid EUR 150m designated allocation at the sub-fund boundary |
| CWA §404 banking | Mechanism | met/met/met/met | qualifies | bounded federal rule system governing actual class transfers |
| Bluefield Ranch | Vehicle | met/met/met/met | qualifies | independent bank plus evidenced Doral payment to the bank LLC |
| NZ ETS permanent forestry | Mechanism | met/met/met/met | qualifies | bounded statutory non-cash NZU entitlement and permanence rules |
| Palau PPEF | Mechanism | met/met/met/met | qualifies | mandatory fee rule with a separately quantified USD 40 Nature allocation |

**Gate denominator:** 8 candidates. **Qualifies:** 7. **Unresolved:** 1. **Does not qualify:** 0. These are Batch-3 gate findings only and support no corpus or market prevalence claim.

## 4. Representation issues encountered

### Concrete empirical V1 representation failure — Yuba lender return

- **Source record:** `B3-YUBA#frb-i`.
- **Relationship:** `B3-YUBA-L5`, FRB Yuba Project I LLC → Yuba I lenders.
- **Evidence:** all investor capital reported returned in 2023; lender rates reported at 4% commercial and 1% concessionary.
- **Attempted representation:** `function: capital_return` plus the frozen `investor_return_form` vocabulary.
- **Exact failure:** Frozen V1 has no value for ordinary loan/private-credit interest and no value for principal repayment. `coupon` would falsely turn a loan return into a bond coupon; `fund_distribution` would falsely turn debt service into a fund distribution; `no_financial_return` is contradicted by the reported rates. `unresolved` preserves the Leg without silent approximation, but cannot express the known economic form.
- **Why current terminal semantics are insufficient:** the uncertainty concerns the controlled vocabulary, not whether the relationship or form is evidenced. Encoding a known loan-interest form as evidence-`unresolved` conflates model absence with evidence absence.
- **Minimum possible change if separately authorised:** add governed, distinct Investor Return forms for ordinary loan/private-credit interest and principal repayment. No Object/Leg/Entity redesign is indicated.
- **Gate effect:** affected return-form construct stopped and documented. Yuba qualification and all unrelated Batch-3 adjudications continue. No vocabulary or validator change is made in flight.

### Non-failure representation disciplines

- LCF3 in-kind credits are representable under medium-neutral `fund_distribution`; no LCF3 failure.
- CWA rules are represented as bounded class/rule relationships, not fictitious individual trades.
- NZU issuance is separate from secondary-market cash.
- PPEF collection, allocation and expenditure are separate.
- Avoided cost is not encoded as payment.
- Capital Provider, Payer, Economic Source, Nature-linked Payment and Investor Return remain distinct.
- No continuous cashflow chain is forced through missing evidence.

**EMPIRICAL V1 REPRESENTATION FAILURE: Yuba I lender return — Frozen V1 cannot type evidenced ordinary loan/private-credit interest or principal repayment without misusing `coupon` or `fund_distribution`; the relationship is preserved as `unresolved` and the affected return-form issue is stopped.**

## 5. P0 existing-record update recommendations

Full field-level proposals and preservation constraints are in `database/migrations/BATCH_03_P0_EXISTING_CORPUS_REFRESH_PROPOSALS.md`.

| Record | Recommendation | Canonical state at this gate |
|---|---|---|
| F-10 | No semantic update; current contracted/prospective lifecycle, unknown HSBC→IBRD Payer and Microsoft cross-level observation already match the refresh | unchanged |
| F-37 | Stage operating-company/forestry precision only; no realised timber/carbon receipt, Vehicle entity, B2.4 or LP bridge | unchanged |
| F-128 | Stage approximately GBP 6m acquisition and NatureReturn operating-partner context; keep 984 units, GBP 17m and IRR forward-looking | unchanged; proposal only |
| F-134 | Stage EUR 2m realised deployment and separate contracted borrower credit-service source; keep Fund entity, B2.3/B2.4, realised debt service and investor return unresolved | unchanged; proposal only |
| F-12 | Stage legal-entity/CNPJ and attribution provenance; add no Microsoft cash, credit-delivery or LP-return Leg without the contracting/payment/ownership path | unchanged |

**Canonical records modified:** NONE.

## 6. Validation results

### Mandatory machine gate

```text
python3 database/schema/v1_migration_gate.py database/staging/batch_03_adjudication_gate.yaml
objects: 8   rejected/entity-only: 0   entities: 18   legs: 27   evidence pointers: 59
0 violations of implemented validation rules.
```

This is validator output, not proof that the manual was followed.

### Governed P-16/P-17 tests

```text
python3 -m unittest -v database/schema/tests/test_p16_p17_validator.py
Ran 27 tests
OK
```

- P-16: 16/16 PASS.
- P-17: 11/11 PASS.

### Parsed structural and semantic-integrity checks

- unique Object IDs: 8/8;
- unique Leg IDs: 27/27;
- Entity endpoint resolution: PASS;
- `existence`/`unclear` Payer-block presence and `terms`/`none` P-13 consequences: PASS on 27/27 Legs;
- unexpected/prose-like or accidental null-key mapping fragments after mechanical YAML correction: 0;
- qualification distribution: 7 `qualifies`, 1 `unresolved`;
- Nature Relationship distribution: 16 `existence`, 7 `terms`, 3 `none`, 1 `unclear`;
- realisation distribution: 12 `realised`, 6 `continuing`, 5 `prospective`, 4 `contracted`;
- evidence pointers: 59 — 55 explicit/explicit-fact/high and 4 explicit/analyst-interpretation/medium;
- unusually high explicit/high share investigated: the gate is based on a deliberately curated eight-record research packet citing primary legal, official and transaction materials, not a legacy-record-only migration; every analytical classification remains medium and this distribution supports no generalisation;
- frozen-baseline SHA-256 values: exact match to the registered Production Baseline;
- canonical Batch 1 and Batch 2 tracked-file diff check: PASS;
- frozen Methodology, Product Decisions, schema, Coding Manual, validator and governed tests tracked-file diff check: PASS;
- promotion-status assertion: `NOT PERFORMED`.

## 7. Gate decision

- LCF3 semantic ruling: **A — MEDIUM-NEUTRAL**.
- Batch-3 adjudication: complete for exactly eight approved candidates.
- Reserve activation: none.
- P0 refresh: recommendation artefact complete; canonical edits none.
- Concrete empirical V1 representation failure: Yuba ordinary lender return form, documented and stopped at the affected construct.
- Blocking issue for the other seven records: none.
- Promotion: **NOT PERFORMED**.

**STOP BEFORE PROMOTION.**
