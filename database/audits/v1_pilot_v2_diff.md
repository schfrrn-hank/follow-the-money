# Pilot v2 — Diff, Coverage and Freeze Recommendation

**Artefact type:** iteration report
**Status:** FINDINGS — NON-CANONICAL. Evidence for a Data Model decision.
**Compares:** Pilot v2 (this commit) against Pilot v1 (commit `b7516e6`)
**Same 12 legacy records. No record added.**
**Product HQ gate:** PASS WITH TECHNICAL ITERATION. Full-corpus migration NOT authorised.
**Produced:** 2026-08-25, branch `data/v1-minimum-model`

## Denominator statement — binding on every number below

All counts have a denominator of **12 legacy records / 12 canonical Objects / 1 rejected candidate**, or a stated sub-denominator. The 12 were selected for maximum model stress, not representativeness.

**No qualified-Vehicle count for the 134-record corpus may be published, inferred or extrapolated from this document.** Nothing here is a statement about Nature Finance (Constitution F1, F7.1–F7.3).

---

# 1. Every model change

## 1.1 The architectural correction — cause of most of the rest

Pilot v1 used the **Object** as a Leg endpoint. Under C2/D1 a Leg is an **Entity → Entity** relationship *associated with* an Object. v2 introduces an Entity layer: 43 named entities, and every one of 48 Legs carries `from_entity`, `to_entity` and `object_uid`. Validation rule R4 forbids an Object uid appearing as an endpoint.

Consequences, each verified against the pilot data:

| Change | Effect |
|---|---|
| Entity registry (43 entities; only entities named in evidence) | Named counterparties survive migration instead of dissolving into classes |
| `vehicle_entity` / `operating_entity` on the Object | The legal counterparty is distinguishable from the analytical Object |
| `entity_observations` block | Company-level facts (venture rounds) sit on the Entity, not on the Object |
| `third_party_leg` flag | A Leg between two third parties is normal, not an exception |
| `intermediary` on a Leg | An arranger is representable without becoming a principal (E2) |

## 1.2 Function vocabulary: four → six

Added `capital_deployment` (5 Legs) and `contractual_term` (2 Legs). No other function was added; these were the only representational needs the pilot demonstrated.

`capital_deployment` gave a home to three facts that v1 could not represent as relationships: `F-10`'s $36m mobilised to the developer (an orphan amount), `F-108`'s Great Yellow investment (the Object's only realised economic event), `F-121`'s ≥70% allocation to project holders. Deployment Legs carry `payer_state: not_applicable`.

`contractual_term` represents a Nature-related contractual term that is not itself a payment, as B2 permits: `F-128#carlshead`'s 30-year Conservation Covenant and `F-121`'s Obligation Réelle Environnementale. Both carry `binds: nature_outcome`.

## 1.3 Return / revenue: one field → three concepts

`derives_from` is **withdrawn**. Replaced by:

- **A. `economic_engine`** on Legs → `economic_engines` on the Object (what supports the economics)
- **B. `investor_return_form`** on `capital_return` Legs (what the investor receives)
- **C. `attribution`** per investor-return form (what the evidence permits saying about A → B)

`return_source_traceable` is **demoted** from a proposed public Product field to an internal QA concept. It does not appear on the Object.

`instrument_form` added on Legs, carrying the mechanics of the cash where they differ from its source.

## 1.4 Vocabulary changes

| Field | v1 | v2 |
|---|---|---|
| revenue classification | `revenue_source_class` (9 values incl. `other_evidenced`) | `economic_engine`, 7 values exercised by evidence |
| — | `public_payment` rejected | **`public_funding` admitted** (reversal, see §1.5) |
| — | `philanthropic_funding` rejected | **admitted** (reversal, see §1.5) |
| — | `habitat_mitigation_payment` rejected | **rejection upheld** |
| — | `mixed` rejected as authored value | **upheld** |
| — | `asset_appreciation`, `fee_revenue` in vocabulary | **removed** — not exercised by any pilot record |
| investor return | `return_source_class` (7 values) | `investor_return_form`, 5 values exercised; `interest`, `dividend`, `exit_proceeds` removed as unexercised |
| capital type | `other_evidenced` used 4× for LP interests | **`fund_commitment`** added |
| return expectation | `market / concessional / none / unclear` | `unclear` → `unresolved` (standardisation) |
| capital formation | 7 states | **`partially_raised_no_close`** added (`F-108`) |
| market relationship | 5 v1 types | retyped to the five Product HQ types; `contextual_only` → `contextual_enabling_only` |
| amounts | F8 types only | **`projected_revenue`, `expected_financing`, `expected_deployment`** added at Data Model level — no Constitution change |
| quantities | none — unit counts sat inside monetary types | **8 `quantity_type` values**, never carrying a currency |
| prices | none | `price_observation` on the Leg that produced it |
| negative findings | none | `negative_findings` block with `what_was_checked / result / verification / uncertainty` |
| rejected candidates | none — held as Objects with `object_class: neither` | **`rejected_candidates:` block** under B10 |
| Leg attributes | invented mid-pilot for B8 | formalised in the model |

## 1.5 Two reversals of v1 recommendations, with reasons

**`public_funding` and `philanthropic_funding` are now engines.** v1 argued both belong on the capital side and excluded them from the revenue vocabulary. The consequence was visible in the data: `F-121` — an Object whose entire purpose is a Nature payment — carried an empty revenue list, and v1 recorded that as model pressure. The **engine** concept asks what supports the economics, which is broader than where investor return comes from, and non-return funding plainly supports economics. v1's concern is met by a rule rather than by exclusion (coding manual CM-34): *the engine is chosen by the object of the payment, except for non-return funding, where the funding itself is the engine.* So `F-114`'s Petrobras purchase remains `carbon_payment` with a public payer, not `public_funding`.

**Two rejections are upheld unchanged:** `habitat_mitigation_payment` (redundant with driver + mechanism relationship; a separate engine would make voluntary and compliance biodiversity payments incomparable, which is the comparison RQ2/RQ3 require) and `mixed` as an authored value (derived from more than one engine; three pilot Objects have two).

## 1.6 Validation rules — new in v2

Seven rules plus five structural checks, implemented in `database/schema/v1_pilot_validation.py`. **0 violations.**

Two rules were corrected during the pilot, and both corrections are substantive:

- **R6** initially forbade any non-`none` value on a conventional engine. That would have made `F-134` invalid, where Nature genuinely affects the financial terms of a conventional revenue relationship (C3 `terms`; C4's own coupon example). The rule now forbids only `existence`, which is what B4/B5/B8 actually protect.
- **R7** initially flagged every occurrence of the words `confidence` and `status`, which are legitimate canonical field names colliding with legacy field names. R7 is about legacy classification governing canonical classification, not about name collisions.

---

# 2. Every pilot-record classification changed

| Record | v1 | v2 | Why |
|---|---|---|---|
| `F-118` | Object, `does_not_qualify`, `object_class: neither` | **Rejected candidate** (out of `objects:`) | B10, per the settled ruling that rejected candidates need not remain canonical Objects |
| `F-128` | one Object, `qualifies`, `object_class: unresolved` | **two Objects**: `F-128#carlshead` (`qualifies`, `vehicle`) and `F-128#TPUT` (`unresolved`, `vehicle`) | D2 applied; object_class inconsistency corrected |
| `F-108` | `b2_3: unresolved` | **`b2_3: met`** | Settled ecosystem-services reading. Qualification stays `unresolved`; the block moves to B2.2, which is the honest location — the question is whether any contract exists, not whether water outcomes can qualify |
| `F-116` | `b2_3: met`, confidence **low** | `b2_3: met`, confidence **medium** | Same settled reading; the evidentiary test is now stated explicitly |
| `F-04` | 3 `capital_in` Legs (one class Leg holding four names) | **6 `capital_in` Legs** with named entities and null amounts | CM-13: naming an evidenced counterparty is not manufacturing granularity |
| `F-114` | 2 Legs, one class endpoint | **4 Legs**, three to named winners each with its own clearing price | Entity refactor + CM-13 |
| `F-97`, `F-122`, `F-134`, `F-10`, `F-37`, `F-121` | — | qualification unchanged | |

**Qualification outcome, v1 → v2:**

| Outcome | v1 (12 Objects) | v2 (12 Objects + 1 rejected) |
|---|---:|---:|
| Qualified **Vehicle** | 4 | **5** |
| Qualified **Mechanism** | 0 | **0** |
| Qualified Object, class unresolved | 1 | 0 |
| Non-qualifying (as Object) | 1 | 0 |
| Rejected candidate (outside Object space) | 0 | **1** |
| Unresolved | 6 | **7** |

The rise from 4 to 5 qualified Vehicles is **not** a change of judgement about the market. It is `F-128`'s object_class being resolved from `unresolved` to `vehicle`. The rise from 6 to 7 unresolved is the newly encoded `F-128#TPUT`.

---

# 3. Coder errors corrected

Distinct from model defects: these were mistakes in applying the v1 model, not failures of the model.

| # | Error | Scope | Correction |
|---:|---|---|---|
| 1 | `object_class: unresolved` alongside `b2_1: met` | `F-128` | → `vehicle`, with basis. Now prevented by validation R2 |
| 2 | `return_expectation: market` inferred from vehicle type | **7 Legs** across `F-134`, `F-37`, `F-97`, `F-128`, `F-108`, `F-116`, `F-122` | All → `unresolved`. **`market` now appears zero times in the pilot** |
| 3 | `closure: open` inferred from absence of closure evidence | **8 Objects** | All → `unresolved`. One `open` survives (`F-10`) on a documented maturity date |
| 4 | `operation: fully_deployed` while the note said deployment was not stated | `F-10` | → `unresolved` |
| 5 | `investor_accessibility: never_open` inferred | `F-10` | → `unresolved` |
| 6 | Four named investors collapsed into one class Leg | `F-04` | → four Legs with named entities, null amounts |
| 7 | ORE filed under `nature_market_relationships` with an admission that this was wrong | `F-121` | → `contractual_term` Leg |
| 8 | B2.2 and B2.3 conflated; a research gap reported as a methodological question | `F-108` | B2.3 `met`, block moved to B2.2 |
| 9 | Unit counts stored in monetary amount types | `F-37`, `F-97`, `F-114` | → `quantity` / `quantities`, no currency |
| 10 | Company venture rounds encoded as Object `capital_in` | `F-122` | → `entity_observations` |

Two derived lifecycle values were **kept** because they rest on instrument mechanics rather than on silence, now with their basis explicit: `F-37` `closed_to_new_investors` (documented final close of a closed-end fund) and `F-108` `open_to_new_investors` (evidenced fundraising with no close).

---

# 4. Model defects resolved

All nine v1 defects, plus two of the three smaller ones.

| v1 defect | Status | How |
|---|---|---|
| 1. No `interest_or_coupon` on the revenue side | **Resolved** | Engine (source) separated from `instrument_form` (mechanics). No new revenue category; no attribution of borrower economics to the Object (D3) |
| 2. No Leg function for payments out | **Resolved** | `capital_deployment`, 5 Legs |
| 3. Mechanism Legs run between third parties | **Resolved — and the v1 diagnosis was wrong** | An artefact of using Objects as endpoints. `F-114` now carries four Entity→Entity Legs, three of them third-party, with no special case |
| 4. Company capital vs Vehicle capital | **Resolved** | `entity_observations`. `F-122`'s $11m + €4.75m are structurally outside Object capital aggregates |
| 5. `binding_instrument` single-valued; no outcome-binding concept | **Resolved** | `contractual_term` Legs carry `binds: nature_outcome`. `binding_instrument` remains single-valued and now correctly binds one payment |
| 6. No slot for an evidenced `payer_state: none` with no Legs | **Resolved** | `negative_findings` with a verification block, on the rejected candidate |
| 7. Two existence facts, one field | **Resolved** | Company existence is an Entity fact; Object existence is the Object's. `scope_of_state` available where a state is narrower |
| 8. F8 has no type for three evidenced amount kinds | **Resolved at Data Model level** | `projected_revenue`, `expected_financing`, `expected_deployment` + a separate Quantity layer. **No Constitution change proposed**; F8's semantic principle is preserved |
| 9. No slot for an observed transaction price | **Resolved** | `price_observation` on the Leg that produced it, keeping D6's separation intact |
| 10. No `capital_type` for a fund commitment | **Resolved** | `fund_commitment` |
| 11. Leg-level `attributes[]` invented mid-pilot for B8 | **Resolved** | Formalised in the model |

---

# 5. Model defects remaining

| # | Defect | Records | Severity |
|---:|---|---|---|
| 1 | **`payment_object` is single-valued** where a record names two objects | `F-121` (biodiversity and carbon) | low — a list is a mechanical change |
| 2 | **`payer_benefit` has no value for a tax deduction or a reputational return** | `F-121` (French mécénat) | medium — E9's working vocabulary may be incomplete for philanthropic payers, which bears on H3 |
| 3 | **No validation rule prevents the qualification block and the Leg block contradicting each other** | `F-108` holds by discipline, not enforcement | medium — enforce before migration |
| 4 | **`class_identified` has no rule separating an evidenced class from one asserted by an interested party** | `F-108` (`class_confidence: low` as a stopgap) | medium |
| 5 | **Materiality language has no representation** | `F-37` — the legacy record calls timber the "floor" and carbon the upside. An evidenced ordering statement, not a quantity, currently in free text | low–medium; it is real evidence about mixed economics |
| 6 | **No events / observations layer** | corpus-wide | out of pilot scope; "track change, not merely state" needs one |

Four defects; two housekeeping items. Against nine structural defects at v1, of which four were architectural.

**Model pressure entries fell from 33 to 14** across the same 12 records.

---

# 6. Evidence gaps remaining

Unchanged by v2, because they are properties of the corpus rather than of the model.

| Gap | Measure |
|---|---|
| Observation-level provenance does not exist | **130 of 159 evidence pointers are `record_level_only`** (82%); 23 `explicit`; 6 `absent` |
| Realised Nature payments received | **0 of 9 `existence` `revenue_in` Legs are `realised`** — 7 contracted, 2 prospective. `continuing` never used |
| Return expectation | 14 of 17 `capital_in` Legs `unresolved`; exactly **one evidenced `concessional`** in the pilot (`F-114`, from loan terms) |
| Capital Provider | 4 of 17 `capital_in` Legs `unknown`; `F-37` closed $1.24bn with no named investor |
| Payment Driver | 7 of 14 substantive payer blocks `unknown` — sources record what is bought, not why |
| Conditionality | 23 of 48 Legs `unresolved` |
| Amounts | 4 amount slots carry `value: null`; 58 named unresolved items across the pilot |

**One thing v2 can now show that v1 could not:** two **realised** Nature-related capital deployments (`F-10-L4`, `F-108-L5`). The corpus records money going *out* to Nature activity more reliably than money coming *in* from Nature payments. That asymmetry was invisible in v1 because deployment had no representation.

---

# 7. Genuine methodological ambiguities remaining

| # | Question | Blocks | Owner |
|---:|---|---|---|
| 1 | **Are `market_role: operator` records Objects, or only Entities?** B1's Vehicle examples are financing structures; a literal reading would make almost any company a Vehicle. Coding rule CM-01 proposes an answer and does **not** adopt it. | `F-97`, and **23 of 134 corpus records** carry `market_role: operator` | Methodology / Product |
| 2 | **Is a procurement auction plus offtake package a Mechanism, or are the qualifying Objects the winning suppliers?** A4 points at the suppliers; the record documents the programme. Now purely evidentiary — the representation works either way. | `F-114`; **zero qualified Mechanisms in the pilot** | Methodology |
| 3 | **Does a dedicated Nature mandate constitute a B7 allocation without evidence of what is financed?** | `F-134`; bears on every mandate-labelled fund | Methodology |
| 4 | **Where does `class_identified` end and "asserted by an interested party" begin?** | `F-108` | Database & Schema |
| 5 | **Is `ecosystem_service_payment` genuinely distinct from `biodiversity_payment` under stress?** The separator (service flow to a beneficiary vs a biodiversity state/unit) survived the pilot but was not attacked. | `F-121` was the near-miss | Database & Schema |
| 6 | **Ex-post Payer resolution in risk-transfer and outcome structures.** The Payer at inception and after an outcome failure differ; E12 requires a time basis but says nothing about representation. | `F-10` | Methodology |

**Removed from this list since v1** — settled by Product HQ and applied: ecosystem-service payments can satisfy B2.3; D2 object multiplicity; B10 disposition of rejected candidates. Also removed: the F8 amount question, which v1 escalated as constitutional and v2 resolves as a Data Model matter.

---

# 8. Product questions remaining

Only one is genuinely Product's, and it is new:

**Q. Are operating companies Vehicles?** If yes, ~23 of 134 corpus records stay in the Object space and the Explorer includes developers and operators alongside funds and bonds. If no, they become Entities that appear inside other Objects' Legs, and the corpus loses roughly a sixth of its current rows while gaining coherence. `F-97` — a named 25-year Microsoft offtake with three of four B2 conditions met at high confidence — sits on the wrong side of the line either way it is drawn. This changes what the Explorer contains and should not be settled inside implementation.

Everything else in §7 is Methodology or Database & Schema.

---

# 9. Can P-01 – P-04 now be supported?

| Decision | Supported? | Evidence |
|---|---|---|
| **P-01** Vehicles-first, subject to canonical qualification; Mechanisms explain Vehicle economics unless they independently qualify | **Yes for Vehicles; the Mechanism path is untested, not broken.** | 5 qualified Vehicles of 12 Objects. 0 qualified Mechanisms — but the blocker is now evidentiary (CM-02: is it a rule-system?), not representational. `F-114` encodes cleanly as four Legs. Mechanism relationships to Vehicles are typed on 7 Objects |
| **P-02** Distinguish currently accessible/investable structures from other active, closed/completed and failed/terminated — without encoding UX labels as canonical states | **Yes.** | Five independent lifecycle dimensions, all populated for all 12 Objects; UX buckets derived downstream only. `F-108` is simultaneously raising, deploying and unclosed. `investor_accessibility: not_applicable` on 4 Objects for 4 different reasons. Failed/never-realised lives in `rejected_candidates` with an evidenced negative finding |
| **P-03** "Where does the financial return actually come from?" as a core comparison dimension | **Yes, at the level the evidence permits — and the level is now stateable.** | Engines: 11 of 12 Objects carry ≥1; 3 carry ≥2. Investor return form: 9 of 12 Objects. Attribution across 10 entries: 3 specific engine, 2 multiple-engines-allocation-undisclosed, 1 general vehicle economics, 1 not applicable, 3 unresolved. `F-37` now returns a **complete answer** where v1 returned a failure |
| **P-04** Hank 2×2 is an analytical experiment, not a launch dependency; legacy quadrants must not classify | **Yes, enforced.** | Legacy `anchor`, `quadrant`, `mismatch`, `nature_thesis`, `market_role`, `enabler_ref`, `scope` are confined to `legacy_snapshot` and cannot appear elsewhere. Validation rule R7, 0 violations |

---

# 10. Coverage counts — all denominators stated

**Denominator: 12 canonical Objects, from 12 legacy records, plus 1 rejected candidate. Not extrapolable.**

### Qualification
- Qualified Vehicles: **5 / 12** — `F-10`, `F-116`, `F-37`, `F-128#carlshead`, `F-121`
- Qualified Mechanisms: **0 / 12**
- Non-qualifying candidates: **0** in the Object space; **1** rejected candidate (`F-118`)
- Unresolved: **7 / 12** — `F-134`, `F-04#MSLF2`, `F-97`, `F-128#TPUT`, `F-114`, `F-108`, `F-122`
- B2 condition states (n=12 each): B2.1 met 9 / unresolved 3 · B2.2 met 9 / unresolved 3 · B2.3 met 8 / unresolved 4 · B2.4 met 11 / unresolved 1. **`not_met` appears zero times in the Object space.**

### Legs
48 Legs. Functions: `capital_in` 17, `revenue_in` 15, `capital_return` 8, `capital_deployment` 5, `contractual_term` 2, `risk_cover` 1. Third-party Legs: 5.
Nature Relationship: `none` 25, `existence` 17, `unclear` 4, `terms` 2.
Realisation: `contracted` 17, `prospective` 15, `unresolved` 10, `realised` 6.
Conditionality: `unresolved` 23, `none` 14, `performance` 10, `risk_event` 1.

### Capital Provider coverage
Per `capital_in` Leg (n=17): `identified` 10, `unknown` 4, `class_identified` 3.
Among the **5 qualified Objects**: `F-128#carlshead` has no `capital_in` Leg (capital reaches it through the sibling trust — structurally `not_applicable`, not a gap). Of the remaining 4: `F-116` identified + unknown; `F-10` class; `F-121` class; `F-37` unknown. **No qualified Object has a fully identified investor base.**

### Return-expectation coverage
Per `capital_in` Leg (n=17): `unresolved` 14, `none` 2, `concessional` 1, **`market` 0**.
Among the 5 qualified Objects: evidenced on 2 (`F-121` none, `F-116` none on the cost-share Leg).

### Economic-engine coverage
Objects with ≥1 engine: **11 / 12**. With ≥2: **3 / 12** (`F-37`, `F-116`, `F-128#carlshead`).
Engine distribution: `carbon_payment` 4, `land_resource_production` 3, `ecosystem_service_payment` 2, `biodiversity_payment` 2, `conventional_operating_revenue` 1, `public_funding` 1, `philanthropic_funding` 1.
The one Object without an engine is `F-128#TPUT` — correctly, because the qualifying economics sit at the asset level and D3 forbids inheritance.

### Investor-return-form coverage
Objects with ≥1 entry: **9 / 12**. Forms: `fund_distribution` 5, `coupon` 1, `outcome_linked_payment` 1, `no_financial_return` 1, `unresolved` 2.

### Return-attribution coverage
10 entries: `attributable_to_specific_engine` 3, `unresolved` 3, `attributable_to_multiple_engines_allocation_undisclosed` 2, `supported_by_general_vehicle_economics` 1, `not_applicable` 1.
Among the 5 qualified Objects: 2 multiple-engines-undisclosed, 1 general vehicle economics + 1 unresolved (both on `F-10`), 1 not applicable, and 1 Object (`F-128#carlshead`) with no investor-return entry at all.

### Payer coverage
23 payer blocks on 11 Objects; 14 substantive (excluding 9 `not_applicable`).
`payer_state`: `identified` 7, `class_identified` 4, `unknown` 3, `not_applicable` 9, **`none` 0**, **`self` 0**.
The only `none` in the artefact is on the rejected candidate, evidence-backed.

### Payment Object / Driver / Binding coverage
Sub-denominator: 14 substantive payer blocks.
Payment Object known **13 / 14** · Payer Benefit **10 / 14** · Binding Instrument **10 / 14** · Payment Driver **7 / 14**.
All three of Object + Driver + Binding: **6 blocks across 5 Objects** (`F-116`, `F-37`, `F-97`, `F-128#carlshead`, `F-121`).

### Nature-Market-relationship coverage
9 entries on **7 / 12** Objects.
Types: `unclear` 4, `qualifying_payment_occurs_through_mechanism` 2, `contextual_enabling_only` 2, `mechanism_creates_or_organises_revenue_source` 1.
**Substantive economic dependencies: 3 Objects** (`F-128#carlshead`, `F-37`, `F-97`).
`canonical_status`: `unresolved` 7, `not_a_mechanism` 2, **`is_canonical_mechanism` 0** — the enabler register is outside this repository and `enabler_ref` is not evidence.

### Evidence
159 pointers. Linkage: `record_level_only` 130, `explicit` 23, `absent` 6. Statement: `explicit_fact` 114, `derived_classification` 25, `analyst_interpretation` 20. Confidence: medium 80, high 53, low 26.

### Amounts and Quantities
20 monetary Amounts (4 with `value: null`) · 12 non-monetary Quantities · 3 price observations · 2 entity observations · 2 evidence-backed negative findings.

---

# 11. Is the model ready to freeze?

## Recommendation: **ITERATE AGAIN BEFORE FREEZE**

But a **narrow, cheap iteration** — not another full pilot. The architecture is sound and should not be reopened.

### What is already stable enough to freeze

The Entity → Leg → Object architecture; the four-condition B2 block with derived qualification; the five lifecycle dimensions; the engine / form / attribution triad; the payer block; the evidence model; Amounts-vs-Quantities; negative findings and B10 rejected candidates; the seven validation rules. All of it survived 12 hostile records with 0 violations, and model pressure fell from 33 entries to 14.

### Why freezing now would be premature

**One reason dominates: the Object boundary is not settled.**

`CM-01` — whether `market_role: operator` records are Objects — is unresolved, and **23 of 134 corpus records carry that value**. If operators are not Objects, roughly a sixth of the corpus leaves the Object space and reappears as Entities inside other Objects' Legs. That changes what the Explorer contains, what every count means, and the migration plan. Freezing a Minimum V1 Model whose Object boundary is open would freeze the wrong thing.

Three supporting reasons, none sufficient alone:

- **Zero qualified Mechanisms.** P-01 provides for Mechanisms, and the pilot has never exercised one end to end. The blocker is now evidentiary, which means the right test is a record where a Mechanism plausibly does qualify — none of the current 12 is that record.
- **Four residual model defects**, two of which (the missing qualification↔Leg validation rule; the `class_identified` rule) should be closed before any migration writes data.
- **The ecosystem-service / biodiversity separator was applied but not attacked.** It now decides qualification for a whole family of beneficiary-pays structures.

### What Pilot v3 must contain, and nothing more

1. **Resolve CM-01** with 3–4 additional records chosen specifically as operator cases (`F-12`, `F-94`, `F-69`, `F-83` are the obvious candidates — all `market_role: operator`, all with different capital structures). This is the only reason to add records.
2. **One Mechanism candidate** where qualification plausibly succeeds, to exercise the path end to end.
3. **Close the four residual model defects**: `payment_object` as a list; `payer_benefit` values for philanthropic payers; the qualification↔Leg validation rule; the `class_identified` rule.
4. **Attack the `ecosystem_service_payment` / `biodiversity_payment` separator** deliberately.
5. **Nothing else.** No new functions unless a record demonstrates a need. No vocabulary values that no record exercises.

If those five close cleanly, freeze. On the evidence of v1 → v2 — nine structural defects to four housekeeping ones in a single iteration — that is one round away, not three.

---

# 12. Stop condition observed

No further records migrated. Nothing written to `database/source/` or `database/generated/`. `database/legacy/` untouched. Product Brief and Constitution unmodified. No public outputs updated. **No qualified-Vehicle count for the 134-record corpus is published, inferred or extrapolated anywhere in these artefacts.**
