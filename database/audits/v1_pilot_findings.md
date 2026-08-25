# V1 Minimum Model — Pilot QA Findings

**Artefact type:** pilot QA report
**Status:** FINDINGS — NON-CANONICAL. Evidence for a Data Model decision.
**Pilot:** 12 records, `database/staging/v1_pilot_reencoded.yaml`
**Model tested:** `database/schema/minimum_v1_model_candidate.md`
**Produced:** 2026-08-25, branch `data/v1-minimum-model`

## Denominator statement — read before any number below

Every count in this document has a denominator of **12 records**, or a stated sub-denominator, and describes **those records only**.

The pilot was selected for **maximum model stress, not representativeness** (`v1_pilot_selection.md`). It deliberately over-weights hard cases: four records were chosen because qualification failure or non-resolution was expected. **No proportion in this document may be extended to the 134-record corpus**, and no proportion may be read as a statement about Nature Finance (Constitution F1, F7.1, F7.2, F7.3).

Where a figure could be mistaken for a market finding, it is marked **[NOT A MARKET FINDING]**.

Pilot totals for reference: 12 Objects, 38 Legs, 14 payer blocks, 151 evidence pointers, 33 recorded model-pressure events, 63 named unresolved items.

---

# Section 1 — Qualification (Questions 1–4)

## Q1. How many of the 12 candidates qualify as Vehicles under B1/B2?

**4 of 12** qualify as Vehicles: `F-10`, `F-116`, `F-37`, `F-121`.

**5 of 12** qualify as Objects: the four above plus `F-128`, whose four B2 conditions are all met but whose `object_class` is unresolved (a habitat bank inside a property unit trust — the D2 boundary question, not a qualification question).

The gap between those two numbers is itself the finding: **qualification and object class are separable and were separated**. A single boolean would have forced `F-128` into either "qualifying Vehicle" (asserting a Vehicle that has no capital of its own) or "not qualifying" (discarding a record whose Nature payment relationship is the best-evidenced in the pilot).

## Q2. Distribution by category

| Category | Count (n=12) | Records |
|---|---:|---|
| Qualified **Vehicle** | 4 | `F-10`, `F-116`, `F-37`, `F-121` |
| Qualified **Mechanism** | **0** | — |
| Qualified Object, class unresolved | 1 | `F-128` |
| **Non-qualifying** candidate | 1 | `F-118` |
| **Unresolved** | 6 | `F-134`, `F-04`, `F-97`, `F-114`, `F-108`, `F-122` |

Zero qualified Mechanisms is a structural result, not an evidence gap. The two records that plausibly are Mechanisms (`F-114`, `F-122`) both failed at B2.1 and both broke the model in the same way — see Q17.

Which B2 condition did the work:

| Condition | met | not_met | unresolved |
|---|---:|---:|---:|
| B2.1 identifiable Vehicle or Mechanism | 8 | 1 | 3 |
| B2.2 payment/allocation/term evidenced | 9 | 1 | 2 |
| B2.3 Nature-related object **as such** | 7 | 0 | 5 |
| B2.4 receiving/organising/intermediation side | 10 | 0 | 2 |

**B2.3 never returned `not_met` and returned `unresolved` five times.** The test that decides whether something is Nature Finance at all is the one the legacy evidence is least able to settle. `not_met` requires positive evidence that Nature is not the object of the relationship; the corpus mostly supplies silence, and silence is `unresolved`.

**B2.1 is the second bottleneck** and blocks three records single-handedly. `F-97` has three conditions met at high confidence and is unresolved solely because the record never establishes whether an ARR developer backed by a private-equity sponsor is a Vehicle with its own capital or an operating company outside the Object space.

## Q3. Which qualification decisions are robust from existing evidence?

**Robust — 4 of 12.**

| Record | Decision | Why robust |
|---|---|---|
| `F-37` | qualifies | Final close, two named and dated offtake counterparties, explicit carbon object. All four conditions met at high confidence. |
| `F-128` | qualifies | Statutory duty, named site, covenant, stated unit inventory. Two independent trade sources with matching figures. |
| `F-118` | does_not_qualify | Positive evidence of non-issuance from a named trade source, with a stated structural reason and a date. This is the pilot's only F12-compliant negative finding. |
| `F-121` | qualifies | Object, instrument and payment purpose are stated consistently; the qualification does not depend on any amount. |

**Robust with a stated dependency — 1.** `F-10` qualifies, but the qualification rests on reading the CRU relationship as the object of the variable coupon. That reading is secure; what is *not* secure is who pays (Q13).

**Not robust — 7.** `F-116` is nominally `qualifies` but rests on a B2.3 held at low confidence plus a D4 cross-level reading; the other six are `unresolved`.

## Q4. Which require source re-read or new research?

**8 of 12**, and the two categories are different:

**Source re-read would probably settle it (4):** `F-134` (does any loan finance a Nature activity as such, or is the biodiversity link only the interest rate?), `F-97` (does Chestnut Carbon have its own capital?), `F-108` (does any nature-as-a-service contract exist, with whom, for what?), `F-04` (does GCF FP263 carry a designated Nature allocation?).

**New research or a methodological decision is required (4):** `F-114` (is an auction-plus-offtake programme a Mechanism? — methodological), `F-122` (has any unit ever transacted? — research; and is a platform building its own rulebook a Mechanism? — methodological), `F-116` (does a payment for a regulating-service outcome satisfy B2.3? — methodological, and it also governs `F-108`).

`F-116` and `F-108` are blocked on the same unanswered constitutional question from two different directions. That question is Q19.1 below.

---

# Section 2 — Lifecycle (Question 5)

## Q5. Can lifecycle and current investor accessibility be represented independently?

**Yes, and the pilot shows they must be.** Five independent dimensions were encoded for all 12 records with no forced choices.

| Record | existence | capital_formation | operation | accessibility |
|---|---|---|---|---|
| `F-134` | established | commitments_evidenced | unresolved | unresolved |
| `F-04` | established | first_close | unresolved | unresolved |
| `F-10` | established | not_applicable | fully_deployed | never_open |
| `F-116` | **unresolved** | target_only | unresolved | unresolved |
| `F-37` | established | final_close | deploying | closed_to_new_investors |
| `F-97` | established | unresolved | deploying | unresolved |
| `F-128` | established | not_applicable | deploying | **not_applicable** |
| `F-114` | established | not_applicable | unresolved | not_applicable |
| `F-121` | established | target_only | no_deployment_evidenced | **not_applicable** |
| `F-108` | established | commitments_evidenced | **deploying** | **open_to_new_investors** |
| `F-118` | **never_established** | not_applicable | not_applicable | never_open |
| `F-122` | established (company) | not_applicable | deploying (platform) | not_applicable |

Four results:

1. **`F-108` is the demonstration case.** Raising, deploying and unclosed simultaneously. Any single lifecycle enum discards two of the three facts. P-02's four UX buckets cannot be canonical states.
2. **Accessibility is `not_applicable` on 4 of 12.** `F-121` (mécénat fund, no investors), `F-114` (no investor side), `F-128` (accessibility belongs to the trust, not the habitat bank), `F-122` (nothing investable exists). A Vehicles-first Explorer that treats accessibility as a binary would show all four as "not currently investable", which is true of `F-121` in a completely different sense than it is of `F-118`.
3. **`F-116` shows B2.1 `met` alongside `existence: unresolved`** — the structure is identifiable but not evidenced as constituted. That is only expressible because qualification and lifecycle are separate blocks.
4. **`F-122` needed two existence facts** (the company exists; the proposed asset class does not) and the model has one field. Recorded as model pressure MP-122-b.

**Leg realisation stayed independent of Object lifecycle, as required.** Across 38 Legs: `contracted` 11, `prospective` 12, `realised` 6, `unresolved` 9. `F-10` is fully deployed and its Nature payment leg is prospective; `F-37` is closed to new investors and its Nature payments are contracted, not realised.

---

# Section 3 — Capital and return (Questions 6–7, 12)

Sub-denominator for Q6–Q7: the **5 qualified Objects** (`F-10`, `F-116`, `F-37`, `F-121`, `F-128`).

## Q6. For how many qualified Objects can Capital Provider be established?

| Establishment level | Count (n=5) | Records |
|---|---:|---|
| `identified` | 2 | `F-128` (the unit trust), `F-116` (USDA Forest Service, on the non-return cost-share Leg) |
| `class_identified` | 2 | `F-10` (institutional bond investors), `F-121` (corporate mécénat contributors) |
| `unknown` | 2 | `F-37` (institutional investors, unnamed), `F-116` (investor side) |

`F-116` appears twice because it has two `capital_in` Legs with different establishment levels — which is the point of putting Capital Provider on Legs rather than on the Object. **No qualified Object in the pilot has a fully identified investor base.** `F-37` closed $1.24bn and the record names not one investor.

Across all 12: 16 `capital_in` Legs, of which 9 `identified`, 4 `class_identified`, 3 `unknown`. The identified majority is misleading on its own — 4 of the 9 are not investors in a Nature structure at all (`F-122`'s two venture rounds into an operating company, `F-114`'s BNDES loan to third-party developers, `F-116`'s public cost-share).

## Q7. For how many can return expectation be established?

| Basis (n=5 qualified) | Count | Records |
|---|---:|---|
| Evidenced from terms or instrument | 2 | `F-121` (`none`, mécénat), `F-116` (`none`, public cost-share) |
| Derived from vehicle type, not stated | 2 | `F-37` (`market`), `F-128` (`market`) |
| `unclear` | 1 | `F-10` |

Across all 12, the pilot found **exactly one Leg where concessionality is evidenced rather than assumed**: `F-114`'s BNDES loan at ~1 % p.a., 25 years, 5-year grace. That is the only `return_expectation: concessional` in the pilot, and it comes from loan terms, not from the lender being a development bank.

Set against the legacy corpus, where 54 of 134 records carry `capital: blended`, this is the sharpest capital-side result: **in the pilot, `blended` could not be derived even once.** `F-04` carries `capital: blended`, has three evidenced `capital_in` Legs, and all three return expectations are `unclear` — so blendedness in the constitutional sense (E6: concessional capital analytically distinct from market capital) is not established by the record that asserts it. **[NOT A MARKET FINDING]** — it is a finding about the legacy field.

## Q12. For how many is no financial return expected?

**1 of 12** — `F-121`, derived from every `capital_in` Leg carrying `return_expectation: none`.

`F-118` is `not_applicable` (no capital relationship ever existed) and `F-116` has one non-return Leg (the public cost-share) inside an otherwise return-seeking structure — which is why "no financial return expected" belongs at Leg level and is derived at Object level, not asserted.

---

# Section 4 — Return and revenue source (Questions 8–11)

## Q8. For how many can at least one return/revenue source be established?

**10 of 12** have at least one `revenue_in` Leg with a `revenue_source_class`. The two without are `F-121` (its qualifying economics arrive as non-return capital, not as revenue) and `F-118` (zero Legs).

Of the 5 qualified: **4 of 5** — `F-121` again being the exception.

Revenue source classes used across 13 `revenue_in` Legs:

| Class | Legs |
|---|---:|
| `carbon_payment` | 5 |
| `land_resource_production_revenue` | 3 |
| `ecosystem_service_payment` | 2 |
| `biodiversity_payment` | 2 |
| `other_evidenced` | 1 (a model gap — see Q17) |

## Q9. For how many can the relationship between investor return and underlying revenue actually be established?

**This is the Product's headline question and it is where the pilot is most negative.**

8 `capital_return` Legs exist, on 7 records. `derives_from` resolves on **4 of 8**:

| Resolves | Record | Why |
|---|---|---|
| ✔ | `F-134` | single revenue source |
| ✔ | `F-04` | single revenue source |
| ✔ | `F-116` | the source states directly that investor return comes from beneficiary repayments |
| ✔ | `F-108` | single revenue source (prospective) |
| ✘ | `F-10` (×2) | issuer credit vs project economics; the variable coupon's own nature is unresolved |
| ✘ | `F-37` | **timber + two carbon offtakes + probable asset appreciation; no evidence of proportions** |
| ✘ | `F-97` | no capital-side evidence at all |

Among the **5 qualified Objects**: `capital_return` Legs exist on 3, and `derives_from` resolves on **1 of 5** (`F-116`).

The pattern is exact and it is the single most important finding in this report:

> **`derives_from` resolves only where there is one revenue source. It fails in every mixed structure.**

That is precisely inverted relative to product value. A single-source vehicle is the case where the user does not need the answer. `F-37` — timber floor plus two named carbon offtakes — is the case the Product exists for, and it is the case where the corpus cannot answer.

## Q10. For how many can a Nature-related revenue source be established?

**7 of 12** have at least one `existence` Leg: `F-10`, `F-116`, `F-37`, `F-97`, `F-128`, `F-114`, `F-121`.
Among the 5 qualified: **5 of 5**.

9 `existence` Legs in total. Their realisation state:

| Realisation | Legs |
|---|---:|
| `contracted` | 5 |
| `prospective` | 2 |
| `unresolved` | 2 |
| **`realised`** | **0** |
| **`continuing`** | **0** |

**Not one realised Nature payment in the pilot. Not one.** **[NOT A MARKET FINDING]** — with n=12 and a selection designed for stress, this says nothing about the market. What it says about the *system* is severe: the corpus records contracts and announcements, and does not record whether money arrived. E11 and G3 require `operating` (at least one realised payment) and `continuing` (payments across two periods) to be distinguishable, and the pilot could not evidence either state once. Whatever the Explorer eventually shows about payment realisation, this corpus in its current state cannot populate it.

## Q11. For how many are conventional / non-Nature revenues part of the economics?

**3 of 12** carry a `revenue_in` Leg with `nature_relationship: none`: `F-04` (agricultural/forestry output), `F-37` (timber floor), `F-128` (tenancy and agricultural revenue).
Among the 5 qualified: **2 of 5** (`F-37`, `F-128`).

Two related results:

- **B4/B5 held.** In `F-37` and `F-128`, conventional revenue sits inside a qualifying Object and remains `none`. `derived.mixed_economics: true` is produced by counting distinct revenue classes, not asserted.
- **B8 held, and this was the sharpest test.** `F-97` carries FSC Verified Impact for Biodiversity Conservation and a ~30 % market premium claim. The model produces `has_biodiversity_revenue: false`, `payment_object: carbon_outcome`, and no biodiversity Leg. The verification is recorded as a Leg **attribute**. Had the model returned "biodiversity revenue: yes", that error would have propagated directly into a published finding about who buys biodiversity — which is hypothesis H3.

---

# Section 5 — Payer and payment (Questions 13–14)

## Q13. For how many can Payer state be coded constitutionally?

**10 of 12** carry at least one payer block; 14 blocks in total. The 2 without: `F-04` (no `existence` or `terms` Leg) and `F-118` (no Legs at all).

| `payer_state` | Blocks (n=14) |
|---|---:|
| `identified` | 5 |
| `class_identified` | 4 |
| `unknown` | 3 |
| `not_applicable` | 2 |
| `none` | **0 on Legs** (1 recorded outside the Leg structure — see below) |
| `self` | **0** |

Three constitutional results:

1. **C4 held cleanly.** Both `terms` Legs (`F-134`) coded `payer_state: not_applicable` with nothing else. The rule is mechanical and did not require judgement.
2. **Silence never became `none`.** Three blocks are `unknown` where the source is silent. The pilot's only defensible `none` is `F-118`, where a named trade source affirmatively confirms no payer was found — and it had **nowhere to live**, because the payer block sits on `existence` Legs and `F-118` has none. Recorded as a proposed `negative_findings[]` extension (MP-118-a). Without that extension, the pilot's single best-evidenced negative payer finding is unrepresentable, which is exactly the failure mode the Payment Gap hypothesis cannot afford.
3. **`self` was never used, and `F-10` is why.** The legacy record says the outcome payer is "structurally IBRD", which reads like `self` (E4). But the pilot could not determine whether the variable coupon is a pass-through of CRU sale proceeds (making the CRU buyer the Payer under the E2 stopping rule) or an issuer-borne outcome payment (making it `terms` with `not_applicable`, and `self` a description of a different relationship). Coding `self` would have manufactured the answer. Coded `unknown` and flagged.

The E2 stopping rule was applied explicitly in three records and recorded as a field: `F-128` stops at the obligated developer, `F-114` stops at Petrobras, `F-116` stops at the utility. It caused no difficulty.

## Q14. For how many can Payment Object / Driver / Binding be supported?

Sub-denominator: the **12 payer blocks on `existence` or `unclear` Legs** (excluding the 2 `not_applicable` blocks).

| Element | Established | Unknown |
|---|---:|---:|
| Payment Object | 11 | 1 |
| Payment Driver | 7 | 5 |
| Payer Benefit | 8 | 4 |
| Binding Instrument | 8 | 4 |
| **All of Object + Driver + Binding** | **6 blocks, 5 Objects** | — |

The five Objects with a complete payment characterisation: `F-116`, `F-37`, `F-97`, `F-128`, `F-121`.

**Payment Object is the easy one; Payment Driver is the hard one.** Object is established 11 times because the corpus is good at recording *what* is bought. Driver fails 5 times because it requires knowing *why* an actor pays, which press releases do not say. `F-114` is the clearest case: a state oil company buying restoration credits could be acting under obligation, under a mandate to spend, or discretionarily, and inferring `obligation` from the legacy `anchor: sovereign` would reimport exactly the conflation the model is meant to remove.

**E9's separation of Driver and Benefit worked.** `F-128` codes `obligation` + `permission` — E9's own worked example, reproduced from evidence.

**Binding Instrument is the field most in need of work.** Two failures:

- `F-128` has three binding instruments at three levels: the statutory duty creating the obligation to buy, a 30-year Conservation Covenant on the land, and a (non-existent) sale contract binding a specific payment. `binding_instrument` is a single value on a Leg. The covenant — the thing that actually keeps the habitat in place for 30 years — went into a note.
- `F-121`'s Obligation Réelle Environnementale binds the **outcome**, not the payment. It is the most product-relevant fact in that record ("what keeps them paying" has a cousin: "what keeps it in place after they stop"), and the model had no slot. Recorded as a proposed `durability_instruments[]` extension (MP-121-a).

---

# Section 6 — Nature Markets (Question 15)

## Q15. For how many is a Nature-Market relationship evidenced?

**7 of 12** carry at least one entry; 9 entries in total. But the relationship **type** is where the result is:

| `relationship_type` | Entries | Records |
|---|---:|---|
| `qualifying_payment_organised_through_mechanism` | 2 | `F-37`, `F-97` |
| `revenue_source_depends_on_mechanism` | 1 | `F-128` |
| `contextual_only` | 2 | `F-97` (FSC), `F-122` (IAS 38) |
| `unclear` | 4 | `F-04`, `F-10`, `F-114`, `F-122` |

**Only 3 of 12 records carry an evidenced economic dependency on a Nature Market.** The other four entries are either contextual or unclear.

`canonical_status` is `unresolved` on 7 of 9 entries and `not_a_mechanism` on 2. **Zero entries could be confirmed as canonical Mechanisms** — because the enabler register is outside this repository and `enabler_ref` alone is not evidence of Mechanism status.

The distinction between the two substantive types held and is worth keeping:

- `F-128` — **depends on**: without the Environment Act duty there is no buyer for an off-site biodiversity unit. Remove the mechanism, the revenue disappears.
- `F-37` and `F-97` — **organised through**: the Microsoft and Meta offtakes are bilateral contracts that would exist without the VCM; the mechanism issues, verifies and retires the credits. Remove the mechanism and the payment needs a different plumbing, not a different buyer.

**No synthetic Leg was created from a market label.** `F-04`'s `enabler_ref: VCM` — on a record with no carbon revenue, credit, offtake or methodology anywhere in it — was recorded as `relationship_type: unclear` with `affected_legs: []` and an explicit note that the relationship is asserted by the field and by nothing else. An automated migration would have created a carbon-market dependency there.

---

# Section 7 — Where the model broke (Questions 16–19)

33 model-pressure events were recorded across 12 records. They separate into three kinds.

## Q16. Where did the candidate model create pressure to infer beyond evidence?

**Six places. In each case the pressure was resisted and recorded rather than resolved.**

1. **`nature_relationship` is mandatory on every Leg.** `F-10`'s variable coupon is `existence` or `terms` depending on an unevidenced structural fact, and the two readings produce opposite Payer answers. Coded `unclear`. A model that made this field required-and-non-nullable would have forced the analyst to invent the answer to the central Payer question.
2. **`return_expectation` invites inference from organisation type.** The rule ("never infer from organisation type") held, but only by deliberate effort: `F-04`'s DFI and junior-tranche investors all read as concessional and none is evidenced as such. Four Legs coded `unclear` that a careless coder would have coded `concessional`.
3. **`payment_driver` invites inference from the legacy `anchor`.** `F-114`'s `anchor: sovereign` maps intuitively to `obligation`. Coded `unknown`.
4. **Coding a Leg can silently decide qualification.** `F-108`'s B2.3 is `unresolved`, and coding its revenue Leg `nature_relationship: existence` would have decided it through the back door. Coded `unclear`. **Nothing in the model prevents these two blocks from contradicting each other** — that is a validation requirement for the Data Model.
5. **`payer_state: class_identified` has a soft edge.** `F-108`'s class (water utilities, corporates) is *named* by the sponsor while the record itself says the contracts are thinly evidenced. Retained as `class_identified` at low confidence, but the boundary between "class evidenced" and "class asserted" needs a rule.
6. **Derived accessibility.** `closed_to_new_investors` for `F-37` and `open_to_new_investors` for `F-108` are inferences from close status, not statements in the record. Both are marked `derived_classification`. If the Explorer's primary filter is accessibility, it will be built on inference for a large share of the corpus.

## Q17. Which fields failed because the model was wrong?

**Nine. These are model defects, not evidence gaps — more evidence would not fix them.**

| # | Defect | Records | Proposed remedy |
|---:|---|---|---|
| 1 | **No `interest_or_coupon` on the revenue side.** A credit fund's own revenue is interest from borrowers; classifying it as `commercial_operating_revenue` would attribute borrower economics to the Object (D3). | `F-134` | Make `interest_or_coupon` available on both `revenue_in` and `capital_return`. |
| 2 | **No Leg function for payments out of the Object.** `F-108`'s only realised economic event is its Great Yellow investment; `F-121`'s and `F-116`'s qualifying economics arguably continue past the Object boundary. | `F-108`, `F-121`, `F-116` | Decide whether deployment is in scope; if yes, add a function; if no, add an observations block. |
| 3 | **A Mechanism's Legs run between third parties.** Every Leg in `F-114` runs between two entities neither of which is the Object — which is what a Mechanism is (B1). The Leg block assumes the Object is on one end. | `F-114`, `F-122` | Structural. Either Mechanisms get a different relationship model, or `object_attribution` becomes canonical. |
| 4 | **No distinction between capital into an operating company and capital into a Nature structure.** `F-122`'s $11m + €4.75m are venture rounds for a software company. | `F-122`, and by extension every `market_role: operator` record | Canonical. This one silently inflates capital aggregates in a Vehicles-first Explorer. |
| 5 | **`binding_instrument` is single-valued** where three instruments bind at three levels, and has no concept of an instrument that binds the **outcome** rather than the payment. | `F-128`, `F-121` | `durability_instruments[]`; possibly a list-valued binding. |
| 6 | **No slot for a well-evidenced `payer_state: none` when there are no Legs.** | `F-118` | `negative_findings[]`. |
| 7 | **One `existence` field for two things that exist to different degrees** (the company; the proposed asset class). | `F-122` | `scope_of_state` on lifecycle dimensions. |
| 8 | **F8's amount ontology has no type for three evidenced amount kinds**: an expected deployment scale (`F-116`), a revenue projection (`F-128`), a contracted volume with no price (`F-37`, `F-97`, `F-114`). | 5 records | Extend F8 — this is a **methodological** change, since F8 is constitutional. |
| 9 | **No slot for an observed transaction price.** `F-114` carries three clearing prices — the only observed prices in the pilot — and D6 (mechanism-wide observations) does not cover them. | `F-114` | New observation type. |

Two smaller ones: no `capital_type` value for a fund commitment / LP interest (`F-134`, `F-97`, `F-116`, `F-108` all used `other_evidenced`); `payment_object` is single-valued where `F-121` names biodiversity **and** carbon.

**One model feature was missing and had to be invented mid-pilot:** a Leg-level `attributes[]` block, without which B8 cases cannot be recorded structurally at all (`F-97`). B8 was added to the Constitution in v1.2 precisely to stop certification premiums becoming Nature payments; a model with no attribute slot forces that reasoning back into prose, which is how the legacy corpus lost it.

## Q18. Which fields failed because legacy evidence was insufficient?

**These are research gaps. The model held; the corpus is thin.**

| Field | Failure rate | Detail |
|---|---|---|
| Evidence linkage | **123 of 151 pointers `record_level_only`** (81 %); 25 `explicit`; 3 `absent` | The corpus has record-level sources only. Observation-level provenance does not exist and cannot be reconstructed from the input. |
| Leg realisation | 9 of 38 Legs `unresolved`; **0 of 9 `existence` Legs realised** | Contracts are recorded; payments are not. |
| Conditionality (C7) | 15 of 38 `unresolved` | Where terms are described (`F-10`, `F-134`, `F-114`) it codes cleanly; where they are not, nothing. |
| Capital Provider | 3 of 16 `capital_in` Legs `unknown`, 4 `class_identified` | Including `F-37`, a $1.24bn close with no named investor. |
| Return expectation | 5 of 16 `unclear`; **1 evidenced `concessional` in the whole pilot** | 8 `market` values, of which 5 are `derived_classification` from vehicle type rather than stated. |
| Payment Driver | 5 of 12 blocks `unknown` | Sources record what is bought, not why. |
| Amounts | 3 amount slots carry `value: null`; 5 records name a missing amount in `unresolved` | Purchase prices, seed sizes, offtake prices, deployment sizes — routinely unpublished. |

Confidence distribution across the 151 pointers: high 51, medium 73, low 27. The medium band dominates because `record_level_only` linkage caps confidence at medium under the evidence rule. **That cap is doing real work** and should survive into the canonical model.

## Q19. Which methodological questions remain genuinely unresolved?

**Nine. None of these can be settled by implementation.**

1. **Does a payment for a regulating-service outcome satisfy B2.3?** Water security, avoided wildfire loss, catchment resilience. A2 admits abiotic phenomena mediated through an ecosystem, but the *object* of a beneficiary payment is arguably a service to the beneficiary rather than a Nature outcome as such. Blocks `F-116` and `F-108`, and reaches directly into the Product Brief's own beneficiary-linked hypothesis (§4, G7). **Highest-priority unresolved question in the pilot.**
2. **Object multiplicity under D2.** `F-04` (two fund generations), `F-128` (habitat bank inside a trust), `F-116` (facility above an instrument above a project). Splitting is methodologically correct and multiplies the migration; not splitting loses the D2 rule. Needs a decision before any full migration.
3. **Is a platform building its own rulebook a Mechanism?** `F-122`. And if the Object *is* the Mechanism, the market-relationship block describes the Object's relationship to itself.
4. **Is a procurement auction plus offtake package a Mechanism, or are the qualifying Objects the winning suppliers?** `F-114`. A4 points at the suppliers; the record documents the programme.
5. **Does a dedicated Nature mandate constitute a B7 allocation without evidence of what is financed?** `F-134`, and by extension every mandate-labelled fund.
6. **B10 disposition: is a non-qualifying candidate an Object with `object_class: neither`, or does it leave the Object space for a rejected-candidate register?** `F-118` shows the analytical value of retaining it; the Constitution requires retention with the rule and evidence supporting rejection, but not where.
7. **Ex-post Payer resolution in risk-transfer and outcome structures.** `F-10`: if the outcome fails, who bore the cost, and is that the same Payer as at inception? E12 requires a time basis but says nothing about representation. (This is the small open item already logged against the Data Model.)
8. **Should `ecosystem_service_payment` survive as a category distinct from `biodiversity_payment`?** The pilot's proposed separator — a service flow to an identifiable beneficiary versus a biodiversity state, unit or credit — survived `F-116`, `F-128` and `F-108`, but `F-121` names biodiversity *and* carbon as "ecosystem services" and would have gone either way.
9. **Extension of F8's amount ontology** (defect 8 in Q17) is a constitutional change and needs versioning, not a schema patch.

**Two proposed rejections that the pilot supports and that Database & Schema should confirm or overturn:**

- **`habitat_mitigation_payment` should not exist as a revenue-source category.** `F-128` is fully described by `biodiversity_payment` + `payment_driver: obligation` + `revenue_source_depends_on_mechanism`. A separate category would encode the regulated character three times and make voluntary and compliance biodiversity payments incomparable — the exact comparison RQ2 and RQ3 need.
- **`public_payment` should not exist as a revenue-source category.** `F-114` is a `carbon_payment` bought by a state-owned enterprise. Making "public" a revenue class would put an identical credit sold to a corporate in a different category and make RQ3 untestable. Public is a Payer attribute.
- **`mixed` should not exist as an authored value.** `F-37` derives `mixed_economics: true` from two revenue classes. Legacy `nature_thesis: mixed` sits on 29 of 134 corpus records and is unfalsifiable. Derive it; never author it.

---

# Section 8 — Verdict (Questions 20–21)

## Q20. Does the pilot support a useful Vehicles-first Explorer?

**Qualified yes, with three conditions.**

**What works.** The Object → Leg → Entity architecture carried all twelve records without a structural failure. Every constitutional distinction the pilot was asked to preserve survived: `existence`/`terms`/`none`/`unclear`; `unknown`/`none`/`not_applicable`/`unresolved`; prospective/contracted/realised; capital provider ≠ Payer; conditionality's three states; B4, B5 and B8 all held under direct pressure. Splitting B2 into four conditions turned "fails qualification" into a diagnosis, and splitting lifecycle into five dimensions is the only reason `F-108`, `F-116`, `F-118` and `F-128` are representable at all.

**What does not work yet.**

1. **Nine model defects (Q17)**, of which four are structural rather than vocabulary: Mechanism Legs between third parties; company capital vs Vehicle capital; outcome-binding instruments; and negative findings on Objects with no Legs. Defect 4 is the dangerous one for a Vehicles-first Explorer specifically, because it silently inflates "capital into Nature Finance".
2. **The corpus is thinner than the model.** 81 % of evidence pointers cannot name their source. Zero realised Nature payments. Five of sixteen capital providers unknown. The Explorer's honest default state for a large share of records will be `unresolved`, and the interface has to make that legible rather than embarrassing.
3. **Two methodological questions (Q19.1, Q19.2) gate the migration**, not the interface. Deciding B2.3 for regulating-service outcomes changes which records qualify; deciding D2 object multiplicity changes how many Objects the corpus contains.

**Condition.** A Vehicles-first Explorer built on this model is useful **if** it presents evidence state as first-class content rather than as missing data. An Explorer that renders `unresolved` as a blank cell will look like a broken directory. One that renders it as "not established — here is what is missing" is doing the product's actual job, which per the Product Brief is to make the evidentiary limits behind every claim visible.

## Q21. Can Product meaningfully answer "Where does the financial return actually come from?" — and at what confidence and granularity?

**Three different answers, at three different confidence levels. They must not be presented as one.**

### (a) What does the Object earn? — **Yes, at good granularity.**

10 of 12 records carry at least one classified revenue source; 4 of 5 qualified Objects do. Multi-source structures decompose correctly: `F-37` yields timber revenue plus two separately-counterpartied carbon offtakes, each with its own realisation state and its own payer. `F-128` yields a biodiversity payment plus tenancy revenue. This is a real improvement over anything the legacy corpus can produce, and it is the answer the Explorer can show today.

**Confidence: medium.** Almost every classification rests on `record_level_only` evidence.

### (b) Where does the *investor's* return come from? — **Mostly no.**

`derives_from` resolves on 4 of 8 `capital_return` Legs, and **1 of 5** qualified Objects. It resolves only where a single revenue source makes the link structural. **It failed on every mixed structure in the pilot**, which is the class of structure the question was asked about.

**Confidence: low, and the failure is not random.** It correlates with the complexity that makes the question worth asking.

### (c) How much of the return comes from Nature? — **No, and F7.7 says it never will.**

There is deliberately no universal Nature-attributable amount. No pilot record supports a Nature share of investor return, and `F-37` — a $1.24bn fund with a timber floor and two named carbon offtakes — carries no evidence of the proportions. Any figure the Explorer displayed here would be manufactured.

### What Product can honestly ship

> **For a documented Vehicle, Follow the Money can show which revenue relationships exist, who pays for each, what each is paid for, what binds it, and whether it is prospective, contracted or realised — and it can state, per Vehicle, whether the link from those revenues to investor return is established or not.**

That last clause is the product. `return_source_traceable` is a boolean the Explorer can display, and the honest distribution across the pilot's qualified Objects is 1 traceable, 2 not, 2 not applicable. Showing that boolean turns the corpus's biggest weakness into the product's most defensible claim — because no competing directory can even ask the question.

**What Product must not ship:** a single per-record "return source" value. The legacy corpus has one (`nature_thesis`, 5 values, 134 records) and the pilot shows it is wrong on the record it matters most for. `F-37` is `nature_thesis: timber_agri_yield` while its own `flow` field documents two carbon offtakes to named buyers.

---

# Section 9 — Recommendation

1. **Do not authorise the full 134-record migration yet.** Two methodological questions (Q19.1, Q19.2) change which records qualify and how many Objects exist. Migrating first means migrating twice.
2. **Settle the nine model defects in Q17** before writing any JSON Schema. Four are structural. One (F8 amount types) is a constitutional change requiring versioning.
3. **Budget for human review, not for a script.** Two of 22 legacy fields migrate deterministically (`v1_legacy_field_disposition.md`), and four require new evidence rather than re-reading.
4. **Keep the four-condition B2 block and the five-dimension lifecycle block.** Both earned their complexity in this pilot; both would have destroyed information as single fields.
5. **Treat `return_source_traceable` as a first-class product field**, not as an internal quality flag.
