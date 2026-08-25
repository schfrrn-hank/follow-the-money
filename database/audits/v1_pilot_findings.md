# V1 Minimum Model — Pilot QA Findings (v2)

**Artefact type:** pilot QA report
**Status:** FINDINGS — NON-CANONICAL. Evidence for a Data Model decision.
**Version:** v2 · supersedes the v1 findings at commit `b7516e6`
**Pilot:** 12 legacy records → 12 canonical Objects + 1 rejected candidate, `database/staging/v1_pilot_reencoded.yaml`
**Model tested:** `database/schema/minimum_v1_model_candidate.md` (v2)
**Changes since v1:** `database/audits/v1_pilot_v2_diff.md`
**Validation:** `database/schema/v1_pilot_validation.py` — 0 violations
**Produced:** 2026-08-25, branch `data/v1-minimum-model`

## Denominator statement — read before any number below

Every figure has a denominator of **12 legacy records / 12 canonical Objects / 1 rejected candidate**, or a stated sub-denominator, and describes those only.

The 12 were selected for **maximum model stress, not representativeness**. Four were chosen because qualification failure was expected. **No proportion may be extended to the 134-record corpus, and no qualified-Vehicle count for that corpus may be published, inferred or extrapolated** (Constitution F1, F7.1–F7.3).

One figure will travel if it is not held down: **zero realised Nature payments received across nine qualifying revenue relationships.** That is a finding about what the corpus records — contracts, not receipts — not about the market. **[NOT A MARKET FINDING]**

Pilot totals: 12 Objects, 43 entities, 48 Legs, 23 payer blocks (14 substantive), 159 evidence pointers, 20 Amounts, 12 Quantities, 3 price observations, 2 entity observations, 2 evidence-backed negative findings, 14 model-pressure entries, 58 named unresolved items.

---

# Section 1 — Qualification (Q1–Q4)

## Q1. How many candidates qualify as Vehicles under B1/B2?

**5 of 12 canonical Objects** qualify as Vehicles: `F-10`, `F-116`, `F-37`, `F-128#carlshead`, `F-121`.

v1 reported 4. The difference is not a change of judgement about the market: `F-128` carried `object_class: unresolved` alongside `b2_1: met` — a combination validation rule R2 now forbids — and resolving it to `vehicle` moved it into the count.

## Q2. Distribution by category

| Category | Count (n=12 Objects) | Records |
|---|---:|---|
| Qualified **Vehicle** | 5 | `F-10`, `F-116`, `F-37`, `F-128#carlshead`, `F-121` |
| Qualified **Mechanism** | **0** | — |
| **Non-qualifying** candidate (in Object space) | 0 | — |
| **Unresolved** | 7 | `F-134`, `F-04#MSLF2`, `F-97`, `F-128#TPUT`, `F-114`, `F-108`, `F-122` |
| *Rejected candidate (outside the Object space, B10)* | *1* | *`F-118`* |

Which B2 condition did the work (n=12 each):

| Condition | met | not_met | unresolved |
|---|---:|---:|---:|
| B2.1 identifiable Vehicle or Mechanism | 9 | 0 | 3 |
| B2.2 payment / allocation / term evidenced | 9 | 0 | 3 |
| B2.3 Nature-related object **as such** | 8 | 0 | 4 |
| B2.4 receiving / organising / intermediation side | 11 | 0 | 1 |

**`not_met` appears zero times in the Object space.** The only `not_met` values in the artefact are on the rejected candidate, where a named source affirmatively establishes non-issuance. This is the discipline working: `not_met` is a finding about the structure and requires positive evidence; silence is `unresolved`.

**B2.3 improved and B2.1 is now the binding constraint.** v1 had B2.3 unresolved five times; v2 has four, because the settled ecosystem-services reading resolved `F-108` and strengthened `F-116`. B2.1 blocks three records on its own, and all three turn on the same unanswered question — see Q19.1.

**Zero qualified Mechanisms, second pilot running.** The reason changed. In v1 it was reported as a representational impossibility; that diagnosis was wrong (Q17). It is now purely evidentiary: `F-114` encodes cleanly as four Entity→Entity Legs and fails B2.1 because repeatability and rule-set are not evidenced.

## Q3. Which qualification decisions are robust from existing evidence?

**Robust — 5 of 13 assessments** (12 Objects + 1 rejected candidate):

| Record | Decision | Why robust |
|---|---|---|
| `F-37` | qualifies | Final close, two named and dated offtake counterparties, explicit carbon object. Four conditions met at high confidence |
| `F-128#carlshead` | qualifies | Statutory duty, named site, 30-year covenant, stated unit inventory. Two independent trade sources with matching figures |
| `F-121` | qualifies | Object, instrument and payment purpose stated consistently; qualification depends on no amount |
| `F-128#TPUT` | unresolved | Robustly unresolved. D3 forbids inheriting the asset's qualifying relationship, and the record evidences nothing at trust level. A generalist property trust must not appear as a Nature Finance Vehicle, and this is what stops it |
| `F-118` | rejected (B10) | Positive evidence of non-issuance from a named trade source with a stated structural reason and a date. The pilot's only F12-compliant negative finding |

**Robust with a stated dependency — 1.** `F-10` qualifies on a secure reading of the CRU relationship. What is not secure is who pays (Q13).

**Not robust — 7.** `F-116` is nominally `qualifies` but rests on a D4 cross-level reading of B2.2; the other six are `unresolved`.

## Q4. Which require source re-read or new research?

**8 of 13**, in two distinct categories:

**A source re-read would probably settle it (4):** `F-134` (does any loan finance a Nature activity as such?), `F-108` (does any nature-as-a-service contract exist, with whom, for what?), `F-04#MSLF2` (does GCF FP263 carry a designated Nature allocation?), `F-128#TPUT` (does the trust carry any portfolio-level Nature allocation?).

**A methodological decision is required (4):** `F-97` and — corpus-wide — every operator record (is an operating company a Vehicle?); `F-114` (is a procurement programme a Mechanism?); `F-122` (is a platform writing its own rulebook a Mechanism?); `F-116` (does the D4 cross-level reading of B2.2 hold, or is it transitive inheritance by another name?).

**Removed from this list since v1:** `F-116` and `F-108` no longer require a methodological decision on ecosystem services. Product HQ settled it and the pilot applied it. The block on `F-108` moved to B2.2, which is a research gap, not a methodology gap — v1 conflated the two.

---

# Section 2 — Lifecycle (Q5)

## Q5. Can lifecycle and current investor accessibility be represented independently?

**Yes, and the pilot proves they must be.** Five independent dimensions, all populated for all 12 Objects, no forced choices.

| Object | existence | capital_formation | operation | closure | accessibility |
|---|---|---|---|---|---|
| `F-134` | established | commitments_evidenced | unresolved | unresolved | unresolved |
| `F-04#MSLF2` | established | first_close | unresolved | unresolved | unresolved |
| `F-10` | established | not_applicable | unresolved | **open** | unresolved |
| `F-116` | **unresolved** | target_only | unresolved | unresolved | unresolved |
| `F-37` | established | final_close | deploying | unresolved | **closed_to_new_investors** |
| `F-97` | established | unresolved | deploying | unresolved | unresolved |
| `F-128#carlshead` | established | not_applicable | deploying | unresolved | **not_applicable** |
| `F-128#TPUT` | established | unresolved | unresolved | unresolved | unresolved |
| `F-114` | established | not_applicable | unresolved | unresolved | not_applicable |
| `F-121` | established | target_only | no_deployment_evidenced | unresolved | not_applicable |
| `F-108` | established | **partially_raised_no_close** | **deploying** | unresolved | **open_to_new_investors** |
| `F-122` | **announced_not_established** | not_applicable | unresolved | unresolved | not_applicable |
| *`F-118` (rejected)* | *never_established* | *n/a* | *n/a* | *unresolved* | *never_open* |

Five results:

1. **`F-108` remains the demonstration case.** Raising, deploying and unclosed at once — and v2 gave it a state that fits (`partially_raised_no_close`) instead of the least-wrong one.
2. **`closure` is now almost entirely `unresolved`, and that is the correct answer.** v1 asserted `open` on eight Objects purely because no closure was documented. Absence of closure evidence is not evidence that a Vehicle is open. One `open` survives — `F-10`, from a documented maturity date in the future.
3. **Accessibility is `not_applicable` on 4 Objects for 4 different reasons**: no investor side (`F-121`, `F-114`), accessibility belongs to the sibling trust (`F-128#carlshead`), nothing investable exists (`F-122`). A binary renders all four identically.
4. **`F-116` shows `b2_1: met` with `existence: unresolved`** — identifiable as a structure, not evidenced as constituted. Only expressible because qualification and lifecycle are separate blocks, and now explicitly permitted by validation R2 plus coding rule CM-07.
5. **`F-122` needs one existence field again.** v1 needed two (company; asset class) and flagged it as a defect. With Entities separated from Objects, the company's existence is an Entity fact and the Object's is this field.

**Leg realisation stayed independent of Object lifecycle.** Across 48 Legs: `contracted` 17, `prospective` 15, `unresolved` 10, `realised` 6. `F-37` is closed to new investors with contracted, not realised, Nature payments.

---

# Section 3 — Capital and return (Q6, Q7, Q12)

## Q6. For how many qualified Objects can Capital Provider be established?

Sub-denominator: **5 qualified Objects**.

| Object | `capital_in` Legs | Provider identity |
|---|---:|---|
| `F-116` | 2 | `unknown` (investors) + `identified` (USDA Forest Service, cost-share) |
| `F-10` | 1 | `class_identified` (institutional bond investors) |
| `F-121` | 1 | `class_identified` (corporate mécénat contributors) |
| `F-37` | 1 | `unknown` |
| `F-128#carlshead` | 0 | **structurally not applicable** — capital reaches it through the sibling trust (D3 forbids inheriting the Leg) |

**No qualified Object has a fully identified investor base.** `F-37` closed $1.24bn and the record names not one investor.

Across all 12 Objects (n=17 `capital_in` Legs): `identified` 10, `unknown` 4, `class_identified` 3. The identified majority is misleading on its own — 4 of the 10 are not investors in a Nature structure (`F-114`'s BNDES lending to third-party developers, `F-116`'s public cost-share, and `F-04`'s DFI participations whose terms are unknown).

## Q7. For how many can return expectation be established?

**This is the largest single correction in Pilot v2.**

Per `capital_in` Leg (n=17): `unresolved` 14 · `none` 2 · `concessional` 1 · **`market` 0**.

v1 asserted `market` on seven Legs, every one inferred from the vehicle being called a fund, a bond, or backed by private equity. Applying the evidence rule — documented terms, a documented return target, or instrument mechanics that establish the return — **not one survived**.

Among the 5 qualified Objects, return expectation is evidenced on 2: `F-121` (`none`, mécénat) and `F-116` (`none` on the public cost-share Leg). Both are evidenced by the instrument, not inferred from the provider.

**Exactly one evidenced `concessional` in the whole pilot**: `F-114`'s BNDES loan at ~1% p.a., 25 years, 5-year grace — established from the terms, not from the lender being a development bank.

Set against the corpus, where 54 of 134 records carry `capital: blended`: **blendedness could not be derived for a single Object**, because it requires more than one evidenced return expectation. `F-04#MSLF2` has six `capital_in` Legs and all six are `unresolved`. **[NOT A MARKET FINDING]** — it is a finding about the legacy field.

## Q12. For how many is no financial return expected?

**1 of 12** — `F-121`, derived from every `capital_in` Leg carrying `return_expectation: none`.

`F-116` has one non-return Leg (the public cost-share) inside an otherwise return-seeking structure, which is why the concept belongs at Leg level and is derived at Object level. The rejected candidate `F-118` is `not_applicable`: no capital relationship ever existed.

---

# Section 4 — Return and revenue (Q8–Q11)

## Q8. For how many can at least one revenue / economic engine be established?

**11 of 12 Objects** carry at least one economic engine. **3 of 12** carry two.

The one without is `F-128#TPUT` — correctly. The qualifying economics sit at the asset level and D3 forbids inheritance. Its emptiness is the finding.

Among the 5 qualified Objects: **5 of 5**.

Engine distribution: `carbon_payment` 4 · `land_resource_production` 3 · `ecosystem_service_payment` 2 · `biodiversity_payment` 2 · `conventional_operating_revenue` 1 · `public_funding` 1 · `philanthropic_funding` 1.

v1 reported 10 of 12 with a revenue source and produced an **empty** list for `F-121`, an Object whose entire purpose is a Nature payment. That was a vocabulary failure, not a data gap; v2 admits `philanthropic_funding` as an engine and fixes it.

## Q9. For how many can the relationship between investor return and underlying economics be established?

**This is where v2 differs most from v1 — not because the corpus improved, but because v1 asked the wrong question.**

v1 required `derives_from`: a link from an investor-return Leg to specific revenue Legs. It resolved for 4 of 8 relationships and **failed on every mixed structure**, which is the class of structure the question exists for.

v2 replaces it with an attribution **state** per investor-return form. Across 10 entries on 9 Objects:

| Attribution state | Entries | Where |
|---|---:|---|
| `attributable_to_specific_engine` | 3 | `F-134`, `F-04#MSLF2`, `F-108` — all single-engine |
| `attributable_to_multiple_engines_allocation_undisclosed` | 2 | `F-37`, `F-116` |
| `supported_by_general_vehicle_economics` | 1 | `F-10` fixed coupon — issuer credit, outside the Object boundary |
| `not_applicable` | 1 | `F-121` — no financial return |
| `unresolved` | 3 | `F-10` variable coupon, `F-97`, `F-128#TPUT` |

**`F-37` is the case that decides whether this reframing is right.** Timber floor plus two named carbon offtakes; investor return is a fund distribution; relative contribution undisclosed. v1 recorded that as the model's central failure. It is not a failure — it is the correct shape of the answer, and F7.7 forbids the percentage that would appear to fill it.

**7 of 10 entries carry a substantive attribution state** (specific engine, multiple engines undisclosed, general vehicle economics, or not applicable). 3 are unresolved, and each for a stated reason: an unevidenced structural fact (`F-10`), no capital-side evidence at all (`F-97`), a trust the record says nothing about (`F-128#TPUT`).

Among the 5 qualified Objects: 4 carry an investor-return entry, of which 3 have a substantive attribution state.

## Q10. For how many can a Nature-related revenue source be established?

**8 of 12 Objects** carry at least one `existence` Leg: `F-10`, `F-116`, `F-37`, `F-97`, `F-128#carlshead`, `F-114`, `F-121`, `F-108`.
Among the 5 qualified: **5 of 5**.

17 `existence` Legs. By function and realisation:

| Function | Legs | Realisation |
|---|---:|---|
| `revenue_in` | 9 | contracted 7, prospective 2, **realised 0** |
| `capital_deployment` | 4 | **realised 2**, prospective 2 |
| `contractual_term` | 2 | contracted 1, prospective 1 |
| `capital_in` (E5 non-return) | 2 | unresolved 2 |

**Still zero realised Nature payments received.** Nine qualifying revenue relationships, not one with an evidenced receipt. `continuing` was never used. **[NOT A MARKET FINDING]**

**But v2 can show something v1 could not:** two **realised** Nature-related capital deployments (`F-10`'s $36m mobilised to the developer; `F-108`'s Great Yellow investment). The corpus records money going *out* to Nature activity more reliably than money coming *in* from Nature payments. That asymmetry was invisible in v1 because deployment had no representation — and it is a real, publishable structural observation about what this research system can and cannot see.

## Q11. For how many are conventional / non-Nature revenues part of the economics?

**3 of 12** carry a `revenue_in` Leg with `nature_relationship: none`: `F-04#MSLF2` (agricultural and forestry output), `F-37` (timber floor), `F-128#carlshead` (tenancy and agricultural revenue). Among the 5 qualified: **2 of 5**.

Two constitutional results held under direct pressure and are now enforced rather than merely observed:

- **B4/B5.** Conventional revenue inside a qualifying Object stays `none`. `mixed_economics` is derived from counting engines, never authored. Validation R6 forbids `existence` on a conventional engine.
- **B8, the sharpest test.** `F-97` carries FSC Verified Impact for Biodiversity Conservation and a ~30% market premium claim. The model returns `has_biodiversity_payment: false`, `payment_object: carbon_outcome`, and no biodiversity Leg; the verification is a Leg **attribute** with its B8 treatment stated. Had the model returned `true`, the error would have propagated straight into a published finding about who buys biodiversity — hypothesis H3.

---

# Section 5 — Payer and payment (Q13, Q14)

## Q13. For how many can Payer state be coded constitutionally?

**11 of 12 Objects** carry at least one payer block; 23 blocks, of which 14 substantive (9 are `not_applicable`).

| `payer_state` | Blocks (n=23) |
|---|---:|
| `not_applicable` | 9 |
| `identified` | 7 |
| `class_identified` | 4 |
| `unknown` | 3 |
| `none` | **0** |
| `self` | **0** |

Four constitutional results:

1. **C4 held mechanically.** Both `terms` Legs carry `payer_state: not_applicable` and no payer identity. Validation R3 enforces it; the rule required no judgement.
2. **The `not_applicable` count rose from 2 to 9, and the reasons are now distinguishable.** Two are C4 (`terms`); five are deployment Legs (a use of capital is not a Nature payment borne by an upstream actor); two are `contractual_term` Legs (a term carries no payment). Three different reasons for one value, each recorded on the Leg.
3. **Silence never became `none`.** Three blocks are `unknown` where sources are silent. The only `none` in the artefact is on the rejected candidate `F-118`, where a named source affirmatively establishes that no payer was found — and in v2 it has a home (`negative_findings` with a verification protocol) rather than being unrepresentable.
4. **`self` still unused, and `F-10` still explains why.** Whether the variable coupon is a pass-through (Payer = the CRU buyer under E2) or issuer-borne (`terms` + `not_applicable`, with `self` describing a different relationship) is not evidenced. Coding it would manufacture the answer to the central Payer question.

The E2 stopping rule is recorded as a field wherever it does visible work: `F-128#carlshead` stops at the obligated developer, `F-114` at Petrobras, `F-116` at the utility.

## Q14. For how many can Payment Object / Driver / Binding be supported?

Sub-denominator: **14 substantive payer blocks**.

| Element | Established | Unknown |
|---|---:|---:|
| Payment Object | 13 | 1 |
| Payer Benefit | 10 | 4 |
| Binding Instrument | 10 | 4 |
| Payment Driver | **7** | **7** |
| **All of Object + Driver + Binding** | **6 blocks, 5 Objects** | — |

The five Objects with a complete payment characterisation: `F-116`, `F-37`, `F-97`, `F-128#carlshead`, `F-121`.

**Payment Object is easy; Payment Driver is hard.** Sources record what is bought far more often than why. `F-114` is the discipline case: a state-owned enterprise buying restoration credits could be acting under obligation, under a mandate to spend, or discretionarily. Inferring `obligation` from legacy `anchor: sovereign` would reimport exactly the conflation this model exists to remove. Coded `unknown` on all three of its offtake Legs.

**E9's separation of Driver and Benefit held.** `F-128#carlshead` codes `obligation` + `permission` — E9's own worked example, reproduced from evidence.

**Binding Instrument is fixed.** v1 reported it as the field most in need of work, because two durability instruments — `F-128`'s 30-year Conservation Covenant and `F-121`'s ORE — bind an *outcome* rather than a payment and had to live in notes. v2 gives them `contractual_term` Legs with `binds: nature_outcome`. `binding_instrument` remains single-valued and now correctly binds one payment.

---

# Section 6 — Nature Markets (Q15)

## Q15. For how many is a Nature-Market relationship evidenced?

**7 of 12 Objects**, 9 entries.

| `relationship_type` | Entries | Where |
|---|---:|---|
| `unclear` | 4 | `F-04#MSLF2`, `F-10`, `F-114`, `F-122` |
| `qualifying_payment_occurs_through_mechanism` | 2 | `F-37`, `F-97` |
| `contextual_enabling_only` | 2 | `F-97` (FSC), `F-122` (IAS 38) |
| `mechanism_creates_or_organises_revenue_source` | 1 | `F-128#carlshead` |

**Only 3 of 12 Objects carry an evidenced economic dependency on a Nature Market.** The rest are contextual or unclear.

`canonical_status`: `unresolved` 7, `not_a_mechanism` 2, **`is_canonical_mechanism` 0** — the enabler register is outside this repository and `enabler_ref` alone is not evidence of Mechanism status. Only 2 of 134 corpus records use the `E-nn` key at all.

The two substantive types stayed distinct under pressure:

- **creates / organises** — `F-128#carlshead`: remove the Environment Act duty and the revenue disappears.
- **occurs through** — `F-37`, `F-97`: the offtakes are bilateral contracts that would exist without the VCM; the mechanism issues, verifies and retires the credits. Remove it and the payment needs different plumbing, not a different buyer.

**No synthetic Leg was created from a market label.** `F-04#MSLF2`'s legacy `enabler_ref: VCM` — on a record with no carbon revenue, credit, offtake or methodology anywhere in it — is `unclear` with `affected_legs: []`. Even `contextual_enabling_only` would overstate it.

---

# Section 7 — Where the model broke (Q16–Q19)

**14 model-pressure entries in v2, down from 33 in v1**, across the same 12 records.

## Q16. Where did the candidate model create pressure to infer beyond evidence?

**Four places, down from six. Every one was resisted and recorded.**

1. **`nature_relationship` is mandatory on every Leg.** `F-10`'s variable coupon is `existence` or `terms` depending on an unevidenced structural fact, and the two readings produce opposite Payer answers. Coded `unclear`.
2. **Coding a Leg can silently decide qualification.** `F-108`'s B2.2 is unresolved, and coding its revenue Leg `existence` would decide it through the back door. Coded `unclear`. **Nothing in the model prevents the two blocks contradicting each other** — this is a validation rule that has not been written (Q17.3).
3. **`payer_state: class_identified` has a soft edge.** `F-108`'s class is named by the sponsor while the record itself calls the contracts thin. Retained at `class_confidence: low`; the rule is proposed (CM-14) and not adopted.
4. **Derived accessibility.** `F-37` `closed_to_new_investors` and `F-108` `open_to_new_investors` are inferences. Both were kept because they rest on instrument mechanics rather than silence, and both now carry an explicit derivation basis.

**Two v1 pressures are gone**, because the rule changed rather than the discipline: `return_expectation` no longer invites inference from organisation or vehicle type (it now requires documented terms, and `market` fell to zero), and `payment_driver` no longer invites inference from legacy `anchor` (validation R7 keeps legacy fields out of the canonical space entirely).

## Q17. Which fields failed because the model was wrong?

**Four remain, down from nine. None is architectural.**

| # | Defect | Records | Severity |
|---:|---|---|---|
| 1 | `payment_object` is single-valued where a record names two | `F-121` (biodiversity and carbon) | low |
| 2 | `payer_benefit` has no value for a tax deduction or a reputational return | `F-121` (French mécénat) | medium — bears on H3, where philanthropic payers matter |
| 3 | No validation rule prevents the qualification block and the Leg block contradicting each other | `F-108` holds by discipline | medium — enforce before migration |
| 4 | No rule separating an evidenced `class_identified` from one asserted by an interested party | `F-108` | medium |

Plus two out-of-scope items: no events/observations layer (needed for track-change-not-state), and no representation for materiality language (`F-37`'s legacy record calls timber the "floor" and carbon the upside — an evidenced ordering statement, not a quantity, currently in free text).

**All nine v1 defects are resolved**, and one v1 diagnosis was simply wrong:

> **v1 claimed a Mechanism's Legs run between third parties and that the Leg block therefore had a structural defect. It did not.** The defect was using the Object as a Leg endpoint. With Entity endpoints and an Object association, `F-114` carries four Legs, three of them between two third parties, with no exception at all.

Three further v1 defects dissolved architecturally rather than being patched: company-capital-versus-Vehicle-capital (now an `entity_observations` block, so `F-122`'s $11m venture round is structurally outside Object capital aggregates), two-existence-facts-one-field, and the operator/Vehicle confusion (now visible as an Entity-versus-Object question, which is what it always was). The remaining five were closed by adding two Leg functions, three amount types, a Quantity layer, a price observation and a negative-findings block. Details in `v1_pilot_v2_diff.md` §4.

## Q18. Which fields failed because legacy evidence was insufficient?

**Unchanged by v2. These are properties of the corpus.**

| Field | Failure rate |
|---|---|
| Evidence linkage | **130 of 159 pointers `record_level_only`** (82%); 23 `explicit`; 6 `absent` |
| Realised Nature payments received | **0 of 9 `existence` `revenue_in` Legs** |
| Return expectation | 14 of 17 `capital_in` Legs `unresolved`; **one** evidenced `concessional` |
| Conditionality (C7) | 23 of 48 Legs `unresolved` |
| Payment Driver | 7 of 14 substantive blocks `unknown` |
| Capital Provider | 4 of 17 `capital_in` Legs `unknown` |
| Amounts | 4 slots carry `value: null`; 58 named unresolved items |

Confidence across 159 pointers: medium 80, high 53, low 26. The medium band dominates because `record_level_only` linkage caps confidence at medium. **That cap is doing real work and should survive into the canonical model.**

## Q19. Which methodological questions remain genuinely unresolved?

**Six, down from nine.**

1. **Are `market_role: operator` records Objects, or only Entities?** B1's Vehicle examples are financing structures; a literal reading makes almost any company a Vehicle. Coding rule CM-01 proposes an answer and does not adopt it. `F-97` has three of four conditions met at high confidence and is blocked on this alone. **23 of 134 corpus records carry `market_role: operator`.** Highest priority.
2. **Is a procurement auction plus offtake package a Mechanism, or are the qualifying Objects the winning suppliers?** `F-114`. A4 points at the suppliers; the record documents the programme. Now purely evidentiary.
3. **Is a platform writing its own rulebook a Mechanism?** `F-122`.
4. **Does a dedicated Nature mandate constitute a B7 allocation without evidence of what is financed?** `F-134`.
5. **Where does `class_identified` end and "asserted by an interested party" begin?** `F-108`.
6. **Ex-post Payer resolution in risk-transfer and outcome structures.** `F-10`. E12 requires a time basis but says nothing about representation.

**Settled since v1 and applied, not carried forward:** ecosystem-service payments can satisfy B2.3 (the coding question is evidentiary and now has a stated form — CM-58); D2 object multiplicity (applied: `F-128` split, `F-04` sibling declared); B10 disposition of rejected candidates (applied: `F-118` moved out of the Object space). The F8 amount question, which v1 escalated as constitutional, is resolved as a Data Model matter with no Constitution change.

**Two vocabulary rejections upheld, two reversed:**

- Upheld: `habitat_mitigation_payment` (redundant with driver + mechanism relationship) and `mixed` as an authored value (derived).
- Reversed: `public_funding` and `philanthropic_funding` are now economic engines. v1 excluded them and produced an empty revenue list for `F-121`. The engine concept asks what supports the economics, which is broader than where investor return comes from; the v1 concern is met by a rule (CM-34) rather than by exclusion.

---

# Section 8 — Verdict (Q20, Q21)

## Q20. Does the pilot support a useful Vehicles-first Explorer?

**Yes, with one open boundary question.**

**What works.** The corrected Entity → Leg → Object architecture carried all 12 records and the rejected candidate with **0 validation violations**. Every constitutional distinction the pilot was asked to preserve survived: `existence` / `terms` / `none` / `unclear`; `unknown` / `none` / `not_applicable` / `unresolved`; prospective / contracted / realised; capital provider ≠ Payer; C7's three conditionality states; B4, B5 and B8 under direct pressure. The four-condition B2 block turned "fails qualification" into a diagnosis. The five lifecycle dimensions are the only reason `F-108`, `F-116`, `F-122` and `F-128` are representable at all.

**What is open.** One thing, and it is a boundary rather than a bug: whether operating companies are Objects. If they are not, roughly a sixth of the corpus leaves the Object space and reappears as Entities inside other Objects' Legs. That changes what the Explorer contains and what every count means.

**The condition from v1 still stands.** An Explorer built on this model is useful **if it presents evidence state as first-class content rather than as missing data.** With `closure` almost entirely `unresolved` and `return_expectation` never `market`, an interface that renders `unresolved` as a blank cell will look like a broken directory. One that renders it as "not established — here is what is missing" is doing the product's actual job.

## Q21. Can Product answer "Where does the financial return actually come from?" — and at what confidence and granularity?

**Yes — as three separate answers, which must not be presented as one.**

### (a) What does the Object earn? — **Yes, at good granularity.**
11 of 12 Objects carry at least one economic engine; 3 carry two; 5 of 5 qualified Objects do. Multi-source structures decompose correctly, each engine with its own payer, binding instrument and realisation state. **Confidence: medium** — almost every classification rests on `record_level_only` evidence.

### (b) How do investors receive return, and out of what? — **Yes, as a state rather than an allocation.**
9 of 12 Objects carry an investor-return form. 7 of 10 attribution entries carry a substantive state. **The valid answer for a mixed vehicle is `multiple engines, allocation undisclosed`** — that is a complete answer, not a gap. **Confidence: medium**, and the failure modes are named per entry.

### (c) How much of the return comes from Nature? — **No, and F7.7 says it never will.**
There is deliberately no universal Nature-attributable amount. No pilot record supports a Nature share of investor return. Any figure the Explorer displayed here would be manufactured.

### What Product can honestly ship

> **For a documented Vehicle, show which economic engines exist, who pays for each, what each is paid for, what binds it, and whether it is prospective, contracted or realised — and state, per Vehicle, what the evidence permits saying about how those engines support investor return.**

`F-37` is the reference output: *engines timber + carbon; investor return fund distribution; relative contribution undisclosed.*

**What must not ship:** a single per-record "return source" value. The legacy corpus has one (`nature_thesis`) and it is wrong on the record it matters most for — `F-37` is tagged `timber_agri_yield` while its own flow field documents two carbon offtakes to named buyers.

**Withdrawn since v1:** `return_source_traceable` as a public Product field. It is an internal data-quality and coverage concept only.

---

# Section 9 — Recommendation

**ITERATE AGAIN BEFORE FREEZE** — a narrow iteration, not another full pilot. Full reasoning and the scope of Pilot v3 are in `v1_pilot_v2_diff.md` §11.

1. **Resolve CM-01** (are operator records Objects?) with 3–4 operator records — `F-12`, `F-94`, `F-69`, `F-83` are the obvious candidates, all `market_role: operator` with different capital structures. This is the only reason to add records.
2. **Test one Mechanism candidate where qualification plausibly succeeds.** The path has never been exercised end to end.
3. **Close the four residual model defects** in Q17.
4. **Attack the `ecosystem_service_payment` / `biodiversity_payment` separator** deliberately.
5. **Nothing else.** No new functions unless a record demonstrates the need; no vocabulary values no record exercises.
6. **Do not authorise the full 134-record migration**, and publish no corpus-level qualified-Vehicle count, until the model is frozen.
