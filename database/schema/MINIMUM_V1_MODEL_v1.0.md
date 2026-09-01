# Minimum V1 Model — v1.0

```
STATUS: FROZEN — internal v1.2
```

**Version:** internal v1.2, 2026-09-01 — operative B2.4 Mechanism-inapplicability and class/path-specific R1 revision authorised by Product HQ under `BLK-E23-B24-NA-R1-001`. v1.0 was frozen 2026-08-26 by Product HQ decision **P-06** and is not reopened; the filename retains `_v1.0` so existing references resolve.
**What changed in v1.2:** B2.4 admits `not_applicable` only for a positively established Mechanism path; R1 derives qualification by the governed Vehicle or Mechanism path; R12 remains unchanged for Vehicles and new R12M validates the positive Mechanism rule. B2.1--B2.3 and every existing Vehicle encoding retain their prior semantics.
**Supersedes:** pilot candidates v3 (`3ffa38e`), v2 (`f3a46ea`), v1 (`b7516e6`)
**Governing:** Product Brief v1.3 FINAL → Methodological Constitution v1.6 → `governance/PRODUCT_DECISIONS.md` through the approved B2.4 Mechanism decision → this document → `V1_CODING_MANUAL_v1.0.md` → data
**Tested against:** `database/staging/v1_pilot_reencoded.yaml` — 16 legacy records → 12 canonical Objects + 4 rejected/entity-only outcomes
**Enforced by:** `database/schema/v1_migration_gate.py` — mandatory migration gate (P-06)
**Change history:** `database/audits/v1_pilot_v3_diff.md`, `database/audits/v1_pilot_v2_diff.md`
**Not:** a Data Model, a JSON Schema, a Pydantic model, an approved public vocabulary
**Migration of the 134-record corpus is authorised only after the QA protocol is complete (P-06).** No corpus-level qualified-structure count may be inferred, extrapolated or published from the pilot.

## Change control

v1.0 is frozen. It changes only through explicit versioned change control:

1. A proposed change is raised against a named Part of this document with the evidence that motivates it.
2. A change that would alter qualification, Object boundaries, economic interpretation, evidence states or permitted claims is a **methodological** change and goes to Methodology, not to this document.
3. A change that resolves an open Data Model convention is a **v1.x** revision recorded here with its date, its authority and what it supersedes.
4. An **architectural contradiction** found during migration is escalated to Product HQ and Methodology. It does not authorise an in-flight model change and it does not authorise a further pilot without an explicit decision.

Silent revision is not permitted. Superseded text is marked superseded, not deleted.

### v1.2 — 2026-09-01 (operative qualification-state extension)

**Authority:** Product HQ approval with implementation authority for
`BLK-E23-B24-NA-R1-001`, registered in `governance/PRODUCT_DECISIONS.md`.
**Raised against:** Part 3, R1 and R12's Mechanism representation.
**Empirical failure:** the governed E-23 Mechanism disposition is
`QUALIFIES` with B2.4 genuinely `not_applicable`, a combination internal
v1.1 could not serialize without falsely coding B2.4 `met`.

**Decision.** `not_applicable` is admitted only on B2.4 for a positively
established Mechanism path. It is not `met`, not a waiver and never a
representation of missing, insufficient or conflicting evidence. R1 is
class/path-specific. R12/P-16 remains unchanged for Vehicles. R12M
machine-checks the structural antecedents of the positive Mechanism rule;
human adjudication remains responsible for the semantic sufficiency of
the common rule system and organising-function evidence.

**Compatibility.** The canonical Batch 1/2 inventory contains 20 Objects:
19 Vehicles, zero Mechanisms and one unresolved Object class. No existing
canonical encoding changes under v1.2. The predecessor freeze and its
hashes remain immutable.

### v1.1 — 2026-08-27 (documentary harmonisation, clause 3)

**Authority:** Product HQ decision of 2026-08-27, registered as **P-11** in `governance/PRODUCT_DECISIONS.md`.
**Raised against:** Part 2, rule **R11**.
**Supersedes:** the second sentence of R11 ("An `existence`/revenue Leg is *not* required where qualification validly
arises through allocation **or contractual term**"), in so far as it asserts a contractual-term path to `b2_3` met.

**Evidence that motivated it.** R11's operative clause admits two support forms — `existence` or a designated
allocation. R11's own rider, and `V1_CODING_MANUAL_v1.0.md` **CM-09** and **CM-28**, each assert a third: qualification
through a contractual term. No frozen rule defines that path, no support form in the schema carries it, and it is not
implementable from the text as written: a `contractual_term` Leg carries `nature_relationship: terms`, and C4/R3 give a
`terms` relationship `payer_state: not_applicable` and no Payer, so it can never satisfy `existence`.
`v1_migration_gate.py` implements the operative clause exactly and is **not** in error.

**What is decided.** The operative clause is controlling. A `contractual_term` by itself does not satisfy an
existence / realised-allocation qualification requirement. The promise is withdrawn; the threshold is unchanged.

**What is expressly preserved.** `contractual_term` remains first-class evidence of design, obligation, terms or
binding wherever the canonical model admits it. The distinction this revision protects is:

> contractual obligation / design **≠** evidenced existence / payment / allocation.

**Why this is clause 3 and not clause 2.** Nothing that qualified before qualifies differently after. The gate
enforced the operative clause throughout, so no encoding produced under v1.0 changes state under v1.1. Opening a
contractual-term qualification path — as against withdrawing the promise of one — *would* alter qualification and is a
**clause 2 methodological change** for Methodology, not a v1.x revision. It is not made here.

## Decisions applied at freeze (2026-08-26)

| Decision | Effect on this document |
|---|---|
| **P-06** V1 Model freeze | Status FROZEN; validator promoted to mandatory migration gate; no Pilot v4 |
| **P-07** B7 allocation scope | New Part 3.1 — narrowest identifiable financing boundary; validation R19/R20; `F-128` re-encoded |
| **P-08** Mechanism coverage | `enabler_markets_register` imported as a second immutable legacy input; Part 11 updated |
| **P-09** Display of unresolved and entity-only outcomes | Part 16.1 — what the model must expose for the approved display direction |

## What v3 changed (retained for lineage)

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

Four independently assessed conditions carry a `basis`,
`qualification_support` references and evidence. B2.1--B2.3 have
`state ∈ {met, not_met, unresolved}`. B2.4 has
`state ∈ {met, not_met, unresolved, not_applicable}`, but
`not_applicable` is admissible only for a positively established
Mechanism path under R12M. The verdict is derived and never authored
(R1).

**Validation added in v3 (§9 of the brief):**

| Rule | Statement |
|---|---|
| **R1** | A Vehicle qualifies only with B2.1--B2.4 all `met`. A Mechanism qualifies only with B2.1--B2.3 all `met`, B2.4 `not_applicable`, and R12M satisfied. Any applicable required `not_met` derives `does_not_qualify`; otherwise the verdict is `unresolved`. `not_applicable` never counts as `met` |
| **R1A** | `not_applicable` is prohibited on B2.1--B2.3 and on every B2.4 path except an established Mechanism. A Mechanism may not encode B2.4 `met` as a machine convention |
| R2 | `b2_1` consistent with `object_class` (met → vehicle/mechanism; not_met → neither; unresolved → unresolved) |
| **R2b** | `b2_3` met **requires** `b2_2` met — the object of a relationship cannot be assessed where the relationship is not established |
| **R10** | `b2_2` met requires a resolvable `qualification_support` that is a Leg of a function capable of evidencing a payment, allocation or contractual term, **or** a designated allocation |
| **R11** | `b2_3` met requires a support whose Nature Relationship is `existence`, **or** a designated allocation. ~~An `existence`/revenue Leg is *not* required where qualification validly arises through allocation or contractual term~~ — **rider SUPERSEDED v1.1, 2026-08-27** (Product HQ; see Change control, v1.1 entry). The operative clause is controlling: `existence` and designated allocation are the only two support forms that satisfy `b2_3` met. A `contractual_term` Leg carries `nature_relationship: terms` by construction (C4/R3) and does not satisfy this requirement **by itself**. It remains first-class evidence of design, obligation, terms or binding wherever this model otherwise admits it, and is not to be discarded because it cannot carry qualification |
| **R12** | For a Vehicle, `b2_4` met requires the Object's own entity to be a party to the B2.3 qualification-supporting relationship or valid designated-allocation path and separate evidence of receiving, organising or intermediation. P-16 remains controlling |
| **R12M** | For a Mechanism, B2.4 `not_applicable` requires B2.1--B2.3 all `met`, a non-empty positive basis, structurally valid evidence for Mechanism classification and organising function, and resolvable B2.4 support drawn from the same qualifying B2.3 path. Vehicle R12 is skipped only after R12M passes; exemption from Vehicle R12 does not itself establish inapplicability or qualification |
| **R13** | **No circular qualification.** Every `existence` relationship carries an `independent_evidence_basis` stating what evidences it independently of the Object's qualification status |

R2b changed two records in the pilot: `F-116` and `F-108` both had `b2_3: met` sitting above an unresolved `b2_2`.

**Qualification through allocation.** `designated_allocation` (B7) is an attribute of the structure, never a Leg, and it can carry B2.2/B2.3 on its own. `F-128` qualifies through a bounded designated allocation plus directly evidenced relationships — not through a revenue Leg alone.

## 3.1 Allocation scope — the narrowest identifiable financing boundary (P-07)

The open question carried through Pilot v2 and v3 — *does a qualifying designated allocation pull a large generalist vehicle into the corpus?* — is settled by **P-07**:

> A designated Nature allocation may establish qualification only at the narrowest identifiable financing boundary to which that allocation is economically and evidentially attributable. It does not by itself pull a broader generalist Vehicle into scope where the Nature allocation can be represented as a distinct sub-structure, sleeve, facility, programme, mandate or other bounded financing component.
>
> Where no narrower financing boundary is identifiable, the parent Vehicle may qualify, but the Nature allocation must remain explicitly bounded. No Vehicle-level capital, AUM, revenue or return may be attributed to Nature without separate evidence.

### The boundary test

Every `designated_allocation` carries an `allocation_boundary` block. The test is run and **recorded**, including when it comes out negative:

```
allocation_boundary:
  narrower_financing_boundary: not_identifiable | identified | unresolved
  boundary_test_basis: <what was looked for and what the evidence establishes>
  [narrower_boundary_object_uid]        required when `identified`
  qualifying_level: parent_vehicle | narrower_structure
  vehicle_level_attribution_prohibited: true
  bounded_scope_note: <what the allocation may never be read as>
```

- `identified` — the allocation is attributable to a sub-structure, sleeve, facility, programme or mandate that is itself an identifiable financing boundary. **That** structure is the Object; the parent is not pulled in by the allocation.
- `not_identifiable` — no narrower financing boundary exists on the evidence. The parent Vehicle may qualify, and the allocation stays explicitly bounded.
- `unresolved` — the evidence does not settle whether a narrower boundary exists. Qualification through the allocation is **not** available at the parent level until it does; the record carries the gap rather than defaulting upward.

### What the rule is not

It is not look-through. Finding a narrower boundary requires the same evidence as any other Object: D2 places an Object where an external counterparty transacts at a distinct structure. An asset, a site, a project or an activity with no capital of its own and no separate legal counterparty is **not** a narrower financing boundary, and the rule does not license inventing one to avoid qualifying the parent. D3, D4 and the Object-boundary stopping rule (Part 4.1) are unchanged in both directions.

### The attribution prohibition

Where the parent Vehicle qualifies through an allocation, no Vehicle-level capital, AUM, revenue or return may be attributed to Nature without separate evidence. This is enforced, not advised:

| Rule | Statement |
|---|---|
| **R19** | Every `designated_allocation` carries an `allocation_boundary` with a `boundary_test_basis`; `identified` requires a resolvable `narrower_boundary_object_uid`; `unresolved` may not be used as `qualification_support` |
| **R20** | An allocation's `monetary_amount` may only carry `economic_type: designated_allocation`, and the Object must carry no manager- or vehicle-level aggregate (AUM, manager assets, total vehicle size) as an Object amount |

### Worked case — `F-128`

The habitat bank is an asset and an activity: no capital of its own, and every Leg endpoint is already the trust. **No narrower financing boundary is identifiable.** The trust therefore qualifies, and the allocation stays bounded: the manager's $662bn AUM is recorded nowhere as an amount, the trust's allocation to the asset is `value: null` because it is not disclosed, and the record states in terms what the allocation may never be read as.

The negative result is the precedent. A record does not have to produce a narrower structure for the test to have been run.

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

Pilot: 9 entries on 8 Objects; `canonical_status` is `unresolved` on 8 and `not_a_mechanism` on 1. **Zero confirmed canonical Mechanisms across three pilots** — consistently an evidence gap, not a model defect: the Mechanism path encodes end to end with no architectural change.

## 11.1 The enabler-markets import (P-08)

The reason the pilot could not confirm a Mechanism is that the Mechanism population was never in the migrated corpus. `database/legacy/enabler_markets_register.yaml.md` is now imported as a **second immutable legacy input**, on the same terms as the funds register: never modified in place, and its fields govern nothing.

Three constraints follow, and none of them is optional:

1. **Candidacy is not qualification.** An imported record enters the Object population only where canonical B1/B2 are satisfied on evidence. B1's rule-system requirement — repeatability, a rule set, governance — is not weakened to produce a positive result (CM-02a).
2. **`enabler_ref` remains lineage.** A cross-reference from a funds record to an enabler record is not evidence of canonical Mechanism status, and `canonical_status` does not become `confirmed` because the referenced record now exists in the repository.
3. **The register is a documented register, not a census.** Its coverage boundary must be stated wherever its contents are counted or displayed.

`nature_market_relationships` is unchanged: it is a typed relationship, never a Leg, and it never assumes canonical Mechanism status on either side.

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

# Part 15 — Validation and the migration gate

20 semantic rules plus 7 structural checks, in `database/schema/v1_migration_gate.py`.

**0 violations of implemented validation rules.**

That statement means exactly what it says. It is **not** evidence that the Coding Manual was followed: most Coding Manual rules are judgements about evidence and are not machine-checkable. The gate's own docstring says so, and CM-93 fixes the permitted phrasing.

**Under P-06 the gate is mandatory.** No record enters canonical data without passing it. It exits non-zero on any violation, takes any candidate file rather than the pilot file alone, and is run per batch as specified in `database/migrations/V1_MIGRATION_QA_PROTOCOL.md`. Passing the gate is a precondition for publication, never a quality claim: a record can satisfy every machine-checkable rule and still be wrong about its evidence.

Rules that changed the data during the pilots, rather than merely confirming it: R2b (2 records), R8 (47 pointers), R9 (3 attributions), R10 (1 qualification support), R13 (basis added to every `existence` relationship), R15 (deployment classes), R17 (derivation bases), R18 (7 time bases), R19/R20 (1 allocation, at freeze).

---

# Part 16 — Boundaries of v1.0

## 16.1 What the model must expose for the approved display direction (P-09)

P-09 governs presentation, not qualification. But it is only implementable if the data carries the states it asks the product to render, so v1.0 records what must survive into generated public data:

| P-09 requirement | What the model must expose |
|---|---|
| `unresolved` renders as **`Not established`**, never an empty cell | `unresolved` is a stored state, distinct from `none`, `unknown` and `not_applicable` (CM-94, F7.5). It is never written as a null and never normalised away in generation. |
| the missing evidentiary element is exposed where useful | the `basis` / `*_basis` field on the unresolved element, and the record's `unresolved` list |
| P-05 entity-only outcomes stay discoverable | `rejected_candidates` with `disposition`, the rejection rule, and the B2 assessment at rejection (S5) — these must reach generated public data, not stop at staging |
| `No distinct financing structure established.` | the rejection rule on an `entity_retained_leaves_object_population` disposition supports exactly this sentence and no stronger one |

The display copy itself is Website & UX's. What the model owes it is that the distinction is still there to render.

## 16.2 What v1.0 still does not do

- No JSON Schema, Pydantic, types, cardinality or null semantics.
- No entity deduplication, aliasing or entity-level history.
- No events/observations architecture. `time_basis` is the minimum V1 treatment; full history is backlog.
- No amount aggregation, analytical views or denominators (F7/F11 govern that layer).
- No Anchor Matrix derivation. Legacy fields are lineage only.
- No Product UX labels as canonical fields.
