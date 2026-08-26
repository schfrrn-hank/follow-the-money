# Pilot v3 — Final Pre-Freeze Report

**Artefact type:** final pre-freeze iteration report
**Status:** FINDINGS — NON-CANONICAL
**Compares:** Pilot v3 (this commit) against Pilot v2 (`f3a46ea`) and v1 (`b7516e6`)
**Governance read:** `governance/PRODUCT_DECISIONS.md` on `main` @ `85e46f3` — P-01…P-05, including P-05 as approved 2026-08-25
**Validation:** the pilot validator, now `database/schema/v1_migration_gate.py` — **0 violations of implemented validation rules**
**Produced:** 2026-08-25, branch `data/v1-minimum-model`

> **Outcome — accepted 2026-08-26.** Product HQ accepted this report and the FREEZE verdict below. The Minimum V1 Model and the Coding Manual are frozen as v1.0 (**P-06**); there is no Pilot v4; the validator is a mandatory migration gate. The two open items this report handed up were decided: the B7 allocation-scope question by **P-07** (narrowest identifiable financing boundary, applied to `F-128`) and the enabler-register question by **P-08** (imported as a second immutable legacy input). The Product display questions were decided by **P-09**.
>
> This document is a dated record and is not revised. The file names it cites have since changed; see `database/README.md`.

## Denominator statement — binding on every number

Three denominators, reported separately and never merged:

| Denominator | Size |
|---|---|
| (a) Original pilot legacy records | **12** |
| (b) Pilot v3 addition legacy records | **4** |
| (c) Canonical Objects produced | **12** (10 from (a), 2 from (b)) |

Plus 4 rejected / entity-only outcomes (1 from (a) at v2, 1 more from (a) at v3, 2 from (b)).

The pilot was selected for maximum model stress, not representativeness. **No qualified-Vehicle count for the 134-record corpus may be inferred, extrapolated or published.** Nothing here is a statement about Nature Finance (F1, F7.1–F7.3).

---

# A. Pilot composition

| | Count | Records |
|---|---:|---|
| Original pilot | 12 | F-134, F-04, F-10, F-116, F-37, F-97, F-128, F-114, F-121, F-108, F-118, F-122 |
| **Pilot v3 additions** | **4** | F-72, F-94, F-82 (P-05 operator test, §2) · F-07 (positive Mechanism test, §3) |

Every addition is marked `PILOT V3 ADDITION — NON-CANONICAL` in staging.

**Reason for each addition**

| Record | Dimension it supplies | Why this record |
|---|---|---|
| `F-72` GreenCollar | operating company with corporate/PE financing | The corpus's clearest company-equity case: KKR 49% for $100m (2020), Ontario Teachers' majority (2023), ~A$800m valuation. Also a third compliance-biodiversity jurisdiction (AU Nature Repair Act) |
| `F-94` GreenTrees | developer with Nature revenue and **no capital side at all** | One evidenced transaction (1 Mt removal credits via an intermediary), zero financing evidence. The purest operator case available |
| `F-82` Wild Capital | company associated with a **distinct financing structure** | The only operator record in the corpus with an evidenced separate fund ("Wild Capital Fund I geschlossen (2026)"). Supplies the positive half of the P-05 test |
| `F-07` Lestari Capital | positive Mechanism candidate | The corpus's only record naming a *mechanism* as its instrument — the Sustainable Commodities Conservation Mechanism operating alongside RSPO remediation obligations |

`F-97` (already in the pilot) supplies the fourth required operator dimension, the ambiguous company/Vehicle boundary. No fifth record was needed.

**Records considered and rejected as additions:** F-12 Mombak (near-duplicate of F-97 — ARR developer, named Microsoft offtake, institutional backing); F-69 Terrasos and F-83 rePLANET (both habitat/credit operators whose capital structures duplicate F-82's shape without its distinct fund).

---

# B. Operator test (P-05)

**Denominator: 4 operator records tested** (F-72, F-94, F-82, plus F-97 already in the pilot).

| Record | Entity exists? | Distinct financing structure evidenced? | Outcome |
|---|---|---|---|
| `F-72` GreenCollar | Yes — `EN-GREENCOLLAR` | **No.** KKR/OTPP transactions are company equity. No fund, facility or SPV evidenced | Entity retained; **leaves the V1 Object population** |
| `F-94` GreenTrees | Yes — `EN-GREENTREES` | **No.** No capital side of any kind in the record | Entity retained; **leaves the V1 Object population** |
| `F-97` Chestnut Carbon | Yes — `EN-CHESTNUT-CARBON` | **No.** "Kimmeridge-backed" is company backing | Entity retained; **leaves the V1 Object population** |
| `F-82` Wild Capital | Yes — `EN-WILD-CAPITAL` | **Yes** — Wild Capital Fund I, close evidenced 2026 | **New Object `F-82#fund-i`** (`object_class: vehicle`, qualification `unresolved`) |

**Entities-only outcomes: 3 of 4. Distinct Vehicle Objects found: 1 of 4.**

**Evidence basis for each disposition** is recorded in `rejected_candidates` with the full B2 assessment at rejection. The pattern is consistent and uncomfortable:

> In all three entity-only cases, **B2.2, B2.3 and B2.4 are met and B2.1 fails.** Named, dated Nature payments with identified corporate payers exist — and the record still leaves the Object population because no financing structure does.

That is P-05 working as designed, and it is only visible because B2 is four separately assessed conditions. Under a single boolean these records would be indistinguishable from structures with no Nature payment at all.

**The positive case did not qualify either, and the reason is the migration finding.** `F-82#fund-i` has `b2_1: met` — a distinct financing structure was genuinely found inside a record tagged `operator` — but `b2_2` is `unresolved`, because the record evidences the credit sales, the lease model and the 74-local-authority footprint for **Wild Capital the operator**, not for Fund I. The company/vehicle boundary is findable in the corpus; the legacy records routinely do not separate the two sides of it. That is the same shape as the F-116 D4 problem, reached from the opposite direction.

### Final CM rule implementing P-05 (CM-01, `PS`)

> An operating company is an **Entity** by default. Company-level equity, VC, PE, ordinary corporate financing, working capital and company revenue do not by themselves place a company in the V1 Object population. A **distinct financing structure** associated with a company — fund, facility, SPV, bond, dedicated raise, project-financing structure — is a candidate Object where canonical **B1/B2** are satisfied. Product does not prescribe the legal form; B1/B2 remain governing.

B1 is not redefined. What P-05 supplies is where V1 looks.

**Not extrapolated.** 4 of 23 legacy `market_role: operator` records were tested. The 3:1 ratio is not projected onto the other 19, and the corpus-level consequence of P-05 is deliberately not quantified here.

---

# C. Mechanism test

**Case tested: `F-07` — Sustainable Commodities Conservation Mechanism (Lestari Capital).** Selected as the corpus's only record whose instrument is a named mechanism rather than a vehicle or an instrument.

**Qualification outcome: `unresolved`.** Tested end to end against B1's definition:

| Element | State | Basis |
|---|---|---|
| Rule system | not evidenced | SCCM and RSPO remediation are named; no rulebook, eligibility criteria or methodology evidenced |
| Repeatability | not evidenced | No transaction count, cohort or time series |
| Governance | not evidenced | No administering body, oversight or dispute mechanism |
| Participating Entity classes | partially evidenced | Payer class evidenced (companies under RSPO remediation obligations, constituted by a published standard). Receiving class not evidenced |
| Payment relationship | not evidenced | Asserted, never observed |
| Nature object | evidenced in description | Long-term forest conservation as remediation → `land_use_restriction` |
| Receiving / organising / intermediation side | **evidenced** | The mechanism organises payments between third parties and is not itself an obligated payer. **B2.4 met** — the one condition the test could settle |

Full relationship representation was produced: an Entity → Entity third-party Leg (`F-07-L1`, obligated companies → conservation project holders) associated with the Object, with a complete Payer block — `payer_state: class_identified`, `payment_object: land_use_restriction`, `payment_driver: obligation`, `payer_benefit: permission`, `binding_instrument: standard_or_scheme_rule`, `payer_stopping_rule` at the obligated company — plus a Nature-Market relationship typed `mechanism_creates_or_organises_revenue_source` against the RSPO procedure.

**Architectural changes required: NO.** Every element of the Mechanism path encodes with the existing model and required no exception. The third-party Leg needed no special case, exactly as `F-114` already showed. The Object carries `object_class` on the Mechanism limb; Payer, Payment Object, Driver, Binding and Nature Relationship all attach normally.

**Outcome: EVIDENCE / TEST-COVERAGE GAP.** No sufficiently evidenced positive Mechanism exists in the available corpus. B1 was not weakened to produce one. The structural reason is visible in the corpus itself: the legacy register is a *funds and instruments* register, and mechanisms were deliberately moved out of it (`F-64` was reassigned to `enabler_markets_register.yaml.md` as `E-03` on 2026-06-15). **The Mechanism population lives in a file that is not in this repository.** `F-07`'s two sources are both internal vault objects with no external source at all.

---

# D. Evidence-discipline correction

Coding Manual CM-71 (v2) stated that `record_level_only` evidence cannot support confidence above `medium`. Staging violated it.

| Measure | Count |
|---|---:|
| `record_level_only` + `confidence: high` occurrences found | **47** |
| Downgraded to `medium` | **45** |
| Legitimately upgraded to better linkage | **2** |
| Remaining after correction | **0** |

Affected records: F-134 (3), F-04#MSLF2 (2), F-10 (7), F-37 (11), F-97 (10), F-128#carlshead (9), F-128#TPUT (3), F-121 (1), F-118 (1).

**The two upgrades** are both on `F-37` and both to `linkage: explicit`, `source_ref: S3`: the $1.24bn final close (`lifecycle.capital_formation` and `legs[0].amount`). The legacy record's own note names that source as independently re-confirming the close, which is exactly what `explicit` means. **No observation-level provenance was manufactured** — these were the only two places in 176 pointers where the legacy record identifies which source supports which observation and the pilot had not already recorded it.

**Resulting confidence distribution (176 pointers):**

| | v2 (159) | v3 (176) |
|---|---:|---:|
| high | 53 | **8** |
| medium | 80 | 141 |
| low | 26 | 27 |
| `record_level_only` | 130 | 137 |
| `explicit` | 23 | 28 |
| `absent` | 6 | 11 |

All 8 remaining `high` pointers carry `explicit` linkage. The `absent` rise is honest: `F-07`'s evidence has no external source at all.

**Qualification conclusions changed as a result of the confidence correction alone: NONE.** Confidence is not an input to a B2 state. What changed is every *robustness* claim built on it. The v2 findings said `F-37` had "four conditions met at high confidence"; the correct statement is **medium**, and the same correction applies to `F-128` and `F-97`. Two of the pilot's three "robust" qualification decisions were robust at a confidence level the evidence did not support.

**A new validation rule (R8) now enforces the cap.** The lesson generalises: a discipline rule stated only in a manual is not enforced. Where a rule is machine-checkable, it belongs in the validator.

Reporting language is fixed accordingly: validator output is reported only as **"0 violations of implemented validation rules"**, never as evidence that the Coding Manual was followed.

---

# E. Return-attribution correction

**Rule applied (CM-52, R9):** `attributable_to_specific_engine` only where explicit evidence links investor return to that source, or where contractual/instrument mechanics establish the link. *"No other engine evidenced" is not "no other engine exists."*

Re-audit of every v2 specific-engine attribution:

| Record | v2 state | v3 state | Evidence | Reasoning |
|---|---|---|---|---|
| `F-134` | `attributable_to_specific_engine` (credit revenue) | **`supported_by_general_vehicle_economics`** | One observed revenue relationship; no return target, waterfall or distribution mechanic evidenced | Single-strategy inference, not a link. The fund's full revenue set is not established |
| `F-04#MSLF2` | `attributable_to_specific_engine` (land-use revenue) | **`supported_by_general_vehicle_economics`** | Six named investors, no tranche waterfall, no distribution evidence | Same. A blended structure with an unevidenced waterfall cannot attribute return to one source |
| `F-108` | `attributable_to_specific_engine` (service fees) | **`unresolved`** | No contract, counterparty or term; the fee relationship itself is `b2_2: unresolved` | Cannot attribute return to a relationship that is not established |
| `F-116` | `attributable_to_multiple_engines_allocation_undisclosed` | **`unresolved`** | Both supporting relationships removed by the D4 re-audit (§M) | No economic support of this Object survives |
| `F-37` | `attributable_to_multiple_engines_allocation_undisclosed` | **unchanged**, now `link_basis: instrument_mechanics` | A closed-end fund distributes its own portfolio proceeds; both evidenced revenue relationships accrue to the fund entity | Establishes the **set** of contributing sources, nothing about proportions |
| `F-10` (fixed coupon) | `supported_by_general_vehicle_economics` | **unchanged**, `link_basis: instrument_mechanics` | An unconditional issuer obligation | Correct as coded |

**No `attributable_to_specific_engine` survives anywhere in the pilot.** Distribution across 10 investor-return entries: `unresolved` 5, `supported_by_general_vehicle_economics` 3, `attributable_to_multiple_engines_allocation_undisclosed` 1, `not_applicable` 1.

`F-37` remains the reference Product answer, and it is now the pilot's only substantive positive attribution:

> Economic support: Timber + Carbon. Investor return: Fund distribution. Relative contribution: undisclosed.

No percentages were manufactured anywhere.

---

# F. Economic-boundary result

**Final stopping rule (CM-13, `DMC`):**

> Economic analysis stops at the economically relevant Object boundary unless a lower-level relationship is itself represented and evidenced as a relevant canonical Object or relationship.

**`F-134` result.** The fund receives interest and principal from mid-market corporate, real-estate, energy-transition and public-sector borrowers. v2 classified the source as `conventional_operating_revenue` — the borrowers' economics. That was the look-through. v3 classifies it as **`credit_service`**: what this Object receives is debt service. `instrument_form: interest_and_principal` carries the mechanics separately.

Consistency check: D2 (the boundary is the fund), D3 (no automatic transitive look-through), E2 (the Payer analysis stops at the first actor whose own resources are diminished — the same logic, applied to revenue), P-03 (the return question stays answerable at the boundary where evidence exists).

**Other affected cases:** none required reclassification, but the rule cuts both ways and did so once more. `F-116`'s D4 re-audit (§M) removed relationships imported *upward* from a lower level. Together the two rules mean **the analysis travels in neither direction without an evidenced cross-level contractual reference.** `F-82#fund-i` is the third instance of the same discipline: the operator's revenue is not attributed to the fund.

---

# G. Funding / revenue result

The model distinguishes three questions that v2's single `economic_engine` vocabulary blurred:

| Question | Field | Values used in the pilot |
|---|---|---|
| **A. What funds or supports the structure?** | `support_type` | `earned_revenue_or_payment` (11), `philanthropic_grant` (1) |
| **B. What revenues or payments does the structure receive?** | `revenue_source`, **only** on `earned_revenue_or_payment` | `land_resource_production` 3, `carbon_payment` 3, `biodiversity_payment` 3, `credit_service` 1, `ecosystem_service_payment` 1 |
| **C. What supports return to capital providers?** | `investor_return` + `attribution` | see §E |

**A grant and earned revenue can no longer be compared as the same economic category.** Validation S6 enforces that only `earned_revenue_or_payment` carries a `revenue_source`; a philanthropic or public-funding entry structurally cannot acquire one. A public analysis that grouped by `revenue_source` would simply not see `F-121`, which is the correct behaviour — its economics are support, not revenue.

**The five required cases are all representable:**

| Case | Pilot instance | Representation |
|---|---|---|
| Philanthropic structure, no investor return | `F-121` | `support_type: philanthropic_grant`; `investor_return.form: no_financial_return`; `attribution: not_applicable` |
| Public-funded structure, no investor return | none in scope after the F-116 D4 correction | `support_type: non_return_public_funding` exists and is unexercised — **a test-coverage gap, recorded** |
| Return-seeking Vehicle | `F-10`, `F-134`, `F-04#MSLF2` | earned revenue + `capital_return` + attribution |
| Mixed Vehicle, Nature and conventional revenue | `F-37`, `F-128` | two `economic_support` entries; `mixed_economics` derived, never authored |
| Revenue-to-return attribution unresolved | `F-108`, `F-97`(now an Entity), `F-116` | `attribution.state: unresolved` with a stated reason |

`support_type: non_return_public_funding` and `other_evidenced_support` are defined and unexercised. They are retained because case 2 is a real and common structure that the pilot happens not to contain after the D4 correction — not because a record demonstrated them.

---

# H. Deployment / Payer / F11 worked chain

CM-22's blanket `payer_state: not_applicable` on all deployments is replaced by a mandatory `deployment_class` (R15):

| Class | Payer | Pilot |
|---|---|---:|
| `ordinary_return_seeking_deployment` | `not_applicable` | 4 |
| `non_return_capital_funding_qualifying_activity` | **a Payer may exist** (E5) | 0 |
| `procurement_payment_in_substance` | classified as a payment by substance | 0 |
| `downstream_movement_of_identified_nature_payment` | `not_applicable` + mandatory `upstream_payer_leg` | 1 |

### Worked chain 1 — `F-10`, F11 boundaries

| Leg | Relationship | Boundary | Amount |
|---|---|---|---|
| `F-10-L1` | institutional bond investors → IBRD | **at_entry** | $225m, `vehicle_size` |
| `F-10-L4` | IBRD → Mombak (HSBC as arranger) | **at_delivery** | ~$36m, `mobilised_capital` |

One economic chain observed at two points. An analysis declares one boundary: at_entry $225m, at_delivery ~$36m. **They are never summed.** The deployment carries `payer_state: not_applicable` with an explicit case-A basis: the bond's investors expect a return, so this is investment of proceeds, not a non-return payment for a Nature outcome — a Payer would arise under E5 only if the capital carried no return expectation.

`F-10-L5` (a CRU purchaser paying the issuer for an outcome) is a **different chain**, also `at_entry`, and is not additive with the bond principal (F7.11).

### Worked chain 2 — `F-121`, no double counting

| Leg | Relationship | Boundary | Payer |
|---|---|---|---|
| `F-121-L1` | mécénat contributors → fund | **at_entry** | `class_identified` — French corporate mécénat contributors (E5: non-return capital funding the qualifying purpose) |
| `F-121-L2` | fund → project holders (≥70%) | **at_delivery** | `not_applicable`, `chain_position: downstream`, `upstream_payer_leg: F-121-L1` |

The same Nature payment, observed twice. The downstream leg is barred from creating a second Payer, and the validator enforces the `upstream_payer_leg` reference. This is the case where v2's blanket rule would have silently lost the E5 Payer identity if the chain had been coded the other way round.

---

# I. Time-sensitive Payer

**Case: `F-10`**, an outcome-linked structure where the actor exposed at inception differs from the actor who pays after a trigger.

```
payer.time_basis:
  - phase: at_issuance        effective_from: 2024-08-13   relationship_state: contracted
    payer_state: unknown
    note: at issuance the exposure to Nature performance sits with the investors, who accepted a
          variable component in place of part of a fixed coupon. No Nature Payer is established.
  - phase: post_verification  effective_from: unresolved   relationship_state: prospective
    payer_state: unknown
    note: after CRU issuance/verification the actor whose resources are diminished is either the
          CRU purchaser (pass-through) or IBRD (issuer-borne). E12 — period-sensitive.
```

Both phases are `unknown` and neither is collapsed into the other. That is the point: a single timeless Payer field would have forced a choice between two readings with opposite answers.

R18 generalises the discipline: a substantive Payer claim on a contracted or realised relationship requires a `time_basis`. Seven payer blocks now carry one (`F-10`, `F-37` ×2, `F-114` ×3, `F-128`). `F-37`'s reads *"Microsoft is contracted to pay to 2043"*, never *"Microsoft pays"*.

**Full Event/history architecture is backlog**, not V1. The minimum treatment is documented in CM-76.

---

# J. E11 mapping

| Constitution E11 / G3 | Model location | Definition | Pilot |
|---|---|---|---:|
| — | Leg `prospective` | no relationship established | 14 Legs |
| **contracted** | Leg `contracted` | payment relationship contractually established | 15 Legs |
| **operating** | **Object** `derived.qualifying_payment_state: operating` | ≥1 **realised qualifying** payment evidenced | **0 Objects** |
| — | Leg `realised` | ≥1 payment or transaction evidenced on that relationship, qualifying or not | 7 Legs |
| **continuing** | Leg and Object | realised across ≥2 periods | 0 |

Constitutional terminology is **not** silently replaced. `operating` exists as a derived Object-level state; `realised` is a Leg-level fact about any relationship. The distinction is load-bearing: the pilot has **two realised deployments and zero operating Objects**, because a realised deployment is not a realised qualifying payment.

`qualifying_payment_state` in the pilot: `contracted` 4, `unresolved` 6, `not_applicable` 2. R17 requires any state that asserts something to expose its basis.

---

# K. Remaining vocabulary issues

| Issue | Resolution | Classification |
|---|---|---|
| **Payment Object cardinality** | Single-valued by default; separate payments → separate relationships; multi-valued only for one indivisible payment covering several Nature objects. `F-121` resolves to `biodiversity_outcome` — carbon is named among delivered services, no separate carbon payment evidenced | **Resolved** (CM-74) |
| **Payer Benefit** | Never inferred. Reputation, ESG, strategic benefit, social licence are out. Tax/fiscal treatment representable where evidenced; `other_evidenced` + verbatim basis preferred over changing the Constitution. `F-121` → `unknown` | **Reclassified**: an EVIDENCE GAP, not a vocabulary gap (CM-75) |
| **`class_identified`** | Four levels; `class_basis` mandatory; `class_confidence` stopgap forbidden and now a validation error. `F-108` → `unknown` + 2 `asserted_classes` | **Resolved** (CM-20) |
| **Materiality language** | `F-37`'s "floor"/"upside" is preserved as a labelled `materiality_language` field on the economic-support entry rather than free text. It is evidenced ordering, not a quantity | **Resolved as far as V1 needs**; a controlled materiality vocabulary is backlog |

---

# L. Ecosystem-service separator — stress test

**Definition frozen into the Coding Manual (CM-68/CM-69):**

| | Payment object |
|---|---|
| **biodiversity payment** | biodiversity as such — state, habitat condition, species outcome, biodiversity unit |
| **ecosystem-service payment** | an ecosystem-mediated service or function delivered to a beneficiary |

with the hard constraint: **generic resilience, avoided financial loss and risk reduction are not ecosystem-service payments unless ecological mediation is evidenced.**

**Stress case selected: `F-108`** (nature-as-a-service fees for water and resilience outcomes from catchment restoration) — the pilot's hardest, because it sits exactly on the "avoided loss vs ecologically mediated service" line.

| Dimension | Result |
|---|---|
| Payment Object | `ecosystem_service`, confidence **low** |
| Payer | `unknown` — the beneficiary class is asserted by the sponsor, not evidenced as participating |
| Payer Benefit | `unknown` |
| Driver | `unknown` |
| Binding | `unknown` — contracts asserted, none evidenced |
| Nature Relationship | `unclear` |
| Revenue source | `ecosystem_service_payment`, confidence **low**, flagged |

**Conclusion: the case fails at B2.2 before the separator is reached.** No contract, counterparty or term exists, so there is no payment whose object can be examined — which is why `b2_3` moved from `met` (v2) to `unresolved` (v3).

**Result: the pilot contains no evidenced ecosystem-service payment at all.** The separator survives in the sense that no record forced it to break, but it has **not been empirically stress-tested**, because every candidate fails on evidence first. `F-116`, the other candidate, lost its supporting relationships to the D4 re-audit.

Classification: **EVIDENCE GAP** on the empirical question; the definition is frozen into the Coding Manual and its first real test will come during migration. The Constitution is not ambiguous and nothing is escalated.

---

# M. F-116 — D4 cross-level qualification

| Question | Answer |
|---|---|
| 1. At what boundary does the qualifying relationship exist? | At the Forest Resilience Bond instrument level — legacy record `F-115`, not a pilot Object |
| 2. Is evidence attached to F-116? | No. `S1` is a sponsor webpage describing the facility. The beneficiary agreements and the USFS cost-share are evidenced at F-115 |
| 3. Is a Nature relationship inherited from project/investee level? | Yes — that is exactly what v2 did |
| 4. Does D4 permit it? | **No.** D4 requires contractual terms **at one level that explicitly reference** Nature activity or performance **at another**. Here the terms and the Nature activity sit at the *same* level; there is no evidenced cross-level contractual reference from the facility |
| 5. Necessary to establish qualification or represent economics? | It was necessary to make the Object *qualify* — which is not the test. "Necessary to qualify" would make D4 self-justifying |
| 6. Limited to exactly the evidenced cross-level fact? | No — it imported two whole relationships including a Payer block |

**Conclusion: D4 does not support it.** `b2_2` met → **unresolved**; `b2_3` met → **unresolved** (R2b); qualification `qualifies` → **unresolved**. The beneficiary and cost-share Legs were removed to `cross_level_observations` naming F-115 as their owner. `F-116` retains three Legs of its own: an unevidenced capital_in, a capital_return, and a deployment into the FRB portfolio.

**This is a record-level outcome, not a Model Defect.** The facility may well qualify once its own agreements are evidenced. What changed is the discipline.

Contrast the **permitted** D4 case, `F-10`: the bond's own terms explicitly reference CRUs generated at project level, and the representation is limited to that fact.

---

# N. F-128 — qualification consistency

v1 carried `object_class: unresolved` alongside `b2_1: met`. v2 resolved that by splitting the record into a habitat-bank Object (`vehicle`) and a trust Object. v3 re-checks both under P-05 and finds the v2 split wrong:

- The habitat bank has **no capital of its own** and **no separate legal counterparty** — every Leg endpoint was already `EN-TPUT`. Under P-05 the financial structure is the trust; the habitat bank is an asset and an activity.
- D2 places an Object where an external counterparty transacts **at a distinct structure**. Developers transact over BNG units, but their counterparty is the trust.

**Resolution: merged into one Object — the Threadneedle Property Unit Trust.** `object_class: vehicle`, `b2_1: met`, consistent.

Qualification now rests on three directly evidenced relationships of that Object, none inherited:

1. a **designated allocation** under **B7** — acquisition of the 198 ha site and conversion of 365 acres into a habitat bank under covenant;
2. a 30-year **Conservation Covenant** (`contractual_term` Leg, `binds: nature_outcome`);
3. the **sale of 984 off-site biodiversity units** to statutorily obligated developers.

This is also the pilot's demonstration that **B2.3 can be met through a designated allocation rather than an existence/revenue Leg** (validation R11 permits it explicitly).

**B7's own constraint is applied:** the allocation is analytically distinct from capital flows. The Object carries **no trust-level capital figure**, and the manager's $662bn AUM — which the legacy record itself flags as not the fund's volume — appears nowhere as an amount.

**Open question recorded, not resolved:** does a qualifying designated allocation pull a large generalist vehicle into the corpus, or does B7 need a scope rule? Classified below as a METHODOLOGICAL DECISION. It does not block freeze, because the model represents the situation faithfully either way and the allocation bound is explicit.

---

# O. Validation — every implemented rule

| Rule | Statement |
|---|---|
| R1 | `qualifies` requires all four B2 met; the verdict must equal the derivation |
| R2 | `b2_1` consistent with `object_class` |
| R2b | `b2_3` met requires `b2_2` met |
| R3 | `terms` → `not_applicable` and no payer identity; **`none` → no payer block at all** |
| R4 | no Object uid as a Leg endpoint |
| R5 | controlled fields inside vocabularies; `none`/`unknown`/`not_applicable`/`unresolved` distinct; `class_identified` requires `class_basis` and forbids `class_confidence` |
| R6 | a conventional (B4) revenue source may be `none` or `terms`, never `existence` |
| R7 | legacy `anchor`/`quadrant`/`mismatch`/`nature_thesis`/`market_role`/`enabler_ref`/`scope` confined to `legacy_snapshot` |
| R8 | `record_level_only` caps confidence at `medium` |
| R9 | `attributable_to_specific_engine` requires `link_basis` of `explicit_evidence` or `instrument_mechanics` |
| R10 | `b2_2` met requires a resolvable `qualification_support` of a function capable of evidencing a payment, allocation or term, or a designated allocation |
| R11 | `b2_3` met requires a support with `nature_relationship: existence`, or a designated allocation |
| R12 | `b2_4` met requires the Object's own entity to be a party to a qualification-supporting relationship (Vehicles) |
| R13 | no circular qualification — every `existence` relationship carries an `independent_evidence_basis` |
| R14 | every `capital_return` Leg is reflected in the Object's `investor_return` |
| R15 | `capital_deployment` carries a `deployment_class`; a substantive Payer only where the class permits; downstream deployments carry `upstream_payer_leg` |
| R16 | `contractual_term` carries `binds` and never an amount |
| R17 | material derived states expose a derivation basis |
| R18 | a substantive Payer claim on a contracted or realised relationship carries a `time_basis` |
| S1–S6 | structural: Leg completeness and Object association; entity refs resolve; ids unique and cross-references resolve; Amounts vs Quantities; rejected candidates carry rule, basis, no Legs, and a registered Entity where retained; economic support typed, only earned revenue carries a `revenue_source`, no authored Object-level support |

> **0 violations of implemented validation rules.**

That statement is not a claim that the Coding Manual was followed. Most Coding Manual rules are judgements about evidence and are not machine-checkable; the validator's own docstring says so.

Rules that **changed the data** rather than confirming it: R2b (2 records), R8 (47 pointers), R9 (3 attributions), R10 (1 mis-referenced support on `F-10`), R13 (an `independent_evidence_basis` added to every `existence` relationship), R15 (5 deployment classes), R17 (8 derivation bases), R18 (7 time bases). Two rules were themselves corrected during the run: R17 was exempting nothing and demanded a basis for states that assert nothing (`unresolved`, `not_applicable`); R6 (in v2) had forbidden `terms` on a conventional source.

---

# P. P-01 – P-05

| Decision | Status | Evidence |
|---|---|---|
| **P-01** Vehicles-first, subject to canonical qualification; Mechanisms explain Vehicle economics unless they independently qualify | **Supported with caveat** | 4 qualified Vehicles of 12 Objects. Mechanism relationships typed on 8 Objects. **Zero qualified Mechanisms in three pilots** — but the Mechanism path encodes end to end with no architectural change (§C). The caveat is evidence coverage: the Mechanism population is in `enabler_markets_register`, outside this repository |
| **P-02** Distinguish currently accessible/investable from other active, closed/completed and failed/terminated | **Supported** | Five independent lifecycle dimensions populated for all 12 Objects; UX buckets derived downstream only. `F-108` is raising, deploying and unclosed at once. `investor_accessibility: not_applicable` on 3 Objects for 3 different reasons. Failed/never-realised lives in `rejected_candidates` with an evidenced negative finding |
| **P-03** Return/revenue source as a core V1 dimension; distinguish structures that finance Nature from those whose return is generated by Nature-related payments | **Supported with caveat** | Three-part model (§G). 10 of 12 Objects carry ≥1 economic support entry; 2 carry ≥2; `mixed_economics` derived. The caveat is §Q: the *investor-return* half is answerable as a state, not as an allocation, and after the §E correction only one Object carries a substantive positive attribution |
| **P-04** Hank 2×2 is analytical, not a launch dependency; records not forced into quadrants | **Supported** | Legacy `anchor`, `quadrant`, `mismatch`, `nature_thesis`, `market_role`, `enabler_ref`, `scope` confined to `legacy_snapshot`, enforced by R7. No quadrant is derived anywhere |
| **P-05** V1 focuses on financial structures that channel capital into Nature | **Supported** | Implemented as CM-01 without redefining B1 (§B). 3 operator records left the Object population; 1 distinct financing structure found. The data model does not prevent later extension to project or company finance: an operating company is already a first-class Entity with its own observations |

---

# Q. P-03 — the Product answer

> **Can Minimum V1 meaningfully answer "Where does the financial return actually come from?"**

**Yes, as three separate answers at three different evidence levels. They must never be presented as one.**

### What can be answered

**(a) What economically supports the structure — yes, at good granularity.**
10 of 12 Objects carry at least one typed economic support relationship; 2 carry two. Each carries its own payer, payment object, binding instrument and realisation state. Crucially, the model now distinguishes **earned revenue** from **non-return support**, so a philanthropic structure is not reported as having revenue.

**(b) How capital providers receive return — yes, as a form.**
9 of 12 Objects carry an `investor_return_form`.

**(c) How (a) supports (b) — as a STATE, never as an allocation.**
Of 10 attribution entries: 1 `attributable_to_multiple_engines_allocation_undisclosed`, 3 `supported_by_general_vehicle_economics`, 1 `not_applicable`, 5 `unresolved`. **Zero specific-engine attributions survive the §E discipline.**

### At what evidence level

Medium at best. 137 of 176 evidence pointers are `record_level_only`; only 8 pointers in the entire pilot support `high` confidence, all with `explicit` linkage. Return expectation is `unresolved` on 13 of 15 capital relationships and `market` appears **zero** times.

### What remains unresolved

Whether any specific engine funds any specific return — in every pilot Object. The honest reading is that this corpus records **what a structure earns** far better than **what an investor is paid out of**.

### What Product must NOT claim

1. **Not** that a Vehicle's return "comes from" a source because that is the only source observed. That inference was made three times in v2 and has been removed.
2. **Not** any Nature-attributable share of a Vehicle's return or capital (F7.7).
3. **Not** a single per-record "return source" value. Legacy `nature_thesis` is one and it is wrong on `F-37`.
4. **Not** that a grant-funded structure has revenue. `support_type` prevents it structurally.
5. **Not** `return_source_traceable` as a public field — withdrawn, internal only.

### What Product CAN ship

> For a documented Vehicle: which economic support relationships exist, whether each is earned revenue or non-return support, who pays for each, what each is paid for, what binds it, whether it is prospective, contracted or realised — **and, per Vehicle, what the evidence permits saying about how those relationships support investor return, including "undisclosed" and "not established" as first-class answers.**

`F-37` is the reference output: *engines Timber + Carbon; investor return fund distribution; relative contribution undisclosed.*

---

# R. Independent red-team findings closure

| # | Issue | Classification | Status | Fix | Affected records | Remaining limitation | Freeze relevance |
|---|---|---|---|---|---|---|---|
| 1 | Record-level confidence cap stated but violated | CODING MANUAL ISSUE → now enforced | **Closed** | R8 added; 47 occurrences corrected (45 down, 2 legitimately upgraded) | F-134, F-04, F-10, F-37, F-97, F-128, F-121, F-118 | Only 8 of 176 pointers can support `high` — a corpus limit, not a model limit | Not blocking |
| 2 | `attributable_to_specific_engine` inferred from a single observed source | METHODOLOGICAL DECISION → resolved in the Coding Manual | **Closed** | CM-52 + R9; all three re-audited and downgraded | F-134, F-04#MSLF2, F-108 (+F-116 via §M) | Only 1 substantive positive attribution survives in the pilot | Not blocking |
| 3 | Validator checked syntax, not semantics | VOCABULARY / ENGINEERING ISSUE | **Closed** | 11 semantic rules added (R2b, R9–R18) and 1 structural (S6) | all | Semantic checks cannot verify evidence judgements | Not blocking |
| 4 | Operator/Vehicle boundary undecided | METHODOLOGICAL DECISION → settled by P-05 | **Closed** | CM-01 (`PS`); 4 records tested | F-72, F-94, F-97, F-82 | Corpus consequence for the other 19 operator records deliberately not projected | Not blocking |
| 5 | No positive Mechanism path ever exercised | EVIDENCE GAP | **Closed as far as the model is concerned** | `F-07` tested end to end; **no architectural change required** | F-07, F-114 | No qualifying Mechanism exists in the available corpus; the population is in a register outside this repository | Not blocking |
| 6 | Blanket `not_applicable` Payer on all deployments | CODING MANUAL ISSUE | **Closed** | CM-40 + R15: four deployment classes; F11 boundaries; `upstream_payer_leg` | F-10, F-121, F-108, F-116, F-128 | Two of four deployment classes are unexercised by the pilot | Not blocking |
| 7 | Payment Object cardinality | VOCABULARY / ENGINEERING ISSUE | **Closed** | CM-74: single-valued by default | F-121 | — | Not blocking |
| 8 | Payer Benefit lacks a value for philanthropic payers | EVIDENCE GAP (reclassified from vocabulary) | **Closed** | CM-75: never infer; `unknown` is correct here; `other_evidenced` + verbatim basis where evidenced | F-121 | E9's vocabulary is untested against an evidenced philanthropic benefit | Not blocking |
| 9 | `class_identified` boundary and the `class_confidence` stopgap | CODING MANUAL ISSUE | **Closed** | CM-20: four levels; `class_basis` mandatory; `asserted_classes`; stopgap now a validation error | F-108 (+ every class endpoint) | — | Not blocking |
| 10 | Ecosystem-service vs biodiversity separator | EVIDENCE GAP | **Definition closed; empirically untested** | CM-68/69 frozen; `F-108` stress-tested | F-108, F-116 | The pilot contains no evidenced ecosystem-service payment; first real test is at migration | Not blocking |
| 11 | Time-sensitive / ex-post Payer | METHODOLOGICAL DECISION → resolved for V1 | **Closed** | CM-76 + R18: `time_basis`; full events architecture to backlog | F-10 (+6 blocks) | No event history; phases only | Not blocking |
| 12 | E11 `realised` vs `operating` mapping | CODING MANUAL ISSUE | **Closed** | CM-64: explicit mapping; `operating` restored as a derived Object state | all | 0 Objects are `operating` — a corpus fact | Not blocking |
| 13 | Funding vs earned revenue conflated in one vocabulary | METHODOLOGICAL DECISION → resolved | **Closed** | `support_type` / `revenue_source` split; S6 | F-121, F-116, all | `non_return_public_funding` unexercised after the F-116 correction | Not blocking |
| 14 | F-116 D4 cross-level qualification | CODING MANUAL ISSUE (record-level outcome) | **Closed** | CM-14; qualification → unresolved; relationships moved to `cross_level_observations` | F-116 (+F-82#fund-i, same shape) | F-116 may qualify once its own agreements are evidenced | Not blocking |

**14 of 14 red-team findings closed.** None is an ARCHITECTURAL CONTRADICTION.

---

# Pilot v3 metrics

**Denominators: 12 canonical Objects (10 from the original 12 legacy records, 2 from the 4 v3 additions), plus 4 rejected/entity-only outcomes. Never extrapolated.**

### Objects by qualification outcome (n=12)

| Outcome | Count | Records |
|---|---:|---|
| Qualified **Vehicle** | **4** | `F-10`, `F-37`, `F-128`, `F-121` — all from the original 12 |
| Qualified **Mechanism** | **0** | — |
| Non-qualifying candidate (in the Object space) | 0 | — |
| Unresolved | **8** | `F-134`, `F-04#MSLF2`, `F-116`, `F-114`, `F-108`, `F-122`, `F-82#fund-i`, `F-07` |

Outside the Object space: 1 rejected candidate (`F-118`), **3 entity-only operator outcomes** (`F-97`, `F-72`, `F-94`).

From the **4 v3 additions**: 2 Objects, both `unresolved`; 2 entity-only; 0 qualified.

### B2 condition states (n=12 each)

| Condition | met | not_met | unresolved |
|---|---:|---:|---:|
| B2.1 | 9 | 0 | 3 |
| B2.2 | 7 | 0 | 5 |
| B2.3 | 5 | 0 | 7 |
| B2.4 | 11 | 0 | 1 |

### Relationships (44 Legs)

`capital_in` 15 · `revenue_in` 14 · `capital_return` 7 · `capital_deployment` 5 · `contractual_term` 2 · `risk_cover` 1. Third-party Legs 6.
Nature Relationship: `none` 23, `existence` 14, `unclear` 5, `terms` 2.
Realisation: `contracted` 15, `prospective` 14, `unresolved` 8, `realised` 7.
Conditionality: `unresolved` 20, `none` 14, `performance` 9, `risk_event` 1.

### Coverage

| Measure | Result | Denominator |
|---|---|---|
| Entities-only operator cases | **3** | 4 operator records tested |
| Capital Provider | `identified` 8 · `class_identified` 2 · `unknown` 5 | 15 `capital_in` Legs |
| Return expectation | `unresolved` 13 · `concessional` 1 · `none` 1 · **`market` 0** | 15 `capital_in` Legs |
| Economic support | ≥1 entry on **10 of 12** Objects; ≥2 on **2 of 12** | 12 Objects |
| — by `support_type` | `earned_revenue_or_payment` 11 · `philanthropic_grant` 1 | 12 entries |
| — by `revenue_source` | `land_resource_production` 3 · `carbon_payment` 3 · `biodiversity_payment` 3 · `credit_service` 1 · `ecosystem_service_payment` 1 | 11 earned entries |
| Investor-return form | ≥1 entry on **9 of 12** Objects | 12 Objects |
| Return attribution | `unresolved` 5 · `supported_by_general_vehicle_economics` 3 · `multiple_engines_allocation_undisclosed` 1 · `not_applicable` 1 · **`specific_engine` 0** | 10 entries |
| Payer | 20 blocks on 12 Objects; **12 substantive** on 8 Objects. `not_applicable` 8 · `identified` 5 · `unknown` 4 · `class_identified` 3 · **`none` 0** · **`self` 0** | |
| Payment Object | known **11 / 12** | 12 substantive blocks |
| Payment Driver | known **5 / 12** | 12 substantive blocks |
| Payer Benefit | known **7 / 12** | 12 substantive blocks |
| Binding Instrument | known **8 / 12** | 12 substantive blocks |
| Payer blocks with a `time_basis` | 7 | 12 substantive blocks |
| Nature-Market relationships | 9 entries on **8 of 12** Objects; `unclear` 5 · `creates_or_organises` 2 · `occurs_through` 1 · `contextual_enabling_only` 1. **`is_canonical_mechanism` 0** | 12 Objects |
| **Observation-level evidence** (`explicit`) | **28 of 176** (16%) | 176 pointers |
| **Record-level-only evidence** | **137 of 176** (78%) | 176 pointers |
| `absent` linkage | 11 of 176 | 176 pointers |
| Confidence | medium 141 · low 27 · **high 8** (all `explicit`) | 176 pointers |
| Realised qualifying Nature payments received | **0 of 7** `existence` `revenue_in` relationships | |
| Objects in state `operating` (E11) | **0 of 12** | 12 Objects |

Also: 21 monetary Amounts · 9 non-monetary Quantities · 3 price observations · 2 entity observations · 3 asserted-class observations · 2 cross-level observations · 1 designated allocation · 2 evidence-backed negative findings · 48 named unresolved items.

---

# Final issue classification

### ARCHITECTURAL CONTRADICTION
**None.** The v2 architecture absorbed P-05, the D4 re-audit, the F-128 merge, a Mechanism end-to-end test, four deployment classes, F11 boundaries, time-indexed Payers and the support/revenue split without a single structural change. Every v3 correction was a discipline, vocabulary or record-level change.

### METHODOLOGICAL DECISION
1. **Does a qualifying designated allocation pull a large generalist vehicle into the corpus, or does B7 need a scope rule?** (`F-128`.) Recorded on the Object; B7's own distinctness requirement is applied and the allocation bound is explicit. Resolve during migration, when more allocation cases exist.
2. **Is `F-114`'s programme a Mechanism, or are the qualifying Objects the winning suppliers?** Purely evidentiary; A4 points at the suppliers, who would themselves be operating companies under P-05.
3. **Does a dedicated Nature mandate constitute a B7 allocation without evidence of what is financed?** (`F-134`.)

### CODING MANUAL ISSUE
4. `non_return_public_funding` and two deployment classes are defined but unexercised — first use at migration.
5. Materiality language (`F-37`'s "floor"/"upside") is preserved as a labelled field; a controlled vocabulary is not designed.

### VOCABULARY / ENGINEERING ISSUE
6. Entity deduplication, aliasing and entity-level history.
7. `commercial_operating_revenue`, `asset_appreciation`, `fee_revenue`, `interest`, `dividend`, `exit_proceeds` remain defined-but-unexercised and are deliberately not frozen.

### EVIDENCE GAP
8. No qualifying Mechanism in the available corpus; the Mechanism population is in `enabler_markets_register`, outside this repository.
9. No evidenced ecosystem-service payment; the separator is defined but empirically untested.
10. Zero realised qualifying Nature payments; zero `operating` Objects; `continuing` never used.
11. 78% of evidence pointers cannot name their source; observation-level provenance does not exist in the legacy input.
12. Return expectation unresolved on 13 of 15 capital relationships.

### PRODUCT / UX ISSUE
13. How the Explorer renders `unresolved` — as a blank cell or as "not established, here is what is missing". With `closure` almost entirely unresolved, `market` return expectation at zero and 8 of 12 Objects unresolved, this determines whether the product reads as rigorous or as broken. Product's call, not methodology's.
14. How the Explorer communicates the P-05 financial-structures scope, given that recognisable operators such as Chestnut Carbon and GreenCollar are Entities rather than browseable Objects.

---

# FREEZE MINIMUM V1 MODEL

No architectural contradiction was found. All 14 independent red-team findings are closed. The remaining issues are evidence gaps, unexercised vocabulary, record-level outcomes, one allocation-scope methodological question that the model represents faithfully either way, and two Product display questions. None of these is a reason to run Pilot v4.

The architecture has now survived three iterations and 16 hostile records, including a Product-scope change (P-05) that removed three records from the Object population, a merge, a split, a Mechanism test and a full evidence-discipline correction — with **zero structural changes** at v3.

## Before full migration

Genuinely required before a 134-record staging migration can start:

1. **Freeze the Minimum V1 Model and the Coding Manual** as v1.0 canonical Data Model inputs, and version them.
2. **Promote the validator to a migration gate** — it must run on every staged record, and a record with violations does not enter staging.
3. **Decide the B7 allocation-scope question** (METHODOLOGICAL DECISION 1). It changes how many generalist vehicles enter the corpus and should not be decided record-by-record by whoever codes first.
4. **Resolve the enabler-register question**: the Mechanism population is in a file outside this repository. Either import it as a second immutable legacy input or declare V1 Mechanism coverage out of scope explicitly. Leaving it implicit means P-01's Mechanism limb is untestable at migration.
5. **Write the migration QA protocol**: which fields require a second reader, and the rule that `qualification` is never authored.
6. **Record the P-05 corpus consequence once, deliberately** — how many of the 23 `market_role: operator` records leave the Object population — as a migration finding with its own denominator, not as an extrapolation from this pilot.

## During full migration

Expected to resolve record-by-record through evidence review and human QA:

- The first evidenced **ecosystem-service payment**, which is the real test of the CM-68/69 separator.
- The first evidenced **`non_return_public_funding`** support relationship and the two unexercised deployment classes.
- The first **`operating`** Object (a realised qualifying payment) and, eventually, the first `continuing` one.
- Whether `F-116`, `F-82#fund-i` and `F-108` qualify once their own agreements are re-read.
- Whether the remaining `unclear` Nature Relationships resolve (`F-10`'s variable coupon is the important one).
- Payment Driver coverage, currently 5 of 12 — the field most likely to improve with targeted source re-reads.
- Vocabulary values reaching first use, added when evidenced.

## Backlog

Non-blocking:

- **Events / history architecture.** `time_basis` is the minimum V1 treatment; full observation history is what "track change, not merely state" eventually needs.
- Entity deduplication, aliasing, entity-level history.
- A controlled materiality vocabulary.
- Analytical protocols: aggregation, denominators, coverage ratios, and an explicit blended-finance protocol if that analysis is ever wanted (there is deliberately no `blended` field).
- Explorer display of unresolved states and of the P-05 scope boundary.
- Anchor Matrix as a derived view, if Product wants one — no derivation rule exists and none is implied.
