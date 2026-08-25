# Minimum V1 Model — Candidate Representation (v2)

```
STATUS: PILOT CANDIDATE — NON-CANONICAL
```

**Version:** v2 · supersedes v1 (commit `b7516e6`)
**Purpose:** the minimum canonical structure capable of preserving the constitutional distinctions a Vehicles-first V1 Explorer needs
**Tested against:** `database/staging/v1_pilot_reencoded.yaml` (12 legacy records → 12 canonical Objects + 1 rejected candidate)
**Validated by:** `database/schema/v1_pilot_validation.py` — 0 violations
**Operational rules:** `database/schema/v1_coding_manual_candidate.md`
**Changes and residual defects:** `database/audits/v1_pilot_v2_diff.md`
**Not:** a Data Model, a JSON Schema, a Pydantic model, an approved vocabulary
**Product HQ gate:** PASS WITH TECHNICAL ITERATION. Full-corpus migration NOT authorised.

## What changed in v2, in one paragraph

Pilot v1 used the Object as a Leg endpoint. That was wrong under C2/D1 — **a Leg is an Entity → Entity relationship *associated with* an Object** — and it was the root cause of four of the nine defects v1 reported. Fixing it dissolved the "Mechanisms are structurally unrepresentable" claim, dissolved the company-capital-versus-Vehicle-capital hazard, and made the operator-versus-Vehicle question visible as what it actually is. v2 also splits the return question into three concepts that v1 forced into one field, adds two Leg functions the Constitution requires, separates monetary Amounts from physical Quantities, gives negative findings a home, and removes a large amount of inference that exceeded the evidence.

---

# Part 1 — Architecture

## 1.1 The corrected relationship model

```
Object  ──associated with──  Leg  ──from──►  Entity
                              │
                              └──to──►  Entity
```

**Rules:**

1. A Leg is a directed economic relationship **from an Entity to an Entity** (C2).
2. Every Leg carries `from_entity`, `to_entity` and `object_uid`.
3. **An Object is never a Leg endpoint.** Validation rule R4.
4. Where a Vehicle corresponds to, contains or is operated by a legal entity, that Entity is represented separately from the Object. The Object carries `vehicle_entity` (the legal counterparty) and `operating_entity` (the manager/sponsor) where evidenced; either may be `null`.
5. Roles belong to Legs, never permanently to Entities (D1).
6. Entities are never manufactured. Only entities **named in the evidence** enter the registry. Class-level and unknown endpoints are expressed inline on the Leg and are given no registry identity.

## 1.2 What this fixed

| v1 claim | v2 result |
|---|---|
| "A Mechanism's Legs run between third parties; the Leg block assumes the Object is on one end — structural defect." | **Wrong.** With Entity endpoints and an Object association, third-party Legs encode with no special case. `F-114` now carries four such Legs (`third_party_leg: true`) and needed no exception. The remaining question about `F-114` is evidentiary (is ProFloresta+ a system of rules?), not representational. |
| "No distinction between capital into an operating company and capital into a Nature structure — inflates capital aggregates." | **Resolved architecturally.** Company financing is an `entity_observations` entry against the Entity, not a Leg against the Object. `F-122`'s $11m and €4.75m venture rounds are structurally excluded from Object capital aggregates. |
| "One `existence` field for two things that exist to different degrees." | **Resolved architecturally.** The company's existence is an Entity fact; the Object's existence is the Object's. `F-122` needs one field again. |
| "`F-97` object_class is unresolved for no expressible reason." | The operator/Vehicle question is now visible as an **Entity-versus-Object** question, which is what it always was. Still unresolved — but for a reason the model can state (coding rule CM-01). |

## 1.3 Entity block

```
entities:
  EN-<SLUG>:
    name:          as evidenced
    entity_class:  evidenced class
    legal_form:    where evidenced; `unresolved` otherwise
```

Endpoint reference on a Leg:

```
from_entity / to_entity:
  identity:      identified | class_identified | unknown
  entity_ref:    registry key            (identified only)
  entity_class:  evidenced class         (class_identified; optional context otherwise)
  class_basis:   why the class is evidenced rather than merely plausible
  class_confidence: where the class is asserted by an interested party
```

`identified` requires a named counterparty in the evidence. `class_identified` requires the class to be **evidenced** — the statutory duty in `F-128#carlshead` constitutes its class; "institutional investors" usually does not. `unknown` is the default and is not a defect.

Optional on a Leg: `intermediary` — a third Entity that transmits without being a principal (`F-10-L4`, HSBC as arranger). Under E2 an intermediary is never the Payer.

## 1.4 Object identity

| Element | Purpose |
|---|---|
| `object_uid` | canonical identifier; one legacy record may yield several (D2) or none |
| `name` | as evidenced |
| `object_class` | `vehicle` / `mechanism` / `neither` / `unresolved` — this is B2 condition 1 surfaced |
| `operating_entity`, `vehicle_entity` | entity refs, or `null` |
| `geography` | list |
| `legacy_lineage` | file, record id, legacy updated date |
| `object_boundary` | D2 basis and sibling Objects, where the record splits |
| `legacy_snapshot` | lineage only; **governs nothing** (PB-10.c) |

**D2 is applied, not deferred.** `F-128` produced two Objects (`#carlshead`, `#TPUT`); `F-04` produced one encoded and one declared-but-not-encoded (`#MSLF1` has no evidence at all). The point of encoding `F-128#TPUT` is negative: it shows that the qualifying relationship does **not** propagate up the structure (D3). A $662bn-manager property trust is `qualification: unresolved`, not a Nature Finance Vehicle.

---

# Part 2 — Qualification

Unchanged from v1 in structure, and it held. B2 is four independently assessed conditions, each with `state ∈ {met, not_met, unresolved}`, a `basis` and evidence.

```
qualification =
  qualifies         if all four met
  does_not_qualify  if any not_met
  unresolved        otherwise
```

Derived, never authored (validation R1).

**Consistency with Object class (validation R2), added in v2 at Product HQ's instruction:**

| `b2_1` | permitted `object_class` |
|---|---|
| `met` | `vehicle` or `mechanism` |
| `not_met` | `neither` |
| `unresolved` | `unresolved` |

This is what forced the `F-128` correction: v1 carried `object_class: unresolved` alongside `b2_1: met`, which asserted both that the structure had been identified as a Vehicle or Mechanism and that it had not. Resolved in favour of `vehicle`, with the basis recorded on the Object.

**`unresolved` remains a first-class state and absent evidence is never `not_met`.** Across the pilot, `b2_3` returned `unresolved` four times and `not_met` zero times; `not_met` appears only on the rejected candidate, where a named source affirmatively establishes it.

---

# Part 3 — Economic relationships

## 3.1 Function vocabulary — six functions

| Function | Direction | What it is | New in v2 |
|---|---|---|---|
| `capital_in` | Entity → vehicle entity | capital provided on any terms including none | |
| `capital_return` | vehicle entity → Entity | return of or on capital | |
| `revenue_in` | Entity → Entity | revenue or payment accruing to the Object's economics | |
| `capital_deployment` | vehicle entity → Entity | where the Object's capital actually goes | **yes** |
| `risk_cover` | Entity → vehicle entity | economic risk borne without capital and without payment | |
| `contractual_term` | Entity → Entity | a Nature-related contractual term that is not itself a payment | **yes** |

### `capital_deployment`

Represents *where Vehicle capital actually goes* — fund entity → project, asset, operator or recipient. **This is not an expense or accounting model.** Only economically material relationships needed to answer Follow the Money questions are represented; costs, fees, opex and internal transfers stay out (C5).

Five deployment Legs in the pilot. Three of them carry facts that v1 could not represent as relationships at all: `F-10`'s $36m mobilised to the developer (an orphan amount in v1), `F-108`'s Great Yellow investment (the Object's only realised economic event), `F-121`'s ≥70% allocation to project holders.

A deployment Leg carries `payer_state: not_applicable`: a use of capital is not a Nature payment borne by an upstream actor. The Payer question attaches to the revenue side (E1/E2).

### `contractual_term`

B2 permits qualification through a Nature-related contractual term **even where that term is not itself a payment**. v1 had no representation for this and pushed conservation covenants and ORE-type obligations into notes or, worse, into `nature_market_relationships`.

Two in the pilot: `F-128#carlshead`'s 30-year Conservation Covenant and `F-121`'s Obligation Réelle Environnementale. Both carry `binds: nature_outcome` — as distinct from `binding_instrument` on a payment Leg, which binds a payment.

`payer_state` is `not_applicable`: a term relationship carries no payment. **This is not C4.** C4 concerns a *payment* whose terms Nature affects; `contractual_term` concerns a *term* with no payment. Both yield `not_applicable`, for different reasons, and the coding manual keeps them apart.

**No function was added beyond these two.** Deployment and contractual terms were the only representational needs the pilot demonstrated.

## 3.2 Leg block

```
leg_id · object_uid · function
from_entity · to_entity · [intermediary]
nature_relationship:  existence | terms | none | unclear          [C3]
realisation:          prospective | contracted | realised | continuing | not_realised | unresolved   [E11, G3]
conditionality:       none | performance | risk_event | unresolved [C7]
[capital_type]        list, capital_in only
[return_expectation]  capital_in only
[economic_engine]     revenue_in / capital_in-with-existence only
[instrument_form]     the mechanics of the cash, where they differ from the source
[investor_return_form] capital_return only
[amount] [quantity] [price_observation] [contracted_term] [attributes]
[binds]               contractual_term only
[payer]               on existence / terms / unclear relationships
[third_party_leg]     true where neither endpoint is the Object's own entity
evidence · uncertainty
```

`nature_relationship`, `realisation` and `conditionality` are unchanged from v1 and all three held. `existence` / `terms` / `none` / `unclear` never collapsed; C4 was mechanical.

`instrument_form` is new and small. It carries how the cash moves where that differs from where it comes from — `F-134`'s revenue arrives as `interest_and_principal` while its **engine** is the borrowers' conventional operating economics. Separating the two resolves v1 defect 1 without adding a revenue category and without attributing borrower economics to the Object (D3).

## 3.3 D5 — granularity follows evidence

Three rules, applied and visible:

1. **Do not manufacture counterparties.** `F-116`'s beneficiaries are evidenced portfolio-wide, so one class Leg, not one per utility.
2. **Naming an evidenced counterparty is not manufacturing granularity; asserting an unevidenced amount is.** v2 split `F-04`'s four named investors into four Legs with **null amounts**, and split `F-114`'s three named winners into three Legs each carrying its own evidenced clearing price. v1 collapsed both into class Legs and lost the names.
3. **A Leg with no amount is a complete Leg.**

Leg counts remain an invalid denominator (F7.4) — and v2 makes that more true, not less: the count rose from 38 to 48 because the architecture improved, not because the economics did.

---

# Part 4 — Return and revenue: three concepts, not one

P-03 is the highest-priority Product dimension. v1 tried to answer it with one field (`derives_from`) and reported failure on 7 of 8 relationships. The failure was in the question, not the corpus.

## 4.1 The triad

| Concept | Question | Where it lives |
|---|---|---|
| **A. Economic engine** | What economically material revenues or payments support the Vehicle/project economics? | `economic_engine` on Legs; aggregated into `economic_engines` on the Object |
| **B. Investor return form** | How do capital providers receive financial return? | `investor_return_form` on `capital_return` Legs |
| **C. Return attribution** | What does the evidence allow us to say about how A supports B? | `investor_return[].attribution` |

**`derives_from` is withdrawn.** It demanded a link between an investor-return Leg and specific revenue Legs, and it treated the absence of a disclosed allocation as a data failure. Attribution states express the same information without that demand — see 4.4.

**`return_source_traceable` is demoted.** v1 proposed it as a first-class public Product field. It is now an **internal data-quality and coverage concept only**, computed for QA. It does not appear on the Object and must not appear in the Explorer.

## 4.2 Economic engines — vocabulary derived from the pilot

Values **exercised by the evidence**, with their pilot counts:

| Engine | Objects | Notes |
|---|---:|---|
| `carbon_payment` | 4 | `F-10`, `F-37`, `F-97`, `F-114` |
| `land_resource_production` | 3 | timber, agricultural and tenancy revenue — `F-04`, `F-37`, `F-128#carlshead` |
| `ecosystem_service_payment` | 2 | `F-116`, `F-108` |
| `biodiversity_payment` | 2 | `F-128#carlshead`, `F-122` |
| `conventional_operating_revenue` | 1 | `F-134` (borrower economics) |
| `public_funding` | 1 | `F-116` (USFS cost-share) |
| `philanthropic_funding` | 1 | `F-121` (mécénat) |

**Not included, because the pilot did not exercise them:** `asset_appreciation`, `fee_revenue`. Both are plausible (`F-37`'s land, `F-122`'s platform fees) and neither is evidenced. They are added when evidenced, not before. `other_evidenced` and `unclear` remain available as terminals.

Three decisions, two of which reverse v1:

**`public_funding` and `philanthropic_funding` are engines. (REVERSES v1.)** v1 argued both belong on the capital side and excluded them from the revenue vocabulary. The consequence was `F-121` — an Object whose entire purpose is a Nature payment — showing an empty revenue list. The engine concept asks *what supports the economics*, which is broader than *where investor return comes from*, and non-return funding plainly supports economics. The v1 concern is met by a rule, not by exclusion: **the engine is chosen by the object of the payment, except for non-return funding, where the funding itself is the engine.** So `F-114`'s Petrobras purchase is `carbon_payment` with a public payer, not `public_funding`.

**`habitat_mitigation_payment` is still rejected. (UPHOLDS v1.)** `F-128#carlshead` is fully described by `biodiversity_payment` + `payment_driver: obligation` + `mechanism_creates_or_organises_revenue_source`. A separate engine would encode the regulated character three times and make voluntary and compliance biodiversity payments incomparable — the comparison RQ2 and RQ3 require.

**`mixed` is never authored. (UPHOLDS v1.)** `mixed_economics` is derived from more than one engine. Three pilot Objects have two engines.

## 4.3 Investor return form

Values exercised: `fund_distribution` (5), `coupon` (1), `outcome_linked_payment` (1), `no_financial_return` (1), `unresolved` (2).
Not exercised, therefore not included: `interest`, `dividend`, `exit_proceeds`. `F-134`'s LPs receive distributions, not interest — the distinction between the Object's `instrument_form` and the investor's `investor_return_form` is exactly why.

## 4.4 Return attribution — the change that matters

```
attribution:
  state:  attributable_to_specific_engine
        | attributable_to_multiple_engines_allocation_undisclosed
        | supported_by_general_vehicle_economics
        | not_applicable
        | unresolved
  engines: [...]
  basis:   what the evidence says
  confidence:
```

Attribution sits **per investor-return form**, not per Object. `F-10` needs this: its fixed coupon is `supported_by_general_vehicle_economics` (issuer credit, outside the Object boundary) while its variable coupon is `unresolved`. v1 collapsed both into one uninformative state.

**No percentages. No causal attribution.** `attributable_to_multiple_engines_allocation_undisclosed` is a **complete answer**, not a gap:

> **`F-37`** — Economic engines: timber + carbon. Investor return: fund distribution. Relative contribution: undisclosed.

v1 recorded that record as the model's central failure. It is not a failure; it is the correct shape of the answer, and F7.7 forbids the percentage that would "fix" it. Confidence on that entry is `high` — high confidence in the **attribution state**, which is what is being asserted, not in any allocation.

Pilot distribution over 10 investor-return entries: `attributable_to_specific_engine` 3, `attributable_to_multiple_engines_allocation_undisclosed` 2, `supported_by_general_vehicle_economics` 1, `not_applicable` 1, `unresolved` 3.

---

# Part 5 — Capital, and the evidence discipline

## 5.1 Capital type

A **list** per `capital_in` Leg, because the dimensions are not mutually exclusive:

`fund_commitment` · `equity` · `debt` · `mezzanine` · `grant` · `concessional` · `first_loss` · `guarantee_backed` · `other_evidenced`

`fund_commitment` is new in v2 — an LP interest in a fund is not equity in the ordinary sense and v1 had to use `other_evidenced` four times.

**`blended` is not a capital type.** It is derived: an Object is blended where its `capital_in` Legs carry more than one return expectation. In the pilot it could not be derived once — see below.

## 5.2 Return expectation

`market` · `concessional` · `none` · `unresolved`

**A classification must be supported by documented terms, a documented return target, instrument mechanics that actually establish the return, or equivalent evidence.** Where it is derived rather than stated, the derivation basis is recorded on the Leg. Otherwise: `unresolved`.

Applying that rule to v1 produced the single largest correction in this pilot. Over 17 `capital_in` Legs:

| Value | Legs | Basis |
|---|---:|---|
| `unresolved` | 14 | |
| `none` | 2 | `F-121` mécénat; `F-116` public cost-share — both evidenced by the instrument |
| `concessional` | 1 | `F-114` BNDES — evidenced by the terms (~1% p.a., 25 years, 5-year grace), not by the lender's identity |
| `market` | **0** | |

v1 asserted `market` on seven Legs, every one of them inferred from the vehicle being called a fund, a bond or private equity. **Not one survived.** Legacy `capital: blended` sits on 54 of 134 corpus records; in the pilot, blendedness could not be derived for a single Object.

## 5.3 The same discipline applied to lifecycle

`closure: open` was asserted on eight v1 Objects purely because no closure was documented. **Absence of closure evidence is not evidence that a Vehicle is open.** All eight became `unresolved`. One survives as `open`: `F-10`, derived from a documented maturity date in the future — a documented instrument term, not an absence.

Two further corrections of the same kind: `F-10` `operation: fully_deployed` → `unresolved` (v1's own note said full deployment was not stated), and `F-10` `investor_accessibility: never_open` → `unresolved`.

Two derived values were **kept**, with their basis now explicit, because they rest on instrument mechanics rather than on silence: `F-37` `closed_to_new_investors` (documented final close of a closed-end fund) and `F-108` `open_to_new_investors` (evidenced fundraising with no close).

---

# Part 6 — Lifecycle

Five independent dimensions, retained from v1 because they earned it, with one new state.

| Dimension | Values |
|---|---|
| `existence` | `established` · `announced_not_established` · `never_established` · `terminated` · `unresolved` |
| `capital_formation` | `no_capital_evidenced` · `target_only` · `commitments_evidenced` · **`partially_raised_no_close`** · `first_close` · `final_close` · `not_applicable` · `unresolved` |
| `operation` | `no_deployment_evidenced` · `deploying` · `fully_deployed` · `not_applicable` · `unresolved` |
| `closure` | `open` · `completed` · `matured` · `terminated_early` · `unresolved` |
| `investor_accessibility` | `open_to_new_investors` · `closed_to_new_investors` · `never_open` · `not_applicable` · `unresolved` |

`partially_raised_no_close` is new: `F-108` has seed capital in, a target, and an explicit statement that no first close is evidenced. v1 used `commitments_evidenced` and flagged it as the least wrong option.

Optional `scope_of_state` on any dimension, where the state applies to something narrower than the whole Object (`F-97` existence applies to the operating company).

**Three separations that hold:**

1. **Lifecycle ≠ Leg realisation.** `F-10` is unresolved on deployment and its Nature payment Leg is prospective. `F-37` is closed to new investors and its Nature payments are contracted, not realised. Across 48 Legs: `contracted` 17, `prospective` 15, `unresolved` 10, `realised` 6.
2. **Lifecycle ≠ investor accessibility.** `not_applicable` on four Objects — `F-121` (no investor side), `F-114` (no investor side), `F-128#carlshead` (accessibility belongs to the sibling trust), `F-122` (nothing investable exists). Four different situations that a binary would render identically.
3. **B2.1 ≠ existence.** `F-116` is `b2_1: met` with `existence: unresolved` — identifiable as a structure, not evidenced as constituted. Permitted by validation R2 and documented in the coding manual.

**Product UX labels are not canonical fields.** "Live", "Historical", "Closed", "Raising" may be derived downstream from these five dimensions. The derivation runs Product-ward only, and any Object resolving to no bucket is shown as unresolved rather than placed in the most flattering one.

---

# Part 7 — Payer, Payment Object, Driver, Binding

Structurally unchanged from v1; it held.

The payer block sits on `existence`, `terms` and `unclear` relationships. On `terms` it is `payer_state: not_applicable` and nothing else (C4, validation R3). On `none` it is absent. On `capital_deployment` and `contractual_term` it is `not_applicable` with a stated basis.

```
payer_state: identified | class_identified | unknown | none | not_applicable | self
payment_object: biodiversity_outcome | carbon_outcome | ecosystem_service |
                land_use_restriction | commodity_attribute | other_evidenced | unknown
payment_driver: obligation | commitment | operational_need | mandate_to_spend |
                discretionary | unknown
payer_benefit:  permission | input_or_service | risk_reduction | claim |
                none_identified | unknown
binding_instrument: contract | statutory_or_regulatory_rule | budget_appropriation |
                    standard_or_scheme_rule | internal_policy | none | unknown
payer_stopping_rule: recorded where E2 does visible work
```

Pilot coverage over 14 substantive payer blocks: Payment Object known 13, Payer Benefit 10, Binding Instrument 10, Payment Driver 7. All three of Object + Driver + Binding known on 6 blocks across 5 Objects.

**Payment Object is easy; Payment Driver is hard.** Sources record what is bought far more often than why. `F-114` is the discipline case: a state-owned enterprise buying restoration credits could be acting under obligation, under a mandate to spend, or discretionarily, and inferring `obligation` from legacy `anchor: sovereign` would reimport exactly the conflation this model exists to remove. Coded `unknown`.

**Binding Instrument binds a payment. It does not bind an outcome.** Where an instrument matters for durability but constitutes no payment, it is a `contractual_term` Leg (Part 3.1) — not a stretched `binding_instrument` value, and not a note.

**Silence is `unknown`.** Zero payer blocks in the pilot carry `none`. The only `none` in the whole artefact is on the rejected candidate, where a named source affirmatively establishes that no payer was found.

**`self` remains unused.** `F-10` is the candidate and could not be coded: whether the variable coupon is a pass-through (Payer = the CRU buyer under E2) or issuer-borne (`terms` + `not_applicable`, with `self` describing a different relationship) is not evidenced. Coding it would manufacture the answer to the central Payer question.

---

# Part 8 — Nature Market relationships

A typed relationship. Never a Leg. Never a synthetic payment. Never an assumption of canonical Mechanism status.

```
market_ref · canonical_status: is_canonical_mechanism | not_a_mechanism | unresolved
relationship_type:
    mechanism_creates_or_organises_revenue_source
  | qualifying_payment_occurs_through_mechanism
  | mechanism_affects_contractual_terms
  | contextual_enabling_only
  | unclear
affected_legs · evidence
```

Pilot: 9 entries on 7 Objects. `unclear` 4, `qualifying_payment_occurs_through_mechanism` 2, `contextual_enabling_only` 2, `mechanism_creates_or_organises_revenue_source` 1. `canonical_status` is `unresolved` on 7 and `not_a_mechanism` on 2; **none could be confirmed as a canonical Mechanism**, because the enabler register is outside this repository and `enabler_ref` is not evidence.

The two substantive types stayed distinct under pressure:

- **creates/organises** — `F-128#carlshead`: remove the Environment Act duty and the revenue disappears.
- **occurs through** — `F-37`, `F-97`: the offtakes are bilateral contracts that would exist without the VCM; the mechanism issues, verifies and retires. Remove it and the payment needs different plumbing, not a different buyer.

`affected_legs` prevents the Explorer from showing "depends on carbon markets" for an Object whose carbon exposure is one Leg among several.

`F-04`'s legacy `enabler_ref: VCM`, on a record with no carbon economics anywhere, is `unclear` with `affected_legs: []` — even `contextual_enabling_only` would overstate it.

---

# Part 9 — Amounts, Quantities, Price observations

**No Constitution change is proposed.** F8's semantic principle — economically different amounts must remain distinct — is preserved and extended at Data Model level.

## 9.1 Monetary Amounts

F8 types, plus three Data Model additions that the pilot demonstrated a need for:

`vehicle_size` · `capital_target` · `capital_committed` · `capital_raised` · `capital_deployed` · `realised_payment` · `realised_revenue` · `contracted_future_payment` · `designated_allocation` · `guarantee_or_risk_exposure` · `asset_value` · `mechanism_market_volume` · `mobilised_capital` · **`projected_revenue`** · **`expected_financing`** · **`expected_deployment`**

The three additions are **never aggregated** with target raise, commitments, capital raised, capital deployed, realised revenue, outstanding principal or guarantee exposure. `F-128#carlshead`'s ~£17m is `projected_revenue`; `F-116`'s ≥$50m is `expected_deployment`.

Every Amount carries `value`, `currency`, `economic_type`, `basis`, `period` and evidence. `value: null` is valid and means the relationship is evidenced and the amount is not.

## 9.2 Non-monetary Quantities — separated in v2

A Quantity is never an Amount and carries no currency (validation S4).

`contracted_delivery_volume` · `issuable_unit_inventory` · `physical_asset_stock` · `area_under_management` · `area_under_covenant` · `target_area` · `target_outcome_volume` · `platform_coverage`

12 in the pilot: carbon credit volumes, biodiversity units, hectares, acres, trees, tonnes of CO2. v1 pushed several of these into `contracted_future_payment` — a monetary type carrying a unit count and no price.

## 9.3 Price observations

`price_observation` on the Leg that produced it: `value`, `currency`, `unit`, `basis`, `period`. Three in the pilot, all from `F-114`'s auction ($55.33 / $55.76 / $73.82 per credit). Kept on the Legs rather than as free-floating market data, so D6's separation of mechanism-wide observations from bottom-up Legs is not breached.

---

# Part 10 — Negative findings

The system must preserve evidence-backed negative findings **even where no qualifying payment Leg exists**.

```
negative_findings:
  - finding_type: no_nature_payment_found | vehicle_never_established
                | instrument_never_issued | no_payer_found
    subject:
    what_was_checked:
    result:
    [structural_blocker:]
    [payer_state_equivalent:]   # where the finding is a payer finding
    verification: {protocol, sources, as_of}
    uncertainty:
    evidence:
```

Two rules:

1. **Source silence is never a negative finding.** `F-122` has no evidenced transaction and records **no** negative finding, because nothing was checked under a protocol. Converting that silence would manufacture the Payment Gap the research exists to measure (G4).
2. **No synthetic Legs representing absence.** The rejected candidate `F-118` has **zero Legs**, deliberately: creating prospective Legs for a structure that was never established would put a non-existent payment into any aggregate over prospective Legs.

## Rejected candidates (B10)

Rejected candidates live in a `rejected_candidates:` block, not in `objects:`. They carry the rejection rule, the basis, the date, the B2 assessment at rejection, and any negative findings. They are excluded from every Object count and every Explorer view, and they remain traceable.

`F-118` is the case. It also carries the pilot's only evidence-backed `no payer found`, which bears directly on H1 and on G8's Summer 2027 objective — which is precisely why B10 retention has analytical value and is not mere bookkeeping.

---

# Part 11 — Evidence

Unchanged from v1 and it held.

```
evidence:
  - source_ref: S1..Sn | record_level
    linkage:    explicit | record_level_only | derived | absent
    statement:  explicit_fact | analyst_interpretation | derived_classification
    confidence: high | medium | low
    note:       legacy uncertainty qualifier, verbatim
```

Pilot: 159 pointers — `record_level_only` 130 (82%), `explicit` 23, `absent` 6. `explicit_fact` 114, `derived_classification` 25, `analyst_interpretation` 20. Confidence high 53, medium 80, low 26.

`record_level_only` caps confidence at `medium`. Confidence is never raised because a classification seems obvious. Legacy `confidence` is a record-level scalar (10 corpus records are simultaneously `low` and `verified`) and is not carried forward as an observation-level value.

Every Object carries an explicit `unresolved` list — 58 named items across the pilot. Empty fields are ambiguous; a named unresolved item is not.

---

# Part 12 — Validation rules

Implemented in `database/schema/v1_pilot_validation.py`. **0 violations** against the pilot.

| Rule | Statement |
|---|---|
| R1 | `qualification: qualifies` cannot coexist with a B2 condition that is `not_met` or `unresolved`; the verdict must equal the derivation |
| R2 | `b2_1` must be consistent with `object_class` (met → vehicle/mechanism; not_met → neither; unresolved → unresolved) |
| R3 | a `terms` relationship carries `payer_state: not_applicable` and no payer identity; a `none` relationship carries no payer |
| R4 | **no Object uid may appear as a Leg endpoint** |
| R5 | `none`, `unknown`, `not_applicable`, `unresolved` remain distinct; every controlled field stays inside its vocabulary |
| R6 | a conventional (B4) engine may be `none` or `terms`, **never `existence`** — conventional revenue does not become Nature revenue because the Object qualifies |
| R7 | legacy `anchor`, `quadrant`, `mismatch`, `nature_thesis`, `market_role`, `enabler_ref`, `scope` may not appear outside `legacy_snapshot` |
| S1–S5 | structural: Leg completeness and Object association; entity refs resolve; ids unique and cross-references resolve; Amounts and Quantities not interchanged; rejected candidates carry a rule, a basis and no Legs |

Two rules were **corrected during the pilot**, and both corrections are substantive:

- **R6** initially forbade any non-`none` value on a conventional engine. That would have made `F-134` invalid, where Nature genuinely affects the financial terms of a conventional revenue relationship (C3 `terms`, C4's own coupon example). The rule now forbids only `existence`, which is what B4/B5/B8 actually protect.
- **R7** initially flagged every occurrence of the *word* `confidence` and `status`. Those are legitimate canonical field names that collide with legacy field names. R7 is about legacy classification governing canonical classification, not about name collisions.

**Not yet a validation rule, and it should be:** nothing prevents the qualification block and the Leg block from contradicting each other. `F-108` codes `b2_2: unresolved` and its revenue Leg `nature_relationship: unclear` by discipline, not by enforcement.

---

# Part 13 — What this candidate still does not do

- No JSON Schema, Pydantic, types, cardinality or null semantics. Data Model work, after the red team.
- No canonical Entity register beyond the pilot's 43 named entities. No entity deduplication, no aliasing, no entity-level history.
- No events/observations layer. Track-change-not-state needs one; 12 records cannot design it.
- No amount aggregation, analytical views or denominators. F7/F11 govern that layer.
- No Anchor Matrix derivation. Legacy fields are lineage only and no derivation rule exists (PB-10.c).
- No Product UX labels as canonical fields.

# Part 14 — Open questions this candidate cannot settle

1. **Are `market_role: operator` records Objects?** `F-97` is blocked on it, and 23 of 134 corpus records carry that value. Coding rule CM-01 proposes an answer and marks it unresolved.
2. **Is `F-114`'s programme a Mechanism, or are the qualifying Objects the three winning developers?** Evidentiary and A4-directional. The representational problem is gone; this one is not.
3. **Does a dedicated Nature mandate constitute a B7 allocation without evidence of what is financed?** `F-134`.
4. **`payment_object` is single-valued** where `F-121` names biodiversity and carbon. A list may be required.
5. **`payer_benefit` has no value for a tax deduction or a reputational return** — French mécénat. E9's working vocabulary may be incomplete for philanthropic payers.
6. **Ex-post Payer resolution in risk-transfer structures.** `F-10`: the Payer at inception and the Payer after an outcome failure differ. E12 requires a time basis but says nothing about representation.
7. **Where does `class_identified` end and "asserted by an interested party" begin?** `F-108`'s beneficiary class is named by the sponsor and the record itself calls the contracts thin. `class_confidence` is a stopgap.
8. **Materiality language.** `F-37`'s legacy record calls timber the "floor" and carbon the upside. That is an evidenced ordering statement and it is not a quantity. It currently sits in free text.
