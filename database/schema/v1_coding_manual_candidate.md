# V1 Coding Manual — Candidate

```
STATUS: PILOT CANDIDATE — NON-CANONICAL
```

**Version:** v0.1, produced alongside Pilot v2
**Governs:** nothing yet. These are operational rules discovered by encoding 12 adversarial records.
**Governed by:** Product Brief v1.3 FINAL → Methodological Constitution v1.2 FINAL → `minimum_v1_model_candidate.md` (v2)
**Worked cases:** `database/staging/v1_pilot_reencoded.yaml`
**Produced:** 2026-08-25, branch `data/v1-minimum-model`

## How to read this document

The Coding Manual records **repeatable researcher decisions**. It may make constitutional rules more operational. It may not change them.

Every rule carries a classification, and the classification is the point:

| Tag | Meaning |
|---|---|
| **CI** | Direct constitutional implementation — the Constitution says this; the rule restates it operationally |
| **DMC** | Data Model convention — a choice the Constitution leaves open; changing it is an engineering change |
| **DAR** | Derived analytical rule — a classification produced by applying the model, not stated by a source |
| **UMI** | Unresolved methodological issue — a rule is *proposed* but not adopted; it needs a decision above this document |

**A Data Model convention must never be presented as methodology.** Where a rule below is DMC, a future reader may change it without a constitutional amendment. Where a rule is CI, they may not. Where a rule is UMI, no one should rely on it yet.

Rules are numbered `CM-nn` and referenced from the pilot data.

---

## 1. Vehicle vs Mechanism coding

**CM-01 — Operating companies.** `UMI`
An operating company that carries out Nature activity and receives payment for it is represented as an **Entity**. Whether it is *also* a Vehicle Object under B1 is not settled. B1 defines a Vehicle as "a structure with its own capital through which money passes" and illustrates it with funds, bonds, facilities and project-finance structures — financing structures, not operating businesses. A literal reading would make almost every company a Vehicle.
*Proposed rule, not adopted:* an operating company becomes a Vehicle Object only where evidence establishes a distinct financing structure through which external capital passes for the Nature activity — a fund, an SPV, a dedicated raise, a project-finance structure.
*Worked case:* `F-97` Chestnut Carbon — named 25-year Microsoft offtake, three of four B2 conditions met at high confidence, blocked on B2.1 alone. `object_class: unresolved`.
*Scale of the question:* 23 of 134 legacy records carry `market_role: operator`. **Escalate.**

**CM-02 — A Mechanism is a rule-system, not a transaction.** `CI`
B1 requires a *system of rules* under which money passes between third parties. A single procurement round, auction or offtake package is not a Mechanism merely because money passed between third parties under it. Repeatability, rule-set and governance must be evidenced.
*Worked case:* `F-114` ProFloresta+ — Petrobras offtake plus BNDES concessional debt, three named winners, three clearing prices. Encodes cleanly as four Legs; `object_class: unresolved` because repeatability is not evidenced. **Do not force a candidate to qualify as a Mechanism to make the representation work.**

**CM-03 — A platform writing its own rulebook is not yet a Mechanism.** `CI`
B3 excludes a proposed asset class on its own. Where the rulebook is proprietary, emergent and has produced no evidenced transaction, `object_class: unresolved`.
*Worked case:* `F-122` The Landbanking Group.
*Consequence to watch:* if such an Object later qualifies as a Mechanism, it may *be* the mechanism its own `nature_market_relationships` block names. That entry is then deleted, not retyped.

---

## 2. B2 coding

**CM-04 — Assess four conditions independently, then derive.** `CI`
Never author `qualification`. Derive it: all four `met` → `qualifies`; any `not_met` → `does_not_qualify`; otherwise `unresolved`. Validation R1.

**CM-05 — Absent evidence is `unresolved`, never `not_met`.** `CI`
`not_met` is a finding about the structure and requires positive evidence. `unresolved` is a finding about the research.
*Pilot outcome:* across 12 Objects, `b2_3` returned `unresolved` four times and `not_met` **zero** times. The only `not_met` values in the artefact are on the rejected candidate, where a named source affirmatively establishes non-existence.

**CM-06 — `b2_1` and `object_class` must agree.** `DMC`
met → `vehicle` or `mechanism`; not_met → `neither`; unresolved → `unresolved`. Validation R2.
*Worked case:* this rule forced the `F-128` correction. Pilot v1 carried `object_class: unresolved` with `b2_1: met`, asserting both that the structure had been identified as a Vehicle and that it had not.

**CM-07 — `b2_1` is not existence.** `DMC`
B2.1 asks whether the structure is *identifiable*. Whether it has been constituted is `lifecycle.existence`. Both may be recorded and they may disagree.
*Worked case:* `F-116` — `b2_1: met`, `existence: unresolved`. A named pooled vehicle with a stated size floor and no formation document.

**CM-08 — Record which condition blocks.** `DAR`
Where qualification is `unresolved`, the `basis` on the blocking condition must state what would resolve it and whether that is a source re-read or a methodological decision. "Fails B2.3" and "fails B2.1" are different research situations and must stay distinguishable.

---

## 3. Entity resolution

**CM-09 — Only named entities enter the registry.** `DMC`
An Entity is created only where the evidence names it. Class-level and unknown endpoints are expressed inline on the Leg and receive no registry identity. This prevents a registry of invented counterparties.

**CM-10 — Represent the legal entity separately from the Object.** `CI`
Where a Vehicle corresponds to, contains or is operated by a legal entity, record `vehicle_entity` (the legal counterparty on its Legs) and `operating_entity` (manager/sponsor). Either may be `null`.
*Worked case:* `F-10` — the bond has no separate legal entity, so `vehicle_entity: EN-IBRD` with a note. This is recorded explicitly rather than resolved by using the Object as an endpoint.

**CM-11 — Two Objects may share one Entity.** `DMC`
`F-128#carlshead` and `F-128#TPUT` both transact through `EN-TPUT`. The Object association carries the economic locus; the Entity carries the legal counterparty. The Data Model must permit this.

**CM-12 — Roles are never stored on Entities.** `CI`
D1. The same institution is investor on one Leg, Payer on another. `intermediary` on a Leg is a role on that Leg, and under E2 an intermediary is never the Payer.

---

## 4. Entity class vs named Entity

**CM-13 — Naming an evidenced counterparty is not manufacturing granularity.** `DMC`
D5 forbids manufacturing detail the sources do not support. It does not require discarding names the sources do supply. Where several counterparties are named, create one Leg each with `value: null` amounts, rather than one class Leg that loses the names.
*Worked cases:* `F-04` — four named investors became four Legs with null amounts (v1 had one class Leg). `F-114` — three named winners became three Legs, each carrying its own evidenced clearing price.

**CM-14 — `class_identified` requires the class to be *constituted* by evidence.** `DMC`
A class evidenced by a statutory duty ("developers subject to the BNG duty in England") qualifies. A class asserted by an interested party does not automatically qualify.
*Unresolved edge:* `F-108`'s beneficiary class is named by the sponsor while the record itself calls the contracts thinly evidenced. Coded `class_identified` with `class_confidence: low` and a note. **The boundary needs a rule.** `UMI`

**CM-15 — Do not aggregate a class where per-counterparty evidence exists.** `DMC`
Corollary of CM-13. `F-114`'s BNDES financing goes to a class ("auction winners") precisely because the record does not state that each winner received financing.

---

## 5. Leg creation

**CM-16 — Every Leg is Entity → Entity, associated with an Object.** `CI`
C2/D1. An Object is never an endpoint. Validation R4.

**CM-17 — Create a Leg only for the four representational purposes.** `CI`
Sources of capital; the qualifying Nature economics; economically material revenue/return sources; risk relationships needed to understand the structure. Plus, in v2, capital deployment and qualifying contractual terms. **Not** costs, fees, opex or internal transfers (C5).
*Constitutional consequence to keep visible:* because no complete profit-and-loss is reconstructed, **commercial viability is structurally outside what this model can establish**. That is a model boundary, not a research gap.

**CM-18 — A Leg with no amount is a complete Leg.** `CI`
D5. Absence of an amount is not incompleteness.

**CM-19 — Third-party Legs need no exception.** `DMC`
Where neither endpoint is the Object's own entity, set `third_party_leg: true`. This is the normal shape of a Mechanism's economics and requires no special-casing.

**CM-20 — An allocation is not a Leg.** `CI`
B7. A designated Nature allocation is an attribute of a structure or an amount. `F-121`'s ≥70%-to-project-holders rule is recorded as `allocation_rule` on the deployment Leg, not as a separate flow.

**CM-21 — A market label is never a Leg.** `CI`
D6. A Nature-Market relationship is typed and associated; it never generates a synthetic payment.

**CM-22 — Deployment Legs carry no Payer.** `DMC`
A use of capital is not a Nature payment borne by an upstream actor. `payer_state: not_applicable`, with the basis stated. The Payer question attaches to the revenue side (E1/E2).

---

## 6. Nature Relationship

**CM-23 — The four states, and what decides them.** `CI`
`existence` — the Nature-related asset, activity, outcome or obligation is itself the object of the relationship. `terms` — Nature affects the contractual or financial terms but the payment is not for a Nature object. `none` — part of a qualifying Object's economics, not itself Nature-related. `unclear` — evidence does not support reliable classification.

**CM-24 — Conventional revenue stays `none` inside a qualifying Object.** `CI`
B4/B5. Timber, agricultural, tourism and ordinary commercial revenue do not become Nature revenue by sitting inside a qualifying Vehicle. Validation R6 forbids `existence` on a conventional engine.

**CM-25 — A certification or sustainability attribute creates neither a Leg nor `terms`.** `CI`
B8. Where an attribute affects price, eligibility or market access, record it as a Leg `attribute` with its B8 treatment stated. Create a separate `existence` Leg only where evidence separates an identifiable payment component whose object is the attribute itself.
*Worked case:* `F-97` — FSC Verified Impact for Biodiversity Conservation with an asserted ~30% market premium yields `has_biodiversity_payment: false`, `payment_object: carbon_outcome`, no biodiversity Leg. **A model returning `true` here is wrong**, and the error would propagate straight into a published finding about biodiversity buyers (H3).

**CM-26 — `none` and `unclear` are not the same and must never be merged for display.** `CI`
F7.5.

**CM-27 — Do not decide qualification through the Leg block.** `DMC`
Where B2.3 or B2.2 is unresolved, the corresponding Leg is `unclear`, not `existence`. Coding `existence` would settle qualification through the back door.
*Worked case:* `F-108`.
*Gap:* this is currently discipline, not enforcement. Nothing prevents the qualification block and the Leg block contradicting each other. **Proposed as a validation rule.** `UMI`

---

## 7. Capital Provider vs Payer

**CM-28 — Capital Provider is the `from_entity` of `capital_in` Legs, never an Object field.** `DMC`
An Object may have several providers with different types, expectations and realisation states. The Explorer's "who provides capital" answer is a derived aggregation with its own missingness.

**CM-29 — Capital provision and Payer identity are distinct, and coincide only under E5.** `CI`
C6/E5. Where capital is provided with **no return expectation** and directly funds the qualifying Nature purpose, the provider constitutes the Payer.
*Worked cases:* `F-121` (mécénat contributors), `F-116-L3` (USFS cost-share). Both are `capital_in` Legs with `nature_relationship: existence` and a full payer block.

**CM-30 — Never infer Payer from Capital Provider.** `CI`
E1/C6.

**CM-31 — Capital type is a list; `blended` is derived, never coded.** `DMC`
The dimensions are not mutually exclusive: concessional debt is both; a junior tranche is both equity-like and first-loss. An Object is blended where its `capital_in` Legs carry more than one return expectation.
*Pilot outcome:* blendedness could not be derived for a single Object, because return expectation is `unresolved` on 14 of 17 `capital_in` Legs. Legacy `capital: blended` sits on 54 of 134 corpus records and asserts what the corpus does not carry.

**CM-32 — Return expectation requires evidence, not vehicle type.** `CI`
A classification must rest on documented terms, a documented return target, instrument mechanics that establish the return, or equivalent. Where derived, record the derivation basis. Otherwise `unresolved`.
*Forbidden inferences, all of which Pilot v1 made:* "it is called a fund, therefore market"; "it is a bond, therefore market"; "the sponsor is private equity, therefore market"; "the investor is a DFI, therefore concessional"; "the tranche is junior, therefore concessional".
*Pilot outcome:* `market` appears **zero** times across 17 `capital_in` Legs. The only evidenced `concessional` is `F-114`'s BNDES loan, established from the terms (~1% p.a., 25 years, 5-year grace).

---

## 8. Revenue and economic-engine coding

**CM-33 — The engine is the source of the cash; `instrument_form` is the mechanics.** `DMC`
Where the two differ, record both. A credit fund's engine is its borrowers' conventional operating economics; its `instrument_form` is `interest_and_principal`. Classifying the engine as "interest" would attribute the borrowers' economics to the Object, which D3 forbids.
*Worked case:* `F-134`.

**CM-34 — Choose the engine by the object of the payment.** `DMC`
**Exception:** for non-return funding, the funding itself is the engine.
*Consequences:* a carbon credit bought by a state-owned enterprise is `carbon_payment` with a public payer — **not** `public_funding` (`F-114`). A public cost-share with no return expectation is `public_funding` (`F-116`). An identical credit sold to a corporate and to a government must land in the same engine, or RQ3 becomes untestable.

**CM-35 — Multiple engines are multiple relationships. `mixed` is never authored.** `CI`
`mixed_economics` is derived from more than one engine. Legacy `nature_thesis: mixed` (29 of 134 corpus records) is unfalsifiable and hides how many sources exist.

**CM-36 — No separate habitat/mitigation engine.** `DMC`
A compliance biodiversity payment is `biodiversity_payment` + `payment_driver: obligation` + `mechanism_creates_or_organises_revenue_source`. A separate engine would encode the regulated character three times and make voluntary and compliance biodiversity payments incomparable — the comparison RQ2 and RQ3 require.

**CM-37 — Add an engine value when the evidence exercises it, not before.** `DMC`
`asset_appreciation` and `fee_revenue` are plausible for `F-37` and `F-122` and are not evidenced. They are not in the vocabulary.

---

## 9. Investor-return coding

**CM-38 — `investor_return_form` sits on `capital_return` Legs and describes what the investor receives.** `DMC`
It is not the Object's revenue and not the instrument's mechanics. `F-134`'s LPs receive `fund_distribution` even though the fund receives interest.

**CM-39 — `no_financial_return` is derived from the capital side.** `DAR`
Where every `capital_in` Leg carries `return_expectation: none`, the Object's investor return is `no_financial_return`. Derived, not asserted.
*Worked case:* `F-121`.

**CM-40 — Absence of a capital-side record is `unresolved`, not `no_financial_return`.** `CI`
F7.5. `F-97` and `F-128#TPUT` are `unresolved`.

---

## 10. Return attribution

**CM-41 — Attribution sits per investor-return form, not per Object.** `DMC`
One Object may have two return forms with different attribution states.
*Worked case:* `F-10` — fixed coupon `supported_by_general_vehicle_economics` (issuer credit, outside the Object boundary); variable coupon `unresolved`.

**CM-42 — `attributable_to_multiple_engines_allocation_undisclosed` is a complete answer.** `CI`
It is not a data gap. F7.7 forbids the percentage that would appear to fill it.
*Worked case:* `F-37` — engines timber + carbon; investor return fund distribution; relative contribution undisclosed. That is the answer.

**CM-43 — Never manufacture percentages or causal attribution.** `CI`
F7.7, D5.

**CM-44 — Confidence on an attribution entry describes the state, not the allocation.** `DMC`
`F-37`'s attribution carries `confidence: high` — high confidence that the state is `multiple engines, allocation undisclosed`. It asserts nothing about proportions.

**CM-45 — `return_source_traceable` is internal only.** `DMC`
A data-quality and coverage concept for QA. It does not appear on the Object and must not appear in the Explorer. (Pilot v1 proposed it as a public Product field; Product HQ withdrew that.)

---

## 11. Lifecycle

**CM-46 — Five independent dimensions; no master enum.** `CI`
`existence`, `capital_formation`, `operation`, `closure`, `investor_accessibility`. A Vehicle may be operating, closed to new investors, and still generating realised cashflows.
*Worked case:* `F-108` is raising, deploying and unclosed simultaneously.

**CM-47 — Absence of closure evidence is not `open`.** `CI`
Use `unresolved` unless evidence establishes the state.
*Pilot outcome:* eight v1 `closure: open` values became `unresolved`. One survives: `F-10`, from a documented maturity date in the future — a documented instrument term, not an absence.

**CM-48 — A derived lifecycle value must record its derivation basis.** `DMC`
Two survive in the pilot, both from instrument mechanics rather than silence: `F-37` `closed_to_new_investors` (documented final close of a closed-end fund) and `F-108` `open_to_new_investors` (evidenced fundraising, no close).

**CM-49 — `scope_of_state` where a state applies to something narrower than the Object.** `DMC`
`F-97`'s `existence: established` applies to the operating company, not to a financing structure.

**CM-50 — Product UX labels are derived downstream, never stored.** `CI`
"Live", "Historical", "Closed", "Raising" are Product's. Any Object resolving to no bucket is shown as unresolved, not placed in the most flattering one.

---

## 12. Investor accessibility

**CM-51 — Accessibility belongs to the level at which investors transact.** `DMC`
`F-128#carlshead` is `not_applicable`: investors access the sibling trust, not the habitat bank. Attaching the trust's accessibility to the habitat bank would misdescribe both.

**CM-52 — `not_applicable` and `closed_to_new_investors` are different facts.** `CI`
F7.5. Four pilot Objects are `not_applicable` for four different reasons: no investor side (`F-121`, `F-114`), accessibility belongs to a sibling (`F-128#carlshead`), nothing investable exists (`F-122`). A binary renders all four identically.

---

## 13. Prospective / contracted / realised

**CM-53 — Realisation is a Leg property, never an Object property.** `CI`
E11, G3.

**CM-54 — A dated contract is `contracted`, whatever its term.** `CI`
`F-97`'s 25-year Microsoft offtake signed in 2025 is `contracted` with a 25-year term. It is **not** `operating` and **not** `continuing`. Presenting it as durable would be a methodological consequence presented as an empirical finding (F7.19).

**CM-55 — `continuing` requires realised payments across at least two periods.** `CI`
E11/G3. Not used once in the pilot.

**CM-56 — `not_realised` requires positive evidence under F12.** `CI`
Not used once in the pilot; the equivalent finding lives on the rejected candidate as a negative finding with a verification protocol.

---

## 14. Ecosystem-service payments

**CM-57 — A payment for an ecological function can satisfy B2.3.** `CI`
Settled. The Constitution includes ecological functions within Nature (A2) and recognises ecosystem services as Payment Objects (E7). **This is not an open Product question and must not be escalated as one.**

**CM-58 — The coding question is evidentiary, and it has a form.** `DMC`
Ask: *does the source establish that the counterparty is paying for an ecosystem-mediated Nature service or outcome, or merely for a generic financial or service outcome?* Record the answer in the `b2_3` basis.
*Worked cases:* `F-116` — beneficiaries pay for forest and watershed restoration and the resulting reduction in wildfire and water-supply risk; ecosystem-mediated; `met`. `F-108` — the described object is water and resilience outcomes from catchment restoration; ecosystem-mediated; `met`. The block on `F-108` is **B2.2** (is any contract evidenced at all), not B2.3. Pilot v1 conflated the two and reported a methodological question where there was a research gap.

**CM-59 — `ecosystem_service_payment` and `biodiversity_payment` are separated by the object of the payment.** `DMC`
A service flow to an identifiable beneficiary → `ecosystem_service_payment`. A biodiversity state, unit or credit → `biodiversity_payment`.
*Edge:* `F-121` names biodiversity and carbon as the ecosystem services delivered while the payment object is conservation of high-biodiversity forest. Coded `biodiversity_payment` on the engine and `biodiversity_outcome` on the payment object, with a note. **The separator survives the pilot but is not stress-tested.** `UMI`

---

## 15. Amount vs Quantity

**CM-60 — A monetary Amount always carries value, currency, economic_type, basis and period.** `CI`
F8, F10.

**CM-61 — A non-monetary Quantity is never an Amount and never carries a currency.** `DMC`
Credits, tonnes, hectares, acres, biodiversity units, trees. Validation S4.
*Pilot outcome:* 12 quantities. Pilot v1 pushed several into `contracted_future_payment` — a monetary type carrying a unit count and no price.

**CM-62 — Projections and expectations get their own types and are never aggregated with realised or committed amounts.** `DMC`
`projected_revenue`, `expected_financing`, `expected_deployment`. Never summed with `capital_target`, `capital_committed`, `capital_raised`, `capital_deployed`, `realised_revenue`, outstanding principal or `guarantee_or_risk_exposure`.
*Worked cases:* `F-128#carlshead` ~£17m over 10 years = `projected_revenue`; `F-116` ≥$50m = `expected_deployment`.
*Note:* **no Constitution change is proposed.** F8's semantic principle — economically different amounts stay distinct — is preserved; these are Data Model types under it.

**CM-63 — `mobilised_capital` stays distinct.** `CI`
F8. It is not Object capital, deployed capital, allocation or payment. `F-10`'s ~$36m.

**CM-64 — `value: null` is valid and means the relationship is evidenced and the amount is not.** `DMC`

**CM-65 — An observed transaction price sits on the Leg that produced it.** `DMC`
Not as free-floating market data. D6 keeps mechanism-wide observations separate from bottom-up Legs; an observed price is neither, and attaching it to its Leg is the conservative placement.
*Worked case:* `F-114`'s three auction clearing prices.

---

## 16. Negative findings

**CM-66 — Source silence is never a negative finding.** `CI`
F12, G4. Converting silence into "no Nature payment found" would manufacture the Payment Gap the research exists to measure.
*Worked case:* `F-122` has no evidenced transaction and records **no** negative finding.

**CM-67 — A negative finding requires a protocol.** `CI`
Record `what_was_checked`, `result`, `verification` (protocol, sources, as_of) and `uncertainty`.
*Worked case:* `F-118` — a named trade source affirmatively confirms non-issuance, corroborated by the programme's own reports containing only illustrative examples, dated 2026-07-12.

**CM-68 — Never create synthetic Legs representing an absence.** `CI`
A structure that was never established has **zero Legs**. Creating prospective Legs would put a non-existent payment into any aggregate over prospective Legs.

**CM-69 — Rejected candidates leave the Object space but stay traceable.** `CI`
B10. They carry the rejection rule, basis, date, B2 assessment at rejection and any negative findings, and are excluded from every Object count and every Explorer view. Rejection is not a negative judgement about environmental quality or financial relevance.

---

## 17. Evidence granularity

**CM-70 — Record linkage honestly.** `CI`
`explicit` where the record identifies which source supports the observation; `record_level_only` where it does not; `derived` for classifications produced by applying the model; `absent` where the record asserts something with no identifiable source support.
*Pilot outcome:* 130 of 159 pointers are `record_level_only`. The legacy corpus has record-level sources only, and observation-level provenance cannot be reconstructed from it.

**CM-71 — `record_level_only` caps confidence at `medium`.** `DMC`

**CM-72 — Confidence is never raised because a classification seems obvious.** `CI`
A `derived_classification` inherits at most the confidence of the evidence it derives from.

**CM-73 — Keep observation and interpretation apart.** `CI`
`explicit_fact`, `analyst_interpretation`, `derived_classification`. Legacy `mismatch` and `note` content is almost entirely `analyst_interpretation`; re-encoding it as fact would launder legacy judgement into evidence.

**CM-74 — A market-level claim attached to a record is evidence about the market.** `DMC`
`F-97`'s ~30% CCB premium is recorded with the record's own caveat that it is not Chestnut-specific, and has `effect_on_leg: none`.

**CM-75 — Legacy `confidence` is not carried to observations.** `DMC`
It is a record-level scalar. 10 corpus records are simultaneously `confidence: low` and `status: verified`; `F-114` is `high` on a single aggregator link while `F-134` is `high` on five independent sources including an EIF release.

---

## 18. Uncertainty and null semantics

**CM-76 — The four states are distinct and are never collapsed.** `CI`
F7.5. `none` = evidence of absence. `unknown` = a fact may exist and evidence does not establish it. `not_applicable` = the question does not apply here. `unresolved` = not established by this pilot, and named in the Object's `unresolved` list.

**CM-77 — Fields are not filled for completeness.** `CI`
The legacy register's 100% formal completeness on 20 fields is the failure mode this replaces. Every Object carries a named `unresolved` list; empty fields are ambiguous, a named unresolved item is not.

**CM-78 — Preserve legacy uncertainty qualifiers verbatim.** `CI`
German and English qualifiers are not normalised into the confidence scale. `n/a` demonstrably carries at least three meanings in the corpus; `nicht belegt`, `nicht offengelegt`, `noch nicht`, `Firmenangabe`, `vermutlich` and `unklar` are not synonyms.

**CM-79 — Record model pressure rather than resolving it silently.** `DMC`
Where the model forces a choice the evidence does not support, or has no slot for evidenced content, record a `model_pressure` entry naming the pressure and the resolution taken. 14 in Pilot v2, down from 33 in v1.

---

## Index of unresolved methodological issues

| Rule | Issue | Who decides |
|---|---|---|
| CM-01 | Are `market_role: operator` records Objects? 23 of 134 corpus records. | Methodology / Product |
| CM-14 | Where does `class_identified` end and "asserted by an interested party" begin? | Database & Schema |
| CM-27 | Qualification block and Leg block can contradict each other; should be a validation rule. | Database & Schema |
| CM-59 | Is `ecosystem_service_payment` genuinely distinct from `biodiversity_payment` under stress? | Database & Schema |

Everything else in this manual is either a direct constitutional implementation, a Data Model convention that may be changed by engineering decision, or a derived analytical rule whose derivation is recorded on the data.
