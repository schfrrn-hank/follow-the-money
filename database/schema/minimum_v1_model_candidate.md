# Minimum V1 Model — Candidate Representation (v3, pre-freeze)

```
STATUS: PILOT CANDIDATE — NON-CANONICAL
```

**Version:** v3 · supersedes v2 (`f3a46ea`) and v1 (`b7516e6`)
**Governing:** Product Brief v1.3 FINAL → Methodological Constitution v1.2 FINAL → `governance/PRODUCT_DECISIONS.md` (P-01…P-05, read from `main` @ `85e46f3`) → this document → Coding Manual → staging
**Tested against:** `database/staging/v1_pilot_reencoded.yaml` — 16 legacy records → 12 canonical Objects + 4 rejected/entity-only outcomes
**Validated by:** `database/schema/v1_pilot_validation.py` — **0 violations of implemented validation rules**
**Changes:** `database/audits/v1_pilot_v3_diff.md`
**Not:** a Data Model, a JSON Schema, a Pydantic model, an approved vocabulary
**Full-corpus migration NOT authorised.** No corpus-level qualified-Vehicle count may be inferred or published.

## What v3 changed

v2 fixed the architecture. v3 fixes the *discipline* around it, on the strength of an independent red-team pass:

1. **P-05 applied.** V1 is about financial structures. Operating companies are Entities by default; a distinct financing structure associated with a company may itself qualify. Three pilot records left the Object population; one new Object was found inside a record tagged `operator`.
2. **Object-boundary stopping rule for economic analysis.** Economic analysis stops at the Object boundary. A credit fund's revenue source is debt service, not its borrowers' commodity sales.
3. **`economic_engine` → `economic_support` with a typed `support_type`.** A grant and earned revenue can no longer be compared as the same economic category.
4. **Attribution discipline.** `attributable_to_specific_engine` now requires an evidenced or instrument-mechanic link. "Only one source observed" is not exclusivity.
5. **Evidence-confidence cap enforced.** 47 `record_level_only + confidence: high` pointers corrected; the cap is now a validation rule.
6. **`blended` removed** as a canonical or derived classification.
7. **Deployment/Payer economic substance and F11 aggregation boundaries.**
8. **Time-indexed Payer, E11 terminology mapping, `class_identified` boundary, Payment Object cardinality, Payer Benefit discipline.**

**The v2 architecture is not reopened.** Object → Leg → Entity, Legs as Entity → Entity relationships associated with an Object, Objects never as endpoints, canonical `object_uid`, Entity Registry, four-condition B2, D2 multiplicity, lifecycle separate from accessibility, Leg-level realisation, capital deployment, contractual terms, Capital Provider ≠ Payer, Amount ≠ Quantity, negative findings, rejected candidates, legacy fields as non-governing lineage, market relationships that never create Legs, and the three-part return model all stand unchanged.

---

# Part 1 — Architecture (frozen from v2)

```
Object  ──associated with──  Leg  ──from──►  Entity
                              └────to──────►  Entity
```

Every Leg carries `from_entity`, `to_entity`, `object_uid`. An Object is never an endpoint (validation R4). Where a Vehicle corresponds to or is operated by a legal entity, the Object carries `vehicle_entity` and `operating_entity`; either may be `null`. Only entities named in the evidence enter the registry (51 in the pilot). Roles belong to Legs (D1).

Object identity: `object_uid` (canonical, separate from `legacy_lineage`), `name`, `object_class`, `geography`, `object_boundary` where D2 splits or merges, `legacy_snapshot` (lineage only; governs nothing, validation R7).

---

# Part 2 — Object population: P-05 and the operator boundary

**P-05 constrains Product scope. It does not redefine B1.** Canonical B1/B2 remain governing; P-05 tells the researcher where V1 is looking.

### The operational rule (Coding Manual CM-01, v3)

> An operating company is an **Entity** by default. Company-level equity, VC, PE, ordinary corporate financing, working capital and company revenue do **not** by themselves place a company in the V1 Object population.
>
> A **distinct financing structure** associated with a company is a candidate Object where canonical B1/B2 are satisfied — a fund, a facility, an SPV, a bond, a dedicated raise, a project-financing structure through which capital is pooled, allocated or deployed.
>
> Product does not prescribe the legal form. The test is whether evidence establishes a distinct structure through which capital passes, not whether the entity is incorporated in a particular way.

### What the operator test produced (4 records; see the v3 diff §B)

| Record | Distinct financing structure? | Outcome |
|---|---|---|
| `F-72` GreenCollar | No — KKR 49%/$100m and OTPP majority are company equity | Entity retained; leaves the Object population |
| `F-94` GreenTrees | No — one credit sale, no capital side at all | Entity retained; leaves the Object population |
| `F-97` Chestnut Carbon | No — "Kimmeridge-backed" is company backing | Entity retained; leaves the Object population |
| `F-82` Wild Capital | **Yes** — Wild Capital Fund I, closed 2026 | New Object `F-82#fund-i` |

An operating company may still operate a qualifying Object, sponsor one, receive capital from one, or appear on its Legs. `EN-CHESTNUT-CARBON`, `EN-GREENCOLLAR`, `EN-GREENTREES` and `EN-MOMBAK` are all retained as Entities for exactly that reason.

**The disposition is recorded, not hidden.** A record leaving the population goes into `rejected_candidates` with `disposition: entity_retained_leaves_object_population`, the rejection rule, the full B2 assessment at rejection, and any observations worth preserving (validation S5).

---

# Part 3 — Qualification

Four independently assessed conditions, each with `state ∈ {met, not_met, unresolved}`, a `basis`, `qualification_support` references and evidence. The verdict is derived and never authored (R1).

**Validation added in v3 (§9 of the brief):**

| Rule | Statement |
|---|---|
| R2 | `b2_1` consistent with `object_class` (met → vehicle/mechanism; not_met → neither; unresolved → unresolved) |
| **R2b** | `b2_3` met **requires** `b2_2` met — the object of a relationship cannot be assessed where the relationship is not established |
| **R10** | `b2_2` met requires a resolvable `qualification_support` that is a Leg of a function capable of evidencing a payment, allocation or contractual term, **or** a designated allocation |
| **R11** | `b2_3` met requires a support whose Nature Relationship is `existence`, **or** a designated allocation. An `existence`/revenue Leg is *not* required where qualification validly arises through allocation or contractual term |
| **R12** | `b2_4` met requires the Object's own entity to be a party to a qualification-supporting relationship (Vehicles only; Mechanism candidates are exempt by construction) |
| **R13** | **No circular qualification.** Every `existence` relationship carries an `independent_evidence_basis` stating what evidences it independently of the Object's qualification status |

R2b changed two records in the pilot: `F-116` and `F-108` both had `b2_3: met` sitting above an unresolved `b2_2`.

**Qualification through allocation.** `designated_allocation` (B7) is an attribute of the structure, never a Leg, and it can carry B2.2/B2.3 on its own. `F-128` qualifies through a bounded designated allocation plus directly evidenced relationships — not through a revenue Leg alone.

---

# Part 4 — Economic relationships

Six functions, unchanged: `capital_in`, `capital_return`, `revenue_in`, `capital_deployment`, `risk_cover`, `contractual_term`.

## 4.1 The Object-boundary stopping rule (new in v3)

> **Economic analysis stops at the economically relevant Object boundary unless a lower-level relationship is itself represented and evidenced as a relevant canonical Object or relationship.**

A credit fund receives interest and principal from borrowers. Its revenue source is `credit_service` — **not** the borrowers' operating sales, commodity sales or their customers' payments, however much those ultimately support debt service. Without this rule Follow the Money becomes an unlimited incidence chain.

Consistency: D2 (Object boundaries), D3 (no automatic transitive look-through), E2 (the Payer stopping rule, by analogy), P-03 (return source must remain answerable). `F-134` is the worked case; v2 coded `conventional_operating_revenue` and that was the look-through.

The rule cuts the other way too. `F-116`'s D4 re-audit (v3 diff §M) removed relationships imported *upward* from a lower level; the stopping rule and D4 together mean **the analysis does not travel in either direction without an evidenced cross-level contractual reference.**

## 4.2 Leg block

```
leg_id · object_uid · function
from_entity · to_entity · [intermediary]
nature_relationship: existence | terms | none | unclear
[independent_evidence_basis]   required on every `existence` relationship (R13)
realisation:  prospective | contracted | realised | continuing | not_realised | unresolved
conditionality: none | performance | risk_event | unresolved
[capital_type] [return_expectation]        capital_in only
[support_type] [revenue_source]            economic support relationships
[instrument_form]                          mechanics where they differ from source
[investor_return_form]                     capital_return only
[deployment_class]                         capital_deployment only (R15)
[binds]                                    contractual_term only (R16)
[aggregation_boundary] at_entry | at_delivery      F11
[amount] [quantity] [price_observation] [contracted_term] [attributes] [allocation_rule]
[payer]        on existence / terms / unclear only — never on `none` (R3)
[third_party_leg]
evidence · uncertainty
```

`class_identified` endpoints require a `class_basis` and may not carry a `class_confidence` stopgap (R5, Part 8).

---

# Part 5 — Economic support, investor return, attribution

P-03 requires the product to answer *where the financial return actually comes from*. Three concepts, three questions, never merged.

## 5.1 Question A — what funds or supports the structure?

```
support_type: earned_revenue_or_payment | non_return_public_funding
            | philanthropic_grant | other_evidenced_support
revenue_source:   ONLY on earned_revenue_or_payment
```

**This split is the point.** A grant and earned revenue answer different questions and must never be comparable as one economic category in a public view. Validation S6 enforces that only earned revenue carries a `revenue_source`.

`revenue_source` values exercised by the pilot: `credit_service` (1), `land_resource_production` (3), `carbon_payment` (3), `biodiversity_payment` (3), `ecosystem_service_payment` (1). Available but unexercised and therefore not frozen into the vocabulary: `commercial_operating_revenue`, `asset_appreciation`, `fee_revenue`. Terminals: `other_evidenced`, `unclear`.

Rules that survive from v2: the source is chosen by the **object of the payment**, except for non-return funding where the funding itself is the support (so a carbon credit bought by a state-owned enterprise is `carbon_payment` with a public payer, not public funding); no separate habitat/mitigation source; `mixed` is never authored — `mixed_economics` is derived from more than one support entry, and R17 requires it to expose its basis.

Object-level `economic_support` must derive from supporting relationships. An entry with no Legs is a validation error (S6): **no authored Object-level support without an evidenced relationship.**

## 5.2 Question B — how do capital providers receive return?

`investor_return_form` on `capital_return` Legs: `fund_distribution`, `coupon`, `outcome_linked_payment`, `no_financial_return`, `unresolved`. Every `capital_return` Leg must be reflected in the Object's `investor_return` representation (R14).

## 5.3 Question C — return attribution

```
attribution:
  state: attributable_to_specific_engine
       | attributable_to_multiple_engines_allocation_undisclosed
       | supported_by_general_vehicle_economics
       | not_applicable
       | unresolved
  link_basis: explicit_evidence | instrument_mechanics | not_established | not_applicable
  engines · basis · confidence
```

**The v3 rule (R9):** `attributable_to_specific_engine` may be used **only** where explicit evidence links investor return to that source, or where contractual/instrument mechanics establish the link. **"No other engine evidenced" is not "no other engine exists."** Where only one source is observed and exclusivity is not established, use `supported_by_general_vehicle_economics` or `unresolved`.

Applying it removed every specific-engine attribution in the pilot. The distribution is now: `unresolved` 5, `supported_by_general_vehicle_economics` 3, `attributable_to_multiple_engines_allocation_undisclosed` 1, `not_applicable` 1.

`F-37` remains the reference output and is the pilot's only substantive positive attribution:

> Economic support: timber + carbon. Investor return: fund distribution. Relative contribution: undisclosed.

Its `link_basis` is `instrument_mechanics`: a closed-end fund distributes the proceeds of its own portfolio, and both evidenced revenue relationships accrue to the fund entity. That establishes the **set** of contributing sources. It establishes nothing about proportions, and F7.7 forbids constructing them.

**`return_source_traceable` remains withdrawn** as a public Product field. It is an internal coverage metric only.

---

# Part 6 — Capital

`capital_type` is a list: `fund_commitment`, `equity`, `debt`, `mezzanine`, `grant`, `concessional`, `first_loss`, `guarantee_backed`, `other_evidenced`.

`return_expectation`: `market` · `concessional` · `none` · `unresolved`. Requires documented terms, a documented return target, instrument mechanics that establish the return, or equivalent. Where derived, the basis is recorded. Otherwise `unresolved`. Across 15 `capital_in` Legs the pilot has 13 `unresolved`, 1 `concessional` (evidenced from loan terms) and 1 `none`; **`market` appears zero times.**

## `blended` is removed (v3, §8)

The Constitution requires concessional capital to remain distinguishable; it defines no canonical blended-finance test. There is no canonical or derived `blended` field. What is preserved: individual capital Legs, Capital Provider, capital type, return expectation, and concessionality evidence. Legacy `capital: blended` is lineage only. Any future blended-finance analysis requires an explicit analytical protocol, not a derived boolean.

---

# Part 7 — Lifecycle, and the E11 mapping

Five independent dimensions, unchanged: `existence`, `capital_formation`, `operation`, `closure`, `investor_accessibility`, each with `unresolved`, plus optional `scope_of_state`.

`closure: open` requires evidence of the state. Absence of closure evidence is `unresolved`. One `open` survives in the pilot (`F-10`, documented maturity in the future).

## E11 terminology mapping (v3, §13)

The Constitution uses **contracted / operating / continuing**. The Leg model uses **prospective / contracted / realised / continuing**. These are not a silent replacement; the mapping is explicit:

| Constitution E11 / G3 | Where it lives | Definition |
|---|---|---|
| — | Leg `realisation: prospective` | no relationship established yet |
| **contracted** | Leg `realisation: contracted` | the payment relationship is contractually established |
| **operating** | **Object** `derived.qualifying_payment_state: operating` | at least one **realised qualifying** payment is evidenced — an Object-level state derived from `existence` relationships, not a Leg state |
| — | Leg `realisation: realised` | at least one payment or transaction is evidenced **on that relationship**, whether or not it is a qualifying Nature payment |
| **continuing** | Leg and Object | realised across at least two periods |

`realised` (Leg) and `operating` (Object) are deliberately different: a realised *deployment* does not make an Object `operating`, because `operating` is about a realised qualifying payment. In the pilot two deployments are `realised` and **no Object is `operating`** — `qualifying_payment_state` is `contracted` on four Objects and `unresolved` or `not_applicable` on the rest. R17 requires the state to expose its basis wherever it asserts something.

---

# Part 8 — Entities, classes and the `class_identified` boundary

Four levels, operationally distinguished (v3, §16):

| Level | Test | Where it lives |
|---|---|---|
| `identified` | a named Entity independently evidenced in the relationship | endpoint `entity_ref` |
| `class_identified` | **independent evidence establishes that members of the class actually participate** in the relevant relationship | endpoint + mandatory `class_basis` |
| **asserted / target class** | a sponsor or interested party claims intended buyers, payers or investors, without independent evidence | **`asserted_classes` Observation** — the endpoint is `unknown` |
| `unknown` | evidence does not establish identity or class | endpoint |

A statutory duty constitutes a class (`F-128`: developers under the BNG duty). A published private standard constitutes a class (`F-07`: companies under RSPO remediation obligations). A sponsor's target list does not (`F-108`: pension funds as target LPs; water utilities as intended beneficiaries).

**The `class_confidence` stopgap is removed and is now a validation error.** It hid the semantic distinction instead of expressing it. `F-108` moved from `class_identified` + low confidence to `unknown` + two `asserted_classes` observations.

---

# Part 9 — Payer

Payer blocks sit on `existence`, `terms` and `unclear` relationships. On `terms`: `payer_state: not_applicable` and no identity (C4, R3). **On `none`: no payer block at all** — v2 created them for schema completeness and v3 forbids it (R3).

Vocabularies unchanged: `payer_state`, `payment_object`, `payment_driver`, `payer_benefit`, `binding_instrument`, plus `payer_stopping_rule` where E2 does visible work.

## 9.1 Payment Object cardinality (v3, §14)

**Single-valued by default.** Where separate payments exist for separate Nature objects, represent separate relationships. A multi-valued Payment Object is acceptable **only** where one indivisible payment genuinely pays for several Nature objects.

`F-121` is the worked case and it resolves to a single value: the record names carbon alongside biodiversity among the ecosystem services delivered, but the fund's stated purpose and site-selection criterion is high-biodiversity forest and no separate carbon payment is evidenced. One source sentence mentioning two things is not one payment for two objects.

## 9.2 Payer Benefit (v3, §15)

Reputation, ESG benefit, strategic benefit and social licence are **never inferred**. Tax or fiscal treatment may be represented where evidenced. Where the Constitution's working vocabulary lacks an exact machine value, `other_evidenced` plus a verbatim evidence basis is preferred over changing the Constitution for vocabulary completeness.

`F-121` resolves to `payer_benefit: unknown`, and the v3 finding is that this is an **evidence gap, not a vocabulary gap**: French mécénat commonly carries a fiscal benefit, but this record evidences none, so `other_evidenced` would itself be an inference.

## 9.3 Time-indexed Payer (v3, §12)

```
payer.time_basis:
  - phase · effective_from · relationship_state · payer_state · note
```

Minimum V1 does not require an Events architecture. It does require that a Payer claim is not frozen as a timeless identity where the economics change after a trigger (E12). R18 requires a `time_basis` wherever a substantive Payer claim sits on a contracted or realised relationship.

`F-10` is the stress case: at issuance the exposure to Nature performance sits with the investors who accepted a variable component; after CRU verification the actor whose resources are diminished is either the purchaser (pass-through) or the issuer (issuer-borne). Two phases, both `payer_state: unknown`, neither collapsed into the other.

Full event history is backlog, not V1.

---

# Part 10 — Deployment, Payer and F11 aggregation

`capital_deployment` carries a mandatory `deployment_class` (R15). CM-22's blanket `not_applicable` is replaced by economic substance:

| Class | Payer treatment | Pilot instance |
|---|---|---|
| `ordinary_return_seeking_deployment` | `not_applicable` — investment or loan made with return expectation | 4 Legs (`F-10-L4`, `F-116-L3`, `F-108-L4`, `F-128-L4`) |
| `non_return_capital_funding_qualifying_activity` | **a Payer may exist** — E5: the provider may itself be the Payer, and the fact must not be lost because the transfer is operationally a deployment | none in scope (the pilot's instance, the USFS cost-share, sits at a level the D4 re-audit excluded) |
| `procurement_payment_in_substance` | classified by substance as a payment, not hidden inside deployment | none in the pilot |
| `downstream_movement_of_identified_nature_payment` | `not_applicable` **plus a mandatory `upstream_payer_leg`** — do not double-count or create a second Payer | 1 Leg (`F-121-L2`) |

## F11 worked chain (`F-10`)

| Leg | Boundary | Amount |
|---|---|---|
| `F-10-L1` bond investors → IBRD | **at_entry** | $225m (vehicle size) |
| `F-10-L4` IBRD → developer | **at_delivery** | ~$36m (mobilised capital) |

Same economic chain. An analysis declares **one** boundary and never sums both: at_entry is $225m, at_delivery is ~$36m. `F-10-L5` (a CRU purchaser paying for an outcome) is a **different** chain, also `at_entry`, and is not additive with the bond principal (F7.11).

`F-121` shows the same discipline on a philanthropic chain: contributors → fund is `at_entry`, fund → project holders is `at_delivery`, and the second carries `upstream_payer_leg: F-121-L1` so the Payer is counted once.

---

# Part 11 — Nature Market relationships

Unchanged. Typed relationship, never a Leg, never an assumption of canonical Mechanism status: `mechanism_creates_or_organises_revenue_source`, `qualifying_payment_occurs_through_mechanism`, `mechanism_affects_contractual_terms`, `contextual_enabling_only`, `unclear`. `affected_legs` bounds the claim.

Pilot: 9 entries on 8 Objects; `canonical_status` is `unresolved` on 8 and `not_a_mechanism` on 1. **Zero confirmed canonical Mechanisms** — the enabler register is outside this repository and `enabler_ref` is not evidence.

---

# Part 12 — Amounts, Quantities, Prices

Unchanged and not reopened. Monetary Amounts carry `value`, `currency`, `economic_type`, `basis`, `period`; the F8 types plus the Data Model additions `projected_revenue`, `expected_financing`, `expected_deployment`, which are never aggregated with target raise, commitments, capital raised, deployed capital, realised revenue, outstanding principal or guarantee exposure. Non-monetary Quantities never carry a currency (S4). Observed transaction prices sit on the Leg that produced them.

---

# Part 13 — Negative findings and rejected candidates

Unchanged. Negative findings require affirmative verification evidence with `what_was_checked`, `result`, `verification` (protocol, sources, as_of) and `uncertainty`. Source silence is never converted into `none`. No synthetic negative Legs. `F-118` has zero Legs, deliberately.

`rejected_candidates` now carries two dispositions: `rejected_no_entity_retained` (`F-118`) and `entity_retained_leaves_object_population` (`F-97`, `F-72`, `F-94`, under P-05). Both are excluded from every Object count and every Explorer view and both remain traceable (S5).

---

# Part 14 — Evidence

Unchanged in structure; enforced in v3.

```
source_ref · linkage: explicit | record_level_only | derived | absent
statement: explicit_fact | analyst_interpretation | derived_classification
confidence: high | medium | low
```

**R8: `record_level_only` caps confidence at `medium`.** This was Coding Manual CM-71 in v2 and was violated 47 times in the staging data. It is now a validation rule and the data is corrected: 0 occurrences.

Pilot: 176 pointers — `record_level_only` 137 (78%), `explicit` 28, `absent` 11. Confidence: medium 141, low 27, high 8. The high band is now confined to `explicit` linkage.

---

# Part 15 — Validation rules

18 semantic rules plus 6 structural checks, in `database/schema/v1_pilot_validation.py`.

**0 violations of implemented validation rules.**

That statement means exactly what it says. It is **not** evidence that the Coding Manual was followed: most Coding Manual rules are judgements about evidence and are not machine-checkable. The validator's own docstring says so.

Rules that changed the data during this pilot, rather than merely confirming it: R2b (2 records), R8 (47 pointers), R9 (3 attributions), R10 (1 qualification support), R13 (basis added to every `existence` relationship), R15 (deployment classes), R17 (derivation bases), R18 (7 time bases).

---

# Part 16 — What this candidate still does not do

- No JSON Schema, Pydantic, types, cardinality or null semantics.
- No entity deduplication, aliasing or entity-level history.
- No events/observations architecture. `time_basis` is the minimum V1 treatment; full history is backlog.
- No amount aggregation, analytical views or denominators (F7/F11 govern that layer).
- No Anchor Matrix derivation. Legacy fields are lineage only.
- No Product UX labels as canonical fields.
