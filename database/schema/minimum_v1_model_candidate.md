# Minimum V1 Model — Candidate Representation

```
STATUS: PILOT CANDIDATE — NON-CANONICAL
```

**Artefact type:** candidate minimum representation contract, proposed in order to be tested
**Purpose:** determine the minimum canonical structure capable of preserving the constitutional distinctions a Vehicles-first V1 Explorer needs
**Not:** a Data Model, a schema, a validation contract, or an approved vocabulary
**Deliberately excluded at this stage:** JSON Schema, Pydantic, field types, cardinality, null semantics, validation rules
**Produced:** 2026-08-25, branch `data/v1-minimum-model`

## How to read this document

Everything below is a **proposal under test**. The pilot (`database/staging/v1_pilot_reencoded.yaml`) attempts to encode twelve deliberately hostile legacy records against it. Where the attempt fails, the failure is reported in `database/audits/v1_pilot_findings.md` rather than resolved by widening a definition.

Two rules govern the design:

1. **The Constitution defines semantic distinctions; this document proposes vocabularies.** Where a vocabulary here would weaken a constitutional distinction, the vocabulary is wrong.
2. **Product requirements P-01…P-04 are requirements on the Explorer, not on the representation.** Nothing in P-02's UX labels appears here as a canonical state. Where Product needs a label, this document shows how it could be *derived*; the derivation is Product's, and it is reversible.

Field names below are indicative. Renaming them is an engineering change (Constitution, Change Control); collapsing two of them is a methodological change.

---

# Part 1 — Object level

## 1.1 Identity

The minimum identity block:

| Element | Purpose | Notes |
|---|---|---|
| `legacy_id` | stable legacy F-ID | never reassigned, never reused; `F-19` and `F-64` stay retired |
| `object_uid` | canonical identifier | needed because one legacy record may resolve to more than one Object (D2) or to none |
| `name` | name as evidenced | |
| `object_class` | `vehicle` / `mechanism` / `neither` / `unresolved` | this is B2 condition 1, surfaced as identity because everything downstream depends on it |
| `geography` | evidenced jurisdiction(s) / region(s) | list, not string; legacy `geo` is 114 free-text values for 134 records |
| `legacy_record_pointer` | which legacy record(s) this Object derives from | many-to-many in both directions |

**Why `object_uid` is not `legacy_id`.** `F-04` covers two fund generations; `F-128` covers a habitat bank inside a property unit trust; `F-116` is one level of a three-level structure. If the canonical identifier is the legacy identifier, D2 cannot be applied without silently editing the legacy corpus. Keeping both preserves the migration audit trail in the direction that matters: *from any canonical Object, which legacy record did it come from, and what else came from that record*.

**Open question for Database & Schema.** Whether `object_class: neither` should exist, or whether non-qualifying candidates should leave the Object space entirely and live in a rejected-candidate register (B10). The pilot encodes `neither` in place so that the disposition question is visible rather than pre-decided.

## 1.2 Qualification — B2 as four independently assessable conditions

A single boolean destroys the information the Product most needs. B2 is therefore represented as four conditions, each independently assessed, each independently evidenced:

| Condition | Constitutional source | Question |
|---|---|---|
| `b2_1_identifiable_object` | B1, B2.1 | Is this an identifiable Vehicle or Mechanism, rather than a strategy, ambition, pipeline or product label? |
| `b2_2_relationship_evidenced` | B2.2 | Does available evidence establish a payment, allocation or contractual term? |
| `b2_3_nature_object_as_such` | A3, B2.3, B4, B8, B9 | Is a Nature-related asset, activity, outcome or obligation the object of that relationship **as such**? |
| `b2_4_receiving_side` | A4, B2.4 | Does the Object sit on the receiving, organising or intermediation side of that relationship? |

Each condition carries:

```
state:      met | not_met | unresolved
basis:      short statement of what in the evidence decides it
evidence:   evidence pointers (Part 6)
```

`unresolved` is a first-class state. **Absent evidence must not be recorded as `not_met`.** The distinction matters directly: `not_met` is a finding about the structure, `unresolved` is a finding about the research.

Derived, never authored:

```
qualification =
  qualifies         if all four conditions are met
  does_not_qualify  if any condition is not_met
  unresolved        otherwise
```

This derivation is deterministic and reversible, which is the point: an Explorer filter and a methodological decision stay separable.

**What this buys.** It makes the failure mode legible. "Fails B2.3" (the Nature relationship is not the object of payment — `F-134`, `F-04`) is a completely different research and product situation from "fails B2.1" (there is no identifiable Vehicle or Mechanism — `F-122`, possibly `F-114`), and both are different from "B2.2 unresolved pending a source re-read" (`F-108`). One boolean would render all three as `false`.

**Open question.** B2.3 does most of the work and is where B4, B8 and B9 bite. The pilot suggests it may need a sub-structure recording *which* exclusion rule was applied when it evaluates to `not_met`. Deferred: sub-structuring it now would freeze an exclusion taxonomy before the corpus has been read.

## 1.3 Lifecycle — five independent dimensions, no master enum

P-02 requires the Explorer to distinguish currently accessible/investable structures from other active, closed/completed and failed/terminated structures. **Those are four UX buckets over at least five independent underlying facts**, and encoding them as canonical states would lose information the corpus already contains.

`F-108` is the demonstration: a £150M target, seed capital, a first investment made in March 2026, and no evidenced first close. It is simultaneously raising, deploying, and not closed. `F-118` is the mirror: a fully specified structure that never existed. `F-119` (outside the pilot) is a matured instrument with realised outcome payments. No single enum holds these.

Proposed minimum dimensions, each independently evidenced, each with an explicit `unresolved`:

### `existence`
Does the structure exist as a legal, contractual or institutional fact?

`established` · `announced_not_established` · `never_established` · `terminated` · `unresolved`

`never_established` requires positive evidence under F12 and carries a verification basis and date. `F-118` is the pilot's only defensible `never_established`.

### `capital_formation`
Fundraising / capital state, where evidenced.

`no_capital_evidenced` · `target_only` · `commitments_evidenced` · `first_close` · `final_close` · `not_applicable` · `unresolved`

`not_applicable` is for Objects that do not raise (a Mechanism; an issuance that is fully placed at inception). `target_only` must never be presented as capital. Amount typing (F8) sits on amounts, not here.

### `operation`
Deployment / operating state, where evidenced.

`no_deployment_evidenced` · `deploying` · `fully_deployed` · `not_applicable` · `unresolved`

Deliberately coarse. Anything finer (portfolio company counts, drawdown percentages) is not evidenced for most of this corpus and would violate D5.

### `closure`
Closure / completion / termination, where evidenced.

`open` · `completed` · `matured` · `terminated_early` · `unresolved`

Separate from `existence` because a structure can be terminated without ever having existed as a funded vehicle, and can mature while its payment obligations continue.

### `investor_accessibility`
Current accessibility to new investors, where evidenced.

`open_to_new_investors` · `closed_to_new_investors` · `never_open` · `not_applicable` · `unresolved`

`not_applicable` covers Objects with no investor side at all (`F-121` mécénat fund, `F-114`). `never_open` covers structures that closed at inception or were never offered.

### The three separations that must hold

1. **Vehicle lifecycle ≠ economic Leg realisation.** Leg realisation (`prospective` / `contracted` / `realised` / `continuing`) lives on Legs, per E11 and G3. A raising Vehicle can contain only prospective economics; a historical Vehicle can have realised payments. Neither statement is expressible if realisation is an Object attribute.
2. **Vehicle lifecycle ≠ investor accessibility.** A Vehicle can be operating and closed to new investors. A Vehicle can be open to new investors and have deployed nothing.
3. **Announcement ≠ existence.** `existence: announced_not_established` and `capital_formation: target_only` are the two states an announcement-driven corpus most needs (F4 names announcement-driven overrepresentation as a known directional bias).

### Product UX derivation (illustrative, Product-owned, non-canonical)

```
"currently accessible / investable"  ← investor_accessibility = open_to_new_investors
"active (not accessible)"            ← existence = established
                                       AND operation ∈ {deploying, fully_deployed}
                                       AND closure = open
                                       AND investor_accessibility ≠ open_to_new_investors
"closed / completed"                 ← closure ∈ {completed, matured}
"failed / terminated / never realised" ← existence ∈ {never_established, terminated}
                                       OR closure = terminated_early
```

Records resolving to none of these buckets are `unresolved` and must be shown as such, not silently placed in the most flattering bucket.

## 1.4 Nature activity / focus

Legacy `nature_thesis` (5 values, 134 records) is a Product-era analytical grouping, not an evidence-level description, and is not reused as canonical vocabulary. It is retained downstream as a legacy-derived view only (PB-10.c).

Proposed minimum: a **list** of evidence-supported focus entries, each recorded only at the granularity the source supports (D5):

```
nature_focus:
  - realm:     terrestrial | freshwater | marine | coastal | unresolved
    activity:  restoration | afforestation_reforestation | avoided_conversion |
               protection_management | habitat_creation | sustainable_production |
               species_specific | unresolved
    subject:   free text as evidenced (e.g. "native hardwood, Mississippi Alluvial Valley")
    evidence:  pointers
```

Design constraints:

- Nature focus describes **what the Object finances or supports**, not what it is paid for. Those are different questions and `F-97` separates them: the focus is native afforestation; the payment object is a carbon outcome; biodiversity is verified but not paid for.
- `subject` stays free text at pilot stage on purpose. A controlled ecosystem/species vocabulary cannot be designed from twelve records without inventing categories the corpus will not support.
- A2 restricts Nature to biotic systems and their ecological functions, with abiotic phenomena qualifying only where mediated through an ecosystem. Biomass carbon is mediated and in scope; a water-quantity outcome is in scope where it is mediated through catchment ecology (`F-108`, `F-116`), and this is exactly where the pilot expects pressure.

---

# Part 2 — Economic relationships (Object → Leg → Entity)

## 2.1 Scope of representation

Per C5 and the pilot brief, Legs are created only for:

- sources of capital into the Object;
- the qualifying Nature economics;
- economically material revenue / return sources;
- risk relationships needed to understand the structure.

**Not** represented: costs, fees, operating expenses, internal transfers, and any accounting completeness. C5 states the consequence explicitly — commercial viability is structurally outside what this model can establish. That is a model boundary, not a research gap.

**Not** a Leg, per B7: a designated Nature allocation. It is an attribute of a financing structure or of an amount. A €500M bond with €100M designated is €500M of financing with a €100M allocation, not €600M of flow.

**Not** a Leg, per D6 and Part 5 below: a Nature-Market label. A market relationship never generates a synthetic payment Leg.

## 2.2 Economic function — the minimum vocabulary

Four functions carry the pilot:

| Function | Direction | What it is |
|---|---|---|
| `capital_in` | Entity → Object | capital provided to the Object, on any terms including none |
| `capital_return` | Object → Entity | return of or on capital: interest, coupon, principal, distribution, exit proceeds, outcome payment to investors |
| `revenue_in` | Entity → Object | revenue or payment accruing to the Object or to the operating asset inside its boundary |
| `risk_cover` | Entity → Object | economic risk borne without providing capital and without making a payment: guarantee, first-loss, insurance |

Consequences of this choice, stated so they can be challenged:

- **A qualifying Nature payment is a `revenue_in` Leg with `nature_relationship: existence`.** It is not a separate function. This follows from A4: the database sits on the receiving side, so a Nature payment arrives.
- **Non-return capital that directly funds the qualifying Nature purpose (E5) is a `capital_in` Leg with `return_expectation: none` and `nature_relationship: existence`.** The provider is then simultaneously capital provider and Payer, which E5 explicitly permits. `F-121` is the test.
- **`risk_cover` is separate from both capital and payment (C6).** A guarantor bears economic risk without making a Nature payment. `F-134`'s €60M EIF guarantee is the test.
- **A payment *out* of the Object to project holders is not in the vocabulary.** Deployment is not listed in the pilot's representation scope. Open question: `F-121` and `F-116` both push on this, because the qualifying economics arguably continue past the Object's boundary. Recorded as an open question rather than resolved by adding a function.

## 2.3 Leg block

```
leg_id
function:              capital_in | capital_return | revenue_in | risk_cover
from:                  entity reference (Part 3)
to:                    entity reference (Part 3)
nature_relationship:   existence | terms | none | unclear        [C3]
realisation:           prospective | contracted | realised | continuing | not_realised | unresolved   [E11, G3]
conditionality:        none | performance | risk_event | unresolved   [C7]
amount:                optional; see 2.5
revenue_source_class:  on revenue_in only; see Part 4
return_source_class:   on capital_return only; see Part 4
return_expectation:    on capital_in only; see Part 3
capital_type:          on capital_in only; list; see Part 3
payer:                 on nature_relationship = existence only; see Part 5
evidence:              pointers (Part 6)
uncertainty:           free text, legacy qualifiers preserved verbatim
```

### `nature_relationship` — the load-bearing field

- `existence` — the Nature-related asset, activity, outcome or obligation is itself the object of the relationship.
- `terms` — Nature affects the contractual or financial terms, but the payment is not made for a Nature-related object. **C4: a `terms` relationship has no Nature Payer by construction.** The payer block on such a Leg is `not_applicable`, not `unknown`.
- `none` — part of the economic model of a qualifying Object, not itself Nature-related. B4 and B5 make this the correct value for timber, agricultural, tourism and ordinary commercial revenue inside a qualifying Object. B8 makes it the correct value for a commodity Leg carrying a certification or sustainability attribute, even where that attribute affects price.
- `unclear` — evidence does not support reliable classification.

`none` and `unclear` are not the same and must never be merged for display.

### `realisation`

`prospective` · `contracted` · `realised` · `continuing` · `not_realised` · `unresolved`

`continuing` requires realised payments evidenced across at least two periods (E11, G3). `not_realised` requires positive evidence under F12. A contract signed yesterday is `contracted`, whatever its stated term; contracted duration is an amount/term attribute, not a realisation state.

### `conditionality` (C7)

`none` · `performance` · `risk_event` · `unresolved`

This is what prevents a fixed contracted Nature payment, an outcome-contingent payment and a guarantee from looking economically identical. The pilot's `F-10` (CRU-linked variable coupon), `F-134` (interest step + EIF guarantee) and `F-121` (fixed mécénat contribution) are the three-way test.

## 2.4 D5 — granularity follows evidence

Three rules the pilot enforces on itself:

1. **Do not manufacture counterparties.** Where a source establishes "beneficiaries via agreements, portfolio-wide" (`F-116`), the Leg records an evidenced Entity *class*, not one Leg per utility.
2. **Do not manufacture sub-legs.** Where a source establishes "blended finance tranches" without sizing them, one `capital_in` Leg per *evidenced* tranche, not one per plausible tranche.
3. **Do not manufacture precision.** A Leg with no amount is a normal, complete Leg. Absence of an amount is not incompleteness.

D5 also has an analytical consequence carried forward: **Leg counts are not a valid denominator** (F7.4). Leg count reflects disclosure and research granularity, not economic importance.

## 2.5 Amounts

Where an amount is attached to a Leg or an Object it requires (F8, F10):

```
value, currency
economic_type:  vehicle_size | capital_target | capital_committed | capital_raised |
                capital_deployed | realised_payment | realised_revenue |
                contracted_future_payment | designated_allocation |
                guarantee_or_risk_exposure | asset_value | mechanism_market_volume |
                mobilised_capital
basis:          annual | cumulative_to_date | contract_total | one_off
period:         date or period
evidence:       pointers
```

`mobilised_capital` is kept as a distinct type and must not be silently converted into Object capital, deployed capital, allocation or payment (F8). `F-10`'s `~$36M mobilised via HSBC` is the pilot's case.

77 of 134 legacy `size` strings contain two or more amounts. Typed amounts are therefore not an optional refinement; they are the only way the legacy content survives migration.

---

# Part 3 — Capital Provider, capital type, return expectation

## 3.1 Entity reference

Roles belong to relationships, not to Entities (D1). An Entity reference on a Leg is therefore:

```
identity:      identified | class_identified | unknown
entity_ref:    canonical entity id, where identified
entity_class:  evidenced class, where the specific counterparty is not publicly identifiable
```

`identified` requires a named counterparty in evidence. `class_identified` requires the *class* to be evidenced, not merely plausible ("BNG-obligated developers in England" is evidenced by the statutory duty; "institutional investors" usually is not). `unknown` is the default and is not a defect.

## 3.2 Capital Provider

Capital Provider is not an Object attribute. It is the `from` side of `capital_in` Legs. Consequences:

- An Object can have several Capital Providers with different types, different return expectations and different realisation states. `F-04` has at least five named investor entities across at least two tranches plus a GCF project reference.
- The Explorer's "who provides the capital" answer is a **derived aggregation over `capital_in` Legs**, with its own missingness. It is not a field.

## 3.3 Capital type — a list, not an enum

Legacy `capital` is one value from `{institutional, blended, philanthropic, corporate, public, retail}`, and 54 of 134 records use `blended` — a container standing in for a combination whose components are recorded nowhere.

Proposed instead, **per `capital_in` Leg**:

```
capital_type: [ equity | debt | mezzanine | grant | guarantee_backed |
                concessional | first_loss | other_evidenced ]
```

as a list, because the pilot shows these dimensions are **not mutually exclusive**: concessional debt is both `debt` and `concessional`; a junior tranche is both `equity` and `first_loss`. Forcing one enum destroys exactly the distinction E6 requires (concessional capital must remain analytically separable).

**`blended` is not a capital type.** It is a derived Object-level observation: an Object is blended where its `capital_in` Legs carry more than one return expectation. Deriving it makes it auditable; asserting it makes it opaque.

Provider *class* (institutional / corporate / public / philanthropic / retail / DFI) belongs to the Entity, not to the capital. Legacy `capital` conflates provider class with instrument form, which is why `blended` had to exist.

## 3.4 Return expectation

Per `capital_in` Leg:

```
return_expectation: market | concessional | none | unclear
```

- `market` — market/commercial financial return expected.
- `concessional` — below-market return evidenced (E6). Requires evidence of concessionality, not merely a public provider.
- `none` — no financial return expected. Together with a direct link to the qualifying Nature purpose this makes the provider a Payer under E5.
- `unclear` — not established.

**Return expectation must not be inferred from organisation type.** A DFI can invest at market terms; a foundation can hold return-seeking positions; a state bank lending at ~1 % p.a. for 25 years with a 5-year grace period (`F-114`) is evidenced concessional, and it is the loan terms that evidence it, not the lender's identity.

---

# Part 4 — Return / Revenue Source

This is the highest-priority Product dimension and the part of the candidate model most likely to be wrong. The design rule is: **preserve the economic relationship first, classify second, and never author an Object-level answer.**

## 4.1 Two questions, not one

The Product question "Where does the financial return actually come from?" decomposes into two questions that the pilot shows have different answers and different evidence availability:

| Question | Where it lives | Field |
|---|---|---|
| What does the **Object / project** earn? | `revenue_in` Legs | `revenue_source_class` |
| What does the **investor** receive, and out of what? | `capital_return` Legs | `return_source_class` + `derives_from` |

`F-37` is the demonstration. Vehicle revenue: timber sales plus carbon removal credit sales. Investor return: fund distributions. The link between them — what proportion of investor return comes from which revenue stream — is **not evidenced**, and a model that produces a single record-level "return source: mixed" pretends it is.

The bridge field:

```
derives_from: [ leg_id, ... ] | unresolved
```

on `capital_return` Legs. `unresolved` is expected to be the common case. Its frequency is itself a Part L finding: it measures how far the corpus is from actually answering the Product's headline question.

## 4.2 Candidate vocabulary under test

Starting from the evidence, **not** from the legacy Anchor Matrix (PB-10.c: legacy `anchor`/`quadrant` may survive as derived views, they may not classify).

Candidate values for `revenue_source_class` (Object/project revenue):

| Candidate | Test question the pilot puts to it |
|---|---|
| `commercial_operating_revenue` | conventional sales/services of an operating business inside the Object |
| `land_resource_production_revenue` | timber, agricultural, fisheries output — kept separate from the above so that B4 is auditable rather than assumed |
| `carbon_payment` | payment/revenue whose object is a carbon outcome or credit |
| `biodiversity_payment` | payment/revenue whose object is a biodiversity outcome, unit or credit |
| `ecosystem_service_payment` | payment for a regulating service flow (water regulation, flood or fire risk reduction) to a beneficiary |
| `asset_appreciation` | value of land or biological assets, realised on exit |
| `fee_revenue` | fee income where fees are the Object's own economics |
| `other_evidenced` | |
| `unclear` | |

Candidate values for `return_source_class` (investor return):

| Candidate | Notes |
|---|---|
| `interest_or_coupon` | from issuer/borrower economics — an investor-return source that is never a project-revenue source |
| `distribution_from_operations` | |
| `exit_proceeds` | |
| `outcome_payment` | contingent payment to investors on a verified outcome |
| `principal_only` | |
| `no_financial_return` | |
| `unclear` | |

## 4.3 Categories this document proposes to reject, with reasons

These are the substantive findings the pilot is designed to produce. They are stated here as proposals so that the pilot can contradict them.

**Reject `habitat_mitigation_payment` as a revenue-source category.** Under the candidate model, `F-128`'s BNG unit sale is `biodiversity_payment` whose **Payment Driver is `obligation`** and whose **Mechanism relationship is `revenue_source_depends_on_mechanism`**. The regulated character is fully carried by Driver and by the Nature-Market relationship. Keeping a separate revenue category would encode the same fact in three places and would make "voluntary biodiversity" and "compliance biodiversity" incomparable — which is precisely the comparison RQ2 and RQ3 require.

**Reject `public_payment` as a revenue-source category.** Public payment is a **Payer class**, not a source of economics. `F-114`'s Petrobras offtake is a `carbon_payment` bought by a state-owned enterprise; `F-116`'s USFS cost-share is a public contribution to project cost. Making "public" a revenue class would mean a carbon credit sold to a government and the identical credit sold to a corporate fall into different revenue categories — a taxonomy that answers "who pays" in the wrong field and makes RQ3 untestable.

**Reject `philanthropic_funding` as a revenue-source category.** Philanthropy is a capital-side fact: a `capital_in` Leg with `return_expectation: none`. Where it also funds the qualifying purpose it makes the donor the Payer (E5). Placing it in the revenue vocabulary would let a grant-funded structure appear to have a revenue source, which is exactly the Payment Gap the product exists to measure.

**Reject `mixed` entirely.** `mixed` is derivable — an Object has more than one `revenue_source_class` across its `revenue_in` Legs — and as an authored value it is destructive: it is unfalsifiable, it hides how many sources there are, and it prevents any question of the form "which structures rely on carbon revenue" from being answered. Legacy `nature_thesis: mixed` (29/134) is the warning.

**Keep, with a flag: `ecosystem_service_payment` vs `biodiversity_payment`.** These overlap. `F-116` and `F-108` are paid for water and resilience outcomes with biodiversity as co-benefit; `F-121` is paid for ecosystem services described as biodiversity plus carbon. The proposed separator is the **object of the payment as evidenced**: a service flow to an identifiable beneficiary (`ecosystem_service_payment`) versus a biodiversity state, unit or credit (`biodiversity_payment`). The pilot tests whether that separator survives contact with the evidence.

**Keep, with a flag: `land_resource_production_revenue` vs `commercial_operating_revenue`.** Formally these are one category — both are conventional revenue with `nature_relationship: none`. They are kept apart because B4 is the single most consequential exclusion rule in the Constitution, and collapsing timber and agricultural revenue into generic commercial revenue would make it impossible to audit whether B4 was applied.

## 4.4 The rule that must not be broken

> Conventional revenue inside a qualifying Vehicle does not become Nature revenue.

Operationally: `revenue_source_class ∈ {land_resource_production_revenue, commercial_operating_revenue}` **requires** `nature_relationship: none` on the same Leg, and B8 forbids a certification, ecolabel or sustainability attribute from changing that on its own. `F-97` is the direct test: FSC Verified Impact for Biodiversity Conservation raises the price of the carbon tonne; the biodiversity attribute does not create a biodiversity payment Leg and does not create a `terms` relationship on the carbon Leg. A model that reports "biodiversity revenue: yes" for `F-97` is wrong, and the wrongness is the kind that would propagate straight into a published finding about biodiversity buyers.

## 4.5 Object-level derivation for the Explorer

```
object.revenue_sources        = distinct revenue_source_class over revenue_in Legs
object.investor_return_sources = distinct return_source_class over capital_return Legs
object.has_nature_revenue     = any revenue_in Leg with nature_relationship = existence
object.has_conventional_revenue = any revenue_in Leg with nature_relationship = none
object.return_source_traceable = every capital_return Leg has derives_from ≠ unresolved
```

All five are derived, all five are reversible, and `return_source_traceable` is the honest answer to how confidently the Explorer can answer the Product's headline question for any given Object.

---

# Part 5 — Payer, Payment Object, Payment Driver, Binding Instrument

## 5.1 Where the payer block lives

**On `existence` Legs only.** This is not a convenience: C4 makes it a definitional consequence. A `terms` Leg has no Nature Payer by construction; a `none` Leg has no Nature Payer because it has no Nature payment.

| Leg's `nature_relationship` | Payer block |
|---|---|
| `existence` | present, fully coded |
| `terms` | present, `payer_state: not_applicable`, nothing else |
| `none` | absent |
| `unclear` | absent; the qualification question is open, not the payer question |

## 5.2 Payer state (E3, E4)

```
payer_state: identified | class_identified | unknown | none | not_applicable | self
```

- `identified` — a specific Payer is evidenced (`F-97`: Microsoft).
- `class_identified` — the class is evidenced but the counterparty is not publicly identifiable (`F-128`: BNG-obligated developers in England; `F-116`: water and power utilities and growers under beneficiary agreements).
- `unknown` — a Payer may exist; evidence does not establish who bears the payment.
- `none` — evidence supports that **no** Nature Payer currently exists (`F-118`: no payer was found and the programme was never issued).
- `not_applicable` — payer logic does not apply, including every `terms` relationship.
- `self` — the qualifying economic cost is borne internally by the Object or its sponsor rather than by an external buyer (E4). `F-10` is the candidate: the record states the outcome payer is structurally the issuer.

**The stopping rule (E2) is part of the coding, not an afterthought.** The Payer is the first upstream actor whose own resources are diminished and who is not acting merely as agent, trustee, broker, collection agent or fiscal conduit. The analysis stops there. It does not continue to consumers, ratepayers or taxpayers. `F-128` stops at the obligated developer, not at the homebuyer; `F-114` stops at Petrobras, not at the Brazilian state or the fuel consumer.

**Silence is `unknown`.** A source that does not name a buyer has not established that no buyer exists. Converting silence into `none` would manufacture the Payment Gap the research is meant to measure (G4 explicitly warns against redefining "payment" to protect H1).

**Payer is not derived from Capital Provider.** They are conceptually distinct (C6) and coincide only under E5, and then only where evidence supports both the absence of return expectation and the direct funding of the qualifying purpose.

## 5.3 Payment Object (E7)

> What exactly is being paid for?

```
payment_object: biodiversity_outcome | carbon_outcome | ecosystem_service |
                land_use_restriction | commodity_attribute | other_evidenced | unknown
```

`commodity_attribute` exists so that B8 cases can be recorded without inventing a payment: where a certification attribute is priced but no separable payment component is evidenced, the correct record is `nature_relationship: none` on the commodity Leg and **no payer block at all** — `commodity_attribute` is available only where evidence separates an identifiable payment component whose object is the attribute itself.

## 5.4 Payment Driver (E8)

> What occasions the payment?

```
payment_driver: obligation | commitment | operational_need | mandate_to_spend |
                discretionary | unknown
```

Observable economic/institutional logic only; never inferred motivation. `F-128` is `obligation` (statutory duty). `F-97` is `commitment` (a dated multi-year offtake under a voluntary net-zero self-commitment) — **not** `discretionary`, because a signed forward contract is a commitment whatever its origin. `F-116` is `operational_need`. `F-121` is `discretionary` unless mécénat is evidenced as a mandated spend.

## 5.5 Payer Benefit (E9)

```
payer_benefit: permission | input_or_service | risk_reduction | claim |
               none_identified | unknown
```

Kept separate from Driver, per E9's own example: a developer under the BNG duty is driven by `obligation` and benefits by `permission` — two facts, two fields.

## 5.6 Binding Instrument (E10)

> What currently makes the payment relationship enforceable or institutionally binding?

```
binding_instrument: contract | statutory_or_regulatory_rule | budget_appropriation |
                    standard_or_scheme_rule | internal_policy | none | unknown
```

E10's separation is essential and the pilot stresses it twice:

- `F-128` — the **statutory duty** creates the demand; the **Conservation Covenant** binds this land for 30 years; a **contract** binds a specific unit sale. Three instruments, three levels. The candidate model records the instrument binding **the specific payment**, and records the demand-creating regime as a Nature-Market relationship (Part 6) rather than as a binding instrument.
- `F-121` — the Obligation Réelle Environnementale is a durable private-law instrument on the land, which is not the same as the instrument binding the contributor's payment. The model must be able to hold both without conflating them.

**Legacy `anchor` is not a substitute for any of this.** `anchor` (6 values) is simultaneously a demand-origin claim, a binding claim and a payer-type claim. Its values map onto Driver, Binding Instrument and the Nature-Market relationship in a way that is many-to-many in both directions; no deterministic re-derivation exists. Disposition in Part K.

## 5.7 Term and continuity (E11)

Contracted duration and observed continuity are different dimensions and both are carried on the Leg:

```
contracted_term:   duration / end date, where evidenced
realisation:       contracted | realised | continuing   (as in 2.3)
```

A 25-year offtake signed in 2025 (`F-97`) is `contracted` with a 25-year term. It is not `continuing`. Presenting it as durable would be a methodological consequence presented as an empirical finding (F7.19).

---

# Part 6 — Nature Market relationships

## 6.1 The rule

A Nature Market or Mechanism relationship is a **typed relationship**, never a Leg, never a synthetic payment, and never an assumption of canonical Mechanism status.

Legacy `enabler_ref` mixes markets (`VCM`, `UK BNG`), legal regimes (`CWA §404 / ESA`, `ORE`), standards (`ICMA`, `FSC`, `SFDR`), and named counterparty contracts (`contract (World Bank)`, `sovereign (Petrobras offtake + BNDES finance)`) in one free-text field with 44 distinct values, of which only two use the sibling enabler register key. **`enabler_ref` is not evidence that a canonical Mechanism exists.**

## 6.2 Block

```
nature_market_relationships:
  - market_ref:        free text at pilot stage; canonical mechanism id where one exists
    canonical_status:  is_canonical_mechanism | not_a_mechanism | unresolved
    relationship_type: revenue_source_depends_on_mechanism |
                       qualifying_payment_organised_through_mechanism |
                       mechanism_affects_contractual_terms |
                       contextual_only |
                       unclear
    affected_legs:     [ leg_id, ... ]   where the relationship attaches to specific economics
    evidence:          pointers
```

Relationship types, distinguished:

- **`revenue_source_depends_on_mechanism`** — without the mechanism the revenue does not exist. `F-128` and the Environment Act BNG duty.
- **`qualifying_payment_organised_through_mechanism`** — the payment exists independently of the Object and is routed, standardised or verified through the mechanism. `F-97` and the VCM: the Microsoft offtake is a bilateral contract, but the credits are issued and retired under Verra.
- **`mechanism_affects_contractual_terms`** — the mechanism changes terms without being the revenue source. The pairing with `nature_relationship: terms` should be frequent, and where it is not, one of the two is probably miscoded.
- **`contextual_only`** — the mechanism is named in evidence but no economic dependency is established. `F-04`'s `enabler_ref: VCM` on a record with no carbon revenue anywhere is the pilot's test case, and `contextual_only` may still be too generous.
- **`unclear`** — a relationship is asserted in the legacy record but its nature is not evidenced.

`affected_legs` is what prevents the Explorer from displaying "depends on carbon markets" for an Object whose carbon exposure is one small Leg among several.

---

# Part 7 — Evidence

## 7.1 The problem this must solve

The legacy corpus has **record-level sources only**: 324 source strings across 134 records, attached to the record, with nothing linking a specific observation to a specific source. Every new structured observation in the pilot must therefore state honestly what it can and cannot point at.

## 7.2 Evidence pointer

```
evidence:
  - source_ref:   S1..Sn  (index into the legacy record's own sources list) | record_level
    linkage:      explicit | record_level_only | derived | absent
    statement:    explicit_fact | analyst_interpretation | derived_classification
    confidence:   high | medium | low
    note:         optional; legacy uncertainty qualifier preserved verbatim
```

### `linkage`

- `explicit` — the legacy record identifies which source supports this observation (rare; a handful of records name a source inline, e.g. `F-97`'s Sylvera caveat, `F-11`'s Toth attribution).
- `record_level_only` — the observation is supported somewhere in the record's source set, but the record does not establish which source. **This is the expected default and must be visible as such.**
- `derived` — the observation is a classification produced by this pilot from legacy content, not a source statement.
- `absent` — the observation is asserted in the legacy record with no source support identifiable at all.

### `statement`

Preserves the Product Brief's "separate observation from interpretation":

- `explicit_fact` — stated in the legacy record as fact.
- `analyst_interpretation` — the legacy analyst's reading, typically living in `mismatch` or `note`.
- `derived_classification` — produced by applying this candidate model.

`mismatch` and `note` are almost entirely `analyst_interpretation`, and re-encoding them as facts would launder a decade of legacy judgement into evidence.

### `confidence`

**Confidence is not raised because a classification seems obvious.** A `derived_classification` inherits at most the confidence of the evidence it derives from, and `record_level_only` linkage caps confidence at `medium` for any observation whose support cannot be located. Legacy `confidence` is a record-level scalar with 10 records simultaneously `low` and `verified`; it is not carried forward as an observation-level value.

## 7.3 Uncertainty preservation

German and English legacy qualifiers are preserved **verbatim** in `note` and are not normalised into the confidence scale. `n/a` is known to carry at least three meanings in this corpus; `nicht belegt`, `nicht offengelegt`, `noch nicht`, `Firmenangabe`, `vermutlich` and `unklar` are not synonyms, and mapping them onto one scale before their meanings are established would destroy the evidence for that mapping.

## 7.4 Explicit unresolved fields

Every re-encoded record carries an `unresolved` list naming, in words, what could not be established. Empty fields are ambiguous — they may mean "not applicable", "not evidenced" or "not attempted". A named unresolved item means the third has been excluded.

**Fields are not filled for completeness.** The legacy register's 100 % formal completeness on 20 fields is precisely the failure mode this replaces.

---

# Part 8 — What this candidate deliberately does not do

- **No JSON Schema, no Pydantic, no types, no cardinality, no validation rules.** Those belong to the Data Model, after this evidence is red-teamed.
- **No canonical Entity register.** Entities are referenced by name and class in the pilot. A canonical entity model is a separate design problem and the pilot does not have enough entities to inform it.
- **No events / observations layer.** Track-change-not-state (PB) requires it; twelve records cannot design it.
- **No amount aggregation, no analytical views, no denominators.** F7 and F11 govern that layer and it is out of pilot scope.
- **No Anchor Matrix derivation.** Legacy `anchor` and `quadrant` are carried into the pilot only as legacy pointers. No derivation rule exists, and inventing one here would smuggle the predecessor taxonomy back into the canonical model in violation of PB-10.c.
- **No lifecycle vocabulary taken from Product UX.** The derivation in 1.3 runs Product-ward only.

# Part 9 — Open questions this candidate cannot settle

1. **Object multiplicity.** `F-04`, `F-128` and `F-116` each imply more than one Object under D2. Whether V1 splits them, or carries one Object with an explicit boundary note, is a Database & Schema decision with migration consequences for the whole corpus.
2. **Deployment Legs.** Whether the qualifying economics of a grant-funded or facility structure can be represented without a function for payments out of the Object.
3. **`object_class: neither` vs a rejected-candidate register (B10).**
4. **Whether `ecosystem_service_payment` survives as a category distinct from `biodiversity_payment`.**
5. **Whether `land_resource_production_revenue` should survive as a category distinct from `commercial_operating_revenue`, or become an attribute.**
6. **Whether `self` payer mode (E4) and issuer-borne outcome payments (`F-10`) are the same thing.**
7. **Ex-post payer resolution in risk-transfer structures** — where an outcome fails and the investor bears the cost, the Payer at inception and the Payer ex post differ. E12 covers the time-basis requirement but not the representation.
8. **Whether `nature_focus.subject` can ever be controlled**, or whether it remains evidence-bound free text indefinitely.
