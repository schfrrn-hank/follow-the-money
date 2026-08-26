# V1 Minimum Model — Pilot QA Findings (v3, pre-freeze)

**Artefact type:** pilot QA report
**Status:** FINDINGS — NON-CANONICAL
**Version:** v3 · supersedes the v2 findings (`f3a46ea`) and v1 (`b7516e6`)
**Pilot:** 16 legacy records → 12 canonical Objects + 4 rejected/entity-only outcomes
**Model:** `database/schema/minimum_v1_model_candidate.md` (v3) · **Coding rules:** `v1_coding_manual_candidate.md` (v3)
**Change narrative and red-team closure:** `database/audits/v1_pilot_v3_diff.md`
**Validation:** the pilot validator, now `database/schema/v1_migration_gate.py` — **0 violations of implemented validation rules**
**Produced:** 2026-08-25, branch `data/v1-minimum-model`

> **Historical artefact.** This is a dated record of Pilot v3, kept as evidence and not revised. Product HQ accepted it on 2026-08-26 and froze the model. The documents it cites have since been promoted and renamed: `minimum_v1_model_candidate.md` → `schema/MINIMUM_V1_MODEL_v1.0.md`, `v1_coding_manual_candidate.md` → `schema/V1_CODING_MANUAL_v1.0.md`, `v1_pilot_validation.py` → `schema/v1_migration_gate.py`. Current specifications are those files, `governance/PRODUCT_DECISIONS.md` (P-06…P-09) and `database/migrations/`.

## Denominator statement

Three denominators, never merged: **(a) 12 original pilot legacy records · (b) 4 Pilot v3 additions · (c) 12 canonical Objects** (10 from (a), 2 from (b)), plus 4 rejected/entity-only outcomes.

The pilot was selected for maximum model stress, not representativeness. **No qualified-Vehicle count for the 134-record corpus may be inferred, extrapolated or published.** Nothing here is a statement about Nature Finance (F1, F7.1–F7.3).

Two figures that will travel if they are not held down, both **[NOT A MARKET FINDING]**:

- **Zero realised qualifying Nature payments received** across 7 `existence` revenue relationships, and **zero Objects in the constitutional state `operating`**. That is a finding about what the corpus records — contracts, not receipts.
- **`return_expectation: market` appears zero times** across 15 capital relationships. That is a finding about what the corpus evidences, not about how these vehicles are priced.

Pilot totals: 12 Objects, 51 entities, 44 Legs, 20 payer blocks (12 substantive), 176 evidence pointers, 21 Amounts, 9 Quantities, 3 price observations, 1 designated allocation, 2 evidence-backed negative findings, 48 named unresolved items.

---

# 1. Qualification

## Q1. How many qualify as Vehicles under B1/B2?

**4 of 12 Objects**: `F-10`, `F-37`, `F-128`, `F-121` — all from the original 12 legacy records. **0 of the 4 Pilot v3 additions qualify.**

v2 reported 5. The difference is not a market judgement: `F-116` fell to `unresolved` under the D4 re-audit, and the `F-128` split was merged into one Object.

## Q2. Distribution

| Category | n=12 Objects | Records |
|---|---:|---|
| Qualified **Vehicle** | 4 | `F-10`, `F-37`, `F-128`, `F-121` |
| Qualified **Mechanism** | **0** | — |
| Non-qualifying in the Object space | 0 | — |
| Unresolved | 8 | `F-134`, `F-04#MSLF2`, `F-116`, `F-114`, `F-108`, `F-122`, `F-82#fund-i`, `F-07` |

Outside the Object space: 1 rejected candidate (`F-118`) and **3 entity-only operator outcomes** (`F-97`, `F-72`, `F-94`) under P-05.

B2 states (n=12 each): B2.1 met 9 / unresolved 3 · B2.2 met 7 / unresolved 5 · B2.3 met 5 / unresolved 7 · B2.4 met 11 / unresolved 1. **`not_met` appears zero times in the Object space** — the only `not_met` values sit on rejected candidates, where a rule or a named source affirmatively establishes them.

**B2.2 is now the binding constraint**, not B2.3. That is the v3 discipline working: B2.3 can no longer be `met` above an unresolved B2.2 (rule R2b), so the block sits where the honest problem is — *is there an evidenced relationship at all* — rather than one condition further down.

**Zero qualified Mechanisms, third pilot running.** The Mechanism path was tested end to end on `F-07` and needed **no architectural change**. The blocker is structural to the corpus: mechanisms were deliberately moved out of this register into `enabler_markets_register` (`F-64` → `E-03`, 2026-06-15), which is not in this repository.

## Q3. Which decisions are robust?

**Robust — 5 of 16 dispositions**, and the confidence language is corrected:

| Record | Disposition | Confidence |
|---|---|---|
| `F-37` | qualifies | four conditions met at **medium** — v2 said "high", which the evidence did not support (see §4) |
| `F-128` | qualifies | four conditions met at **medium**, on two independent trade sources plus a statutory duty |
| `F-121` | qualifies | met at medium; qualification depends on no amount |
| `F-118` | rejected (B10) | the pilot's only evidence-backed negative finding, `explicit` linkage, high confidence |
| `F-94` | entity-only (P-05) | the cleanest operator case: rich revenue evidence, zero financing structure |

**Robust with a stated dependency — 1.** `F-10` qualifies on a secure reading of the CRU relationship. Who pays remains unresolved and is now time-indexed (§5).

**Not robust — 10.** Including the two `unresolved` v3 additions.

## Q4. What would resolve the rest?

**Source re-read (5):** `F-134` (does any loan finance a Nature activity as such?), `F-108` (does any nature-as-a-service contract exist?), `F-04#MSLF2` (does GCF FP263 carry a designated Nature allocation?), `F-116` (does the facility hold any agreement of its own?), `F-82#fund-i` (does Fund I hold the leases and receive the credit revenue?).

**Methodological decision (3):** `F-114` (is a procurement programme a Mechanism?), `F-122` (is a platform's own rulebook a Mechanism?), `F-128` (does a qualifying designated allocation pull a generalist vehicle into the corpus?).

**New evidence entirely (1):** `F-07` — the record has no external source at all.

---

# 2. Lifecycle

## Q5. Can lifecycle and investor accessibility be represented independently?

**Yes.** Five independent dimensions, populated for all 12 Objects, no forced choices.

| Object | existence | capital_formation | operation | closure | accessibility |
|---|---|---|---|---|---|
| `F-134` | established | commitments_evidenced | unresolved | unresolved | unresolved |
| `F-04#MSLF2` | established | first_close | unresolved | unresolved | unresolved |
| `F-10` | established | not_applicable | unresolved | **open** | unresolved |
| `F-116` | **unresolved** | target_only | unresolved | unresolved | unresolved |
| `F-37` | established | final_close | deploying | unresolved | **closed_to_new_investors** |
| `F-128` | established | unresolved | deploying | unresolved | unresolved |
| `F-114` | established | not_applicable | unresolved | unresolved | **not_applicable** |
| `F-121` | established | target_only | no_deployment_evidenced | unresolved | **not_applicable** |
| `F-108` | established | **partially_raised_no_close** | **deploying** | unresolved | **open_to_new_investors** |
| `F-122` | **announced_not_established** | not_applicable | unresolved | unresolved | not_applicable |
| `F-82#fund-i` | established | final_close | unresolved | unresolved | closed_to_new_investors |
| `F-07` | unresolved | not_applicable | unresolved | unresolved | not_applicable |

`F-108` remains the demonstration case: raising, deploying and unclosed at once. Accessibility is `not_applicable` on three Objects for three different reasons. `F-116` and `F-82#fund-i` both carry `b2_1: met` with unresolved economics — identifiable structures whose relationships are not evidenced.

**The E11 mapping is now explicit** (`v1_pilot_v3_diff.md` §J). Constitutional terminology is not replaced: `operating` exists as a **derived Object state** meaning at least one realised *qualifying* payment, while `realised` is a Leg-level fact about any relationship. The pilot has **7 realised Legs — including two realised Nature deployments — and zero `operating` Objects.**

---

# 3. Capital and return

## Q6. Capital Provider coverage

Per `capital_in` Leg (n=15): `identified` 8 · `unknown` 5 · `class_identified` 2.

Among the **4 qualified Objects**: `F-10` class-identified; `F-37` unknown; `F-121` class-identified; `F-128` has no `capital_in` Leg at all — its capital arrives as a designated allocation from within the trust, which is structurally `not_applicable`, not a gap.

**No qualified Object has a fully identified investor base.** `F-37` closed $1.24bn and the record names not one investor.

## Q7. Return-expectation coverage

`unresolved` 13 · `concessional` 1 · `none` 1 · **`market` 0**, over 15 `capital_in` Legs.

The single evidenced `concessional` is `F-114`'s BNDES loan, established from terms (~1% p.a., 25 years, 5-year grace), not from the lender's identity. The single `none` is `F-121`'s mécénat.

**`blended` no longer exists** as a canonical or derived field (v3 §8). The Constitution requires concessional capital to remain distinguishable and defines no blended-finance test; what is preserved is the individual capital Legs, provider, type, return expectation and concessionality evidence. Legacy `capital: blended` sits on 54 of 134 corpus records and is lineage only.

## Q12. No financial return expected

**1 of 12** — `F-121`, derived from every `capital_in` Leg carrying `return_expectation: none`.

---

# 4. Return and revenue

## Q8. Economic support coverage

**10 of 12 Objects** carry at least one economic support relationship; **2 of 12** carry two. Among the 4 qualified Objects: 4 of 4.

The v3 model splits the question in two (v3 diff §G): `support_type` (what funds or supports the structure) and, only for earned revenue, `revenue_source` (what the structure receives).

| `support_type` | entries | | `revenue_source` | entries |
|---|---:|---|---|---:|
| `earned_revenue_or_payment` | 11 | | `land_resource_production` | 3 |
| `philanthropic_grant` | 1 | | `carbon_payment` | 3 |
| | | | `biodiversity_payment` | 3 |
| | | | `credit_service` | 1 |
| | | | `ecosystem_service_payment` | 1 |

**A grant and earned revenue can no longer be compared as the same economic category** — validation S6 makes it structurally impossible for a philanthropic or public-funding entry to carry a `revenue_source`.

`credit_service` is the object-boundary stopping rule at work: `F-134`'s revenue is debt service from borrowers, not the borrowers' commodity sales. v2 coded the latter and that was an unlimited-incidence-chain look-through.

## Q9. Investor return and attribution

**This is where v3 is most negative, and correctly so.**

The rule: `attributable_to_specific_engine` requires explicit evidence or instrument mechanics linking return to that source. *"No other engine evidenced" is not "no other engine exists."*

Applying it removed **every** specific-engine attribution in the pilot. Across 10 entries on 9 Objects:

| Attribution state | Entries |
|---|---:|
| `unresolved` | 5 |
| `supported_by_general_vehicle_economics` | 3 |
| `attributable_to_multiple_engines_allocation_undisclosed` | 1 |
| `not_applicable` | 1 |
| **`attributable_to_specific_engine`** | **0** |

`F-37` is the pilot's only substantive positive attribution and remains the reference Product output:

> Economic support: timber + carbon. Investor return: fund distribution. Relative contribution: undisclosed.

Its `link_basis` is `instrument_mechanics` — a closed-end fund distributes its own portfolio proceeds, which establishes the **set** of contributing sources and nothing about proportions.

`F-10` shows why attribution belongs per return form, not per Object: its fixed coupon is `supported_by_general_vehicle_economics` (issuer credit, outside the Object boundary) while its variable coupon is `unresolved`.

## Q10. Nature-related economic support

**7 of 12 Objects** carry at least one `existence` relationship; **4 of 4** qualified Objects do.

14 `existence` relationships, by function and realisation:

| Function | n | Realisation |
|---|---:|---|
| `revenue_in` | 7 | contracted 5, prospective 2, **realised 0** |
| `capital_deployment` | 4 | **realised 2**, prospective 2 |
| `contractual_term` | 2 | contracted 1, prospective 1 |
| `capital_in` (E5 non-return) | 1 | unresolved 1 |

**Still zero realised qualifying Nature payments received.** Seven qualifying revenue relationships, not one with an evidenced receipt; `continuing` never used; zero Objects `operating`.

**What the corpus can show:** two **realised** Nature-related capital deployments. Money going *out* to Nature activity is recorded more reliably than money coming *in* from Nature payments. That asymmetry is a real structural observation about the research system, and it was invisible before v2 gave deployment a representation.

## Q11. Conventional revenue inside qualifying Objects

**3 of 12** carry a `revenue_in` relationship with `nature_relationship: none`: `F-04#MSLF2`, `F-37`, `F-128`. Among the 4 qualified: 2 (`F-37`, `F-128`).

B4/B5 and B8 both held and both are now enforced: validation R6 forbids `existence` on a conventional revenue source, and the B8 reasoning about `F-97`'s FSC biodiversity verification is preserved in `preserved_observations` even though that record left the Object population — biodiversity is verified and priced into the carbon tonne, and it is not paid for.

---

# 5. Payer

## Q13. Payer state

20 payer blocks on 12 Objects, of which **12 substantive** on 8 Objects.

| `payer_state` | Blocks (n=20) |
|---|---:|
| `not_applicable` | 8 |
| `identified` | 5 |
| `unknown` | 4 |
| `class_identified` | 3 |
| `none` | **0** |
| `self` | **0** |

Five results:

1. **C4 held mechanically.** Both `terms` relationships carry `not_applicable` and no identity.
2. **`none` relationships no longer carry payer blocks at all.** v2 created them for schema completeness; v3 forbids it (R3).
3. **`not_applicable` now has stated reasons.** Two are C4, four are ordinary return-seeking deployments, one is a downstream movement of an already-identified payment, and one is a contractual term. Four different reasons for one value, each recorded.
4. **Silence never became `none`.** The only `none` in the artefact is on `F-118`, evidence-backed under a verification protocol.
5. **`self` still unused, and `F-10` still explains why** — but the two readings are now held apart in time rather than collapsed (below).

**`class_identified` is now a real threshold.** Independent evidence must establish that members of the class actually participate. A statutory duty constitutes a class (`F-128`); a published private standard constitutes a class (`F-07`); a sponsor's target list does not. `F-108` moved from `class_identified` + a `class_confidence` stopgap to **`unknown` plus two `asserted_classes` observations**. The stopgap is now a validation error.

**Time-sensitive Payer claims are now indexed.** Seven substantive blocks carry a `time_basis`. `F-37`'s reads *"Microsoft is contracted to pay to 2043"*, never *"Microsoft pays"*. `F-10` carries two phases — investors bear the exposure at issuance; after verification the payer is either the CRU purchaser or the issuer — both `unknown`, neither collapsed.

## Q14. Payment Object / Driver / Binding

Sub-denominator: **12 substantive payer blocks**.

| Element | Established | Unknown |
|---|---:|---:|
| Payment Object | **11** | 1 |
| Binding Instrument | 8 | 4 |
| Payer Benefit | 7 | 5 |
| **Payment Driver** | **5** | **7** |

**Payment Object is easy; Payment Driver is hard**, and v3 made Driver harder on purpose: `F-114`'s three offtake relationships all carry `unknown`, because inferring `obligation` from legacy `anchor: sovereign` would reimport the conflation the model exists to remove.

**Payment Object cardinality is settled**: single-valued by default; separate payments become separate relationships; multi-valued only for one indivisible payment covering several Nature objects. `F-121` resolves to `biodiversity_outcome` — the record names carbon among the delivered services, but no separate carbon payment is evidenced, and one source sentence mentioning two things is not one payment for two objects.

**Payer Benefit is reclassified.** `F-121`'s `unknown` is an **evidence gap, not a vocabulary gap**. French mécénat commonly carries a fiscal benefit; this record evidences none, and reputation, ESG benefit, strategic benefit and social licence are never inferred.

---

# 6. Nature Markets

## Q15. Coverage

9 entries on **8 of 12** Objects: `unclear` 5, `mechanism_creates_or_organises_revenue_source` 2, `qualifying_payment_occurs_through_mechanism` 1, `contextual_enabling_only` 1.

`canonical_status`: `unresolved` 8, `not_a_mechanism` 1, **`is_canonical_mechanism` 0** — the enabler register is outside this repository and `enabler_ref` is not evidence.

The two substantive types stay distinct: `F-128` **depends on** the Environment Act duty (remove it and the revenue disappears); `F-37` **occurs through** the VCM (remove it and the payment needs different plumbing, not a different buyer). `F-07` adds a third instance of the first type against the RSPO remediation procedure.

No synthetic Leg was created from a market label anywhere.

---

# 7. Model status

## Q16. Where did the model create pressure to infer beyond evidence?

**Three places, down from four, and every one is now guarded by a validation rule rather than by discipline alone.**

1. **`nature_relationship` is mandatory.** `F-10`'s variable coupon is `existence` or `terms` depending on an unevidenced structural fact. Coded `unclear`; the two readings are preserved in the payer `time_basis`.
2. **Coding a relationship can decide qualification.** Now blocked from two directions: R13 requires an `independent_evidence_basis` on every `existence` relationship, and R2b prevents B2.3 sitting above an unresolved B2.2.
3. **Derived accessibility.** `F-37` and `F-82#fund-i` `closed_to_new_investors`, `F-108` `open_to_new_investors` — all three from instrument mechanics, all three with an explicit derivation basis.

**Gone since v2:** the `class_identified` soft edge (now a four-level rule with a mandatory `class_basis`), and the specific-engine attribution temptation (now R9).

## Q17. Which fields failed because the model was wrong?

**None.** All four v2 residual defects are closed and no new model defect was found:

| v2 defect | v3 resolution |
|---|---|
| `payment_object` single-valued | Correct as designed; CM-74 states when multi-valued is permitted |
| `payer_benefit` lacks a philanthropic value | Reclassified as an evidence gap; `other_evidenced` + verbatim basis available where evidenced |
| No validation rule against qualification ↔ relationship contradiction | R2b, R10, R11, R12, R13 |
| No `class_identified` rule | CM-20 four levels; `class_confidence` now a validation error |

The v3 brief's own list of 14 independent red-team findings is closed in full (`v1_pilot_v3_diff.md` §R). Every v3 change was a discipline, vocabulary or record-level change. **Zero structural changes.**

## Q18. Which fields failed because legacy evidence was insufficient?

| Gap | Measure |
|---|---|
| Observation-level provenance | **137 of 176 pointers `record_level_only` (78%)**; 28 `explicit`; 11 `absent` |
| Realised qualifying Nature payments | **0 of 7** `existence` revenue relationships; 0 Objects `operating` |
| Return expectation | 13 of 15 `capital_in` Legs `unresolved`; `market` 0 |
| Payment Driver | 7 of 12 substantive blocks `unknown` |
| Conditionality | 20 of 44 Legs `unresolved` |
| Capital Provider | 5 of 15 `capital_in` Legs `unknown` |
| Qualifying Mechanism | none in the available corpus |
| Ecosystem-service payment | none evidenced; the separator is defined but empirically untested |

Confidence after the §4 correction: medium 141, low 27, **high 8 — all with `explicit` linkage**. The high band is no longer reachable from record-level evidence, which is the correct constraint.

## Q19. Which methodological questions remain?

**Three, down from six**, and none blocks freeze:

1. **Does a qualifying designated allocation pull a large generalist vehicle into the corpus, or does B7 need a scope rule?** (`F-128`.) The model represents the situation faithfully either way and the allocation bound is explicit.
2. **Is `F-114`'s programme a Mechanism, or are the qualifying Objects the winning suppliers?** Purely evidentiary.
3. **Does a dedicated Nature mandate constitute a B7 allocation without evidence of what is financed?** (`F-134`.)

**Settled and applied since v2:** the operator/Vehicle boundary (P-05 → CM-01); D4 cross-level qualification (CM-14, applied to `F-116`); `class_identified` (CM-20); ex-post Payer (CM-76); the E11 mapping (CM-64); funding versus earned revenue (CM-43).

---

# 8. Verdict

## Q20. Does the pilot support a useful Vehicles-first Explorer?

**Yes.** The architecture carried 16 hostile legacy records — including a Product-scope change that removed three of them from the Object population, one merge, one split, an end-to-end Mechanism test and a full evidence-discipline correction — with **zero structural changes** and 0 violations of implemented validation rules.

The condition from v1 and v2 stands and has grown sharper: **an Explorer built on this model is useful only if it presents evidence state as first-class content.** With `closure` almost entirely unresolved, `return_expectation: market` at zero, 8 of 12 Objects unresolved and zero specific-engine attributions, an interface that renders `unresolved` as a blank cell will read as a broken directory. One that renders it as "not established — here is what is missing" is doing the product's actual job.

## Q21. Can Product answer "Where does the financial return actually come from?"

**Yes, as three separate answers at three evidence levels, which must never be presented as one.** Full treatment in `v1_pilot_v3_diff.md` §Q.

- **(a) What economically supports the structure** — yes, at good granularity, and now with earned revenue separated from non-return support. 10 of 12 Objects; 2 with more than one source. Confidence medium.
- **(b) How capital providers receive return** — yes, as a form. 9 of 12 Objects.
- **(c) How (a) supports (b)** — **as a state, never as an allocation.** Zero specific-engine attributions survive. The valid answer for a mixed vehicle is *multiple sources, allocation undisclosed*.

**What Product must not claim:** that a return comes from a source because it is the only one observed; any Nature-attributable share; a single per-record return-source value; that a grant-funded structure has revenue; or `return_source_traceable` as a public field.

**What Product can ship:** for a documented Vehicle — which economic support relationships exist, whether each is earned revenue or non-return support, who pays for each, what each is paid for, what binds it, whether it is prospective, contracted or realised, and what the evidence permits saying about how those relationships support investor return, with "undisclosed" and "not established" as first-class answers.

---

# 9. Recommendation

# FREEZE MINIMUM V1 MODEL

No architectural contradiction. All 14 independent red-team findings closed. Remaining issues are evidence gaps, unexercised vocabulary, record-level outcomes, one allocation-scope methodological question and two Product display questions — none of which is a reason to run Pilot v4.

The three work lists (before full migration / during full migration / backlog) are in `database/audits/v1_pilot_v3_diff.md`, final section.
