# V1 Coding Manual — v1.0

```
STATUS: FROZEN — internal v1.2
```

**Version:** internal v1.2, 2026-09-01 — operative B2.4 Mechanism-inapplicability and class/path-specific R1 revision tracking `MINIMUM_V1_MODEL_v1.0.md` internal v1.2. v1.0 was frozen 2026-08-26 by Product HQ decision **P-06** and is not reopened; the filename retains `_v1.0` so existing references resolve.
**What changed in v1.2:** CM-04/CM-05 and the Mechanism guidance now permit B2.4 `not_applicable` only after the positive R12M Mechanism rule passes. Vehicle P-16/R12 and all other B2 state permissions remain unchanged.
**Supersedes:** candidate v0.3 (Pilot v3, `3ffa38e`), v0.2 (Pilot v2)
**Governed by:** Product Brief v1.3 FINAL → Methodological Constitution v1.6 → `governance/PRODUCT_DECISIONS.md` through the approved B2.4 Mechanism decision → `MINIMUM_V1_MODEL_v1.0.md` internal v1.2
**Enforced where machine-checkable by:** `database/schema/v1_migration_gate.py`
**Worked cases:** `database/staging/v1_pilot_reencoded.yaml` (16 legacy records)

**Change control:** v1.0 changes only through explicit versioned revision, as set out in `MINIMUM_V1_MODEL_v1.0.md`. A coder who finds a case this manual does not cover records the gap on the record (CM-97) and raises it; they do not extend the manual in flight. Superseded rules are marked superseded, not deleted.

## Classification of every rule

| Tag | Meaning |
|---|---|
| **CI** | Direct constitutional implementation — the Constitution says this |
| **PS** | Product-scope implementation — a Product Decision applied operationally; it constrains where V1 looks and may **not** redefine canonical methodology |
| **DMC** | Data Model convention — a choice the Constitution leaves open; changeable by engineering decision |
| **DAR** | Derived analytical rule — a classification produced by applying the model |
| **UMI** | Unresolved methodological issue — proposed, **not adopted** |

**A Data Model convention must never be presented as methodology, and a Product-scope rule must never be presented as a change to B1 or B2.**

---

## 1. Vehicle vs Entity under P-05

**CM-01 — Operating companies are Entities by default.** `PS`
Company-level equity, VC, PE, ordinary corporate financing, working capital and company revenue do not by themselves place an operating company in the V1 Object population. A **distinct financing structure** associated with a company — fund, facility, SPV, bond, dedicated raise, project-financing structure — is a candidate Object where canonical **B1/B2** are satisfied. Product does not prescribe the legal form; B1/B2 remain governing.
*Worked cases:* `F-72` (KKR 49%/$100m and OTPP majority = company equity → Entity), `F-94` (one credit sale, no capital side → Entity), `F-97` (Kimmeridge-backed developer → Entity), `F-82` (**Wild Capital Fund I, closed 2026 → new Object**).
*Note:* v2 recorded this as UMI. P-05 settled the Product-scope half; the canonical half is unchanged.

**CM-01a — An operating company that leaves the Object population is retained as an Entity.** `DMC`
Disposition `entity_retained_leaves_object_population` in `rejected_candidates`, with the rejection rule, the full B2 assessment at rejection, and any observations worth preserving. The company remains available as a Leg counterparty.
*Worked case:* `F-97`'s B8 reasoning about the FSC biodiversity verification is preserved in `preserved_observations` so it is not lost when the record leaves.

**CM-01b — Do not optimise for retaining legacy records.** `PS`
Three of four operator cases tested left the population. That is P-05 working. Do not extrapolate the ratio to the 23 legacy `market_role: operator` records.

---

## 2. Mechanisms

**CM-02 — A Mechanism is a rule-system, not a transaction.** `CI`
B1 requires a *system of rules* under which money passes between third parties. A single procurement round, auction or offtake package is not a Mechanism merely because money passed. Repeatability, rule set and governance must be evidenced.
*Worked cases:* `F-114` (auction with three named winners; `object_class: unresolved`), `F-07` (named Sustainable Commodities Conservation Mechanism; rule set, governance and repeatability all unevidenced; `unresolved`).

**CM-02a — Do not weaken B1 to produce a positive test.** `CI`
Where no sufficiently evidenced Mechanism exists, report an **evidence / test-coverage gap**.
*Historical pilot outcome:* zero qualified Mechanisms across three pilots.
The former statement that the Mechanism path encoded end to end without a
representation change is superseded by internal v1.2: an empirically
qualified Mechanism requires the governed B2.4 `not_applicable` state.

**CM-02b — A Mechanism uses B2.4 `not_applicable` only after a positive
applicability determination.** `CI` (R1A, R12M)
Require all of the following: B2.1--B2.3 `met`; the same common rule
system evidenced as organising the qualifying B2.3 path; a positive
inapplicability basis; the same resolvable qualification support; and
structurally valid evidence. A Mechanism label, missing `vehicle_entity`,
Vehicle-R12 exemption or lack of contrary evidence is never enough.
Where the organising role or its evidence is insufficient or conflicting,
record `unresolved`; never manufacture `not_applicable`.

**CM-03 — A platform writing its own rulebook is not yet a Mechanism.** `CI`
B3 excludes a proposed asset class on its own. `F-122`.

**CM-03a — P-05 does not remove B1's Mechanism limb.** `PS`
A record that fails the Vehicle limb under P-05 is not thereby rejected if a Mechanism limb remains open. `F-122` stays an unresolved Object rather than becoming a rejected candidate.

**CM-03b — An imported enabler record is a candidate, not a Mechanism.** `PS` (P-08)
`database/legacy/enabler_markets_register.yaml.md` is a second immutable legacy input. Import does not imply qualification, and the register's own `regime_type`, `anchor`, `manufactures` and `status` fields govern nothing. A record enters the Object population only where canonical B1/B2 are satisfied on evidence, and CM-02a still forbids weakening B1 to produce a positive test.
The register is a **documented register, not a census** of Nature market regimes. Its coverage boundary is stated wherever its contents are counted or displayed.

**CM-03c — `enabler_ref` is lineage, never evidence.** `CI`
A cross-reference from a funds record to an enabler record does not make `canonical_status` anything other than `unresolved`. The referenced record existing in this repository changes nothing: what would change it is evidence of a rule system, repeatability and governance.
*Worked case:* `F-128`'s `E-02` reference to UK Biodiversity Net Gain stays `unresolved` after the import.

---

## 3. B2 coding

**CM-04 — Assess four conditions independently, then derive by governed
Object path.** `CI` (validation R1, R1A, R12M)
A Vehicle qualifies only with B2.1--B2.4 all `met`. A Mechanism qualifies
only with B2.1--B2.3 all `met`, B2.4 `not_applicable`, and a passing
positive Mechanism-applicability determination. `not_applicable` never
counts as `met` and is not authorised for any other B2 field/Object/path.

**CM-05 — Absent, insufficient or conflicting evidence is `unresolved`,
never `not_met` or `not_applicable`.** `CI`
*Pilot:* `not_met` appears zero times in the Object space. The only `not_met` values sit on rejected candidates where a rule or a named source affirmatively establishes them.
`not_applicable` is a positive rule-applicability conclusion, not an
evidence state available to a coder by convenience.

**CM-06 — `b2_1` and `object_class` must agree.** `DMC` (R2)

**CM-07 — `b2_1` is not existence.** `DMC`
B2.1 asks whether the structure is identifiable; whether it has been constituted is `lifecycle.existence`. `F-116` and `F-82#fund-i` both carry `b2_1: met` with unresolved economics.

**CM-08 — `b2_3` met requires `b2_2` met.** `CI` (R2b)
The object of a relationship cannot be assessed where the relationship is not established. *v3 correction:* `F-116` and `F-108` both carried `b2_3: met` above an unresolved `b2_2`.

**CM-09 — Every met condition names its support.** `DMC` (R10, R11, R12)
`qualification_support` references the Legs or the designated allocation that carry the condition. ~~B2.3 does **not** require an existence/revenue Leg where qualification validly arises through a designated allocation or a contractual term.~~ — **contractual-term limb SUPERSEDED v1.1, 2026-08-27** (Product HQ; `MINIMUM_V1_MODEL_v1.0.md` change control, v1.1 entry). B2.3 met is carried by an `existence` support **or** a designated allocation, and by nothing else. A `contractual_term` does not carry B2.3 **by itself**; it remains first-class evidence of design, obligation, terms or binding, and is recorded rather than discarded.

**CM-10 — No circular qualification.** `CI` (R13)
A relationship is never labelled `existence` because the Object is already classified as qualifying. Every `existence` relationship carries an `independent_evidence_basis` stating what evidences it independently of the qualification conclusion.

**CM-11 — Record which condition blocks, and whether it is research or methodology.** `DAR`
"Fails B2.1 for want of a financing structure" and "B2.2 unresolved pending a source re-read" are different situations.

---

## 4. Object boundary

**CM-12 — D2 places an Object where an external counterparty transacts AT A DISTINCT STRUCTURE.** `DMC`
An asset or activity inside a vehicle, with no capital and no separate legal counterparty, is not a separate Object.
*v3 correction:* Pilot v2 split `F-128` into a habitat-bank Object and a trust Object. Every Leg endpoint was already the trust. Merged into one Object — the trust — with the habitat bank as a designated allocation and a Nature activity within it.
*Confirmed at freeze:* P-07's boundary test reaches the same place from the other direction — the habitat bank is not a narrower **financing** boundary (CM-28a, CM-28b), so there was nothing to split off.

**CM-13 — Economic analysis stops at the Object boundary.** `DMC`
> Economic analysis stops at the economically relevant Object boundary unless a lower-level relationship is itself represented and evidenced as a relevant canonical Object or relationship.

A credit fund's revenue source is `credit_service`, not its borrowers' operating sales, commodity sales or their customers' payments. Otherwise Follow the Money becomes an unlimited incidence chain.
*Consistency:* D2, D3 (no automatic transitive look-through), E2 by analogy, P-03.
*Worked case:* `F-134`. v2 coded `conventional_operating_revenue` — that was the look-through.

**CM-14 — D4 is not generic look-through.** `CI`
D4 permits a cross-level relationship where contractual terms **at one level explicitly reference** Nature activity or performance **at another**, and the relationship is necessary to establish qualification or represent the qualifying economics, limited to exactly the evidenced cross-level fact. "Necessary to make the Object qualify" is not the test.
*v3 correction:* `F-116` imported beneficiary agreements and a public cost-share from a lower-level record. There is no evidenced cross-level contractual reference; the terms and the Nature activity sit at the same level. Removed to `cross_level_observations`; qualification fell to unresolved. **A record-level outcome, not a model defect.**
*Permitted case:* `F-10` — the bond's own terms explicitly reference CRUs generated at project level. Representation is limited to that fact.

**CM-15 — Multiplicity in both directions.** `DMC`
One legacy record may yield several Objects, one Object, or none. Lineage back to the legacy record is always preserved.

---

## 5. Entity resolution and classes

**CM-16 — Only named entities enter the registry.** `DMC`
**CM-17 — Represent the legal entity separately from the Object.** `CI`
**CM-18 — Two Objects may share one Entity.** `DMC`
**CM-19 — Roles are never stored on Entities.** `CI` (D1). An `intermediary` on a Leg is never the Payer (E2).

**CM-20 — Four levels of counterparty knowledge.** `DMC` (resolves v2's UMI CM-14)

| Level | Test |
|---|---|
| `identified` | a named Entity independently evidenced in the relationship |
| `class_identified` | **independent evidence establishes that members of the class actually participate**; mandatory `class_basis` |
| asserted / target class | a sponsor or interested party claims intended buyers, payers or investors, without independent evidence → endpoint is `unknown`, the claim is recorded in `asserted_classes` |
| `unknown` | evidence does not establish identity or class |

A statutory duty constitutes a class (`F-128`: developers under the BNG duty). A published private standard constitutes a class (`F-07`: companies under RSPO remediation obligations). A sponsor's target list does not (`F-108`).
**The `class_confidence` stopgap is forbidden** and is a validation error. It hid the distinction rather than expressing it.

**CM-21 — Naming an evidenced counterparty is not manufacturing granularity; asserting an unevidenced amount is.** `DMC`
`F-04`'s four named investors are four Legs with null amounts; `F-114`'s three named winners are three Legs each with its own clearing price.

---

## 6. Leg creation and qualification-support representation

**CM-22 — Every Leg is Entity → Entity, associated with an Object.** `CI` (R4)
**CM-23 — Create a Leg only for the representational purposes in C5**, plus deployment and qualifying contractual terms. Not costs, fees, opex or internal transfers. *Consequence to keep visible:* commercial viability is structurally outside what the model can establish.
**CM-24 — A Leg with no amount is a complete Leg.** `CI` (D5)
**CM-25 — Third-party Legs need no exception.** `DMC` (`third_party_leg: true`)
**CM-26 — An allocation is not a Leg.** `CI` (B7) — `designated_allocation` on the Object, or `allocation_rule` on a deployment Leg. Where the allocation carries qualification, its scope is governed by CM-28a.
**CM-27 — A market label is never a Leg.** `CI` (D6)

**CM-28 — Qualification may be supported by something other than a Leg.** `DMC`
Where a Leg is not the appropriate representation — a designated allocation, ~~a contractual term~~ (**contractual-term limb SUPERSEDED v1.1, 2026-08-27**; a contractual term is recorded as evidence but does not carry qualification on its own) — the support is referenced directly. `F-128` qualifies through a designated allocation plus a unit-sale relationship plus a covenant. Where the support is an allocation, CM-28a applies before qualification is derived.

### 6.1 Allocation scope (P-07)

**CM-28a — An allocation qualifies at the narrowest identifiable financing boundary.** `PS` (P-07, R19)
> A designated Nature allocation may establish qualification only at the narrowest identifiable financing boundary to which that allocation is economically and evidentially attributable. It does not by itself pull a broader generalist Vehicle into scope where the Nature allocation can be represented as a distinct sub-structure, sleeve, facility, programme, mandate or other bounded financing component.
>
> Where no narrower financing boundary is identifiable, the parent Vehicle may qualify, but the Nature allocation must remain explicitly bounded.

Run the test on every `designated_allocation` and record it in `allocation_boundary`, **including when the answer is no**:

| `narrower_financing_boundary` | Consequence |
|---|---|
| `identified` | that structure is the Object; the parent is not pulled in by the allocation. `narrower_boundary_object_uid` is mandatory and must resolve. |
| `not_identifiable` | the parent Vehicle may qualify; the allocation stays explicitly bounded |
| `unresolved` | qualification through the allocation is **not available** at the parent level. Do not default upward — the allocation may not appear in `qualification_support` until the boundary is settled. |

*Worked case:* `F-128` → `not_identifiable`. The habitat bank has no capital of its own and no separate legal counterparty; every Leg endpoint is already the trust. The trust qualifies and the allocation stays bounded. **The negative result is the precedent:** the test is recorded whether or not it produces a narrower structure.

**CM-28b — Finding a narrower boundary needs the same evidence as any other Object.** `CI`
CM-28a is not look-through and not a licence to invent a sub-structure in order to avoid qualifying a parent. D2 governs: an Object sits where an external counterparty transacts at a distinct structure. An asset, a site, a project or an activity with no capital of its own and no separate legal counterparty is **not** a financing boundary. D3, D4 and CM-13 are unchanged in both directions.

**CM-28c — No Vehicle-level capital, AUM, revenue or return is attributed to Nature without separate evidence.** `PS` (P-07, R20)
An allocation's `monetary_amount` carries `economic_type: designated_allocation` and nothing else. Manager AUM, manager assets and total vehicle size are never recorded as an Object amount, and an undisclosed allocation is `value: null` — not a stand-in figure and not the parent's number. The record states in terms what the allocation may never be read as (`bounded_scope_note`).
*Worked case:* `F-128` — the manager's $662bn AUM appears nowhere as an amount; the trust's allocation to the asset is `null` because it is not disclosed.
*Downstream:* Research & Analysis and Website & UX must not present a qualifying allocation as evidence of the parent vehicle's size, capital or returns.

---

## 7. Nature Relationship

**CM-29 — The four states.** `CI`
**CM-30 — Conventional revenue stays `none` inside a qualifying Object.** `CI` (B4/B5, R6)
**CM-31 — A certification or sustainability attribute creates neither a Leg nor `terms`.** `CI` (B8)
*Worked case:* `F-97` — FSC Verified Impact plus a ~30% market premium yields no biodiversity payment and `payment_object: carbon_outcome`. Preserved even though the record left the Object population.
**CM-32 — `none` and `unclear` are never merged for display.** `CI` (F7.5)
**CM-33 — Do not decide qualification through the Leg block.** `DMC`
Where B2.2 or B2.3 is unresolved, the corresponding relationship is `unclear`, not `existence`. Now backed by R13 (`independent_evidence_basis`) and R2b.

---

## 8. Capital Provider vs Payer

**CM-34 — Capital Provider is the `from_entity` of `capital_in` Legs, never an Object field.** `DMC`
**CM-35 — Capital provision and Payer identity coincide only under E5.** `CI`
**CM-36 — Never infer Payer from Capital Provider.** `CI`
**CM-37 — Capital type is a list.** `DMC`

**CM-38 — `blended` is not a canonical or derived classification.** `DMC` (v3, replaces v2's CM-31 derivation)
The Constitution requires concessional capital to remain distinguishable but defines no canonical blended-finance test. Preserve individual capital Legs, Capital Provider, capital type, return expectation and concessionality evidence. Legacy `capital: blended` is lineage only. Any blended-finance analysis requires an explicit analytical protocol.

**CM-39 — Return expectation requires evidence, not vehicle type.** `CI`
Forbidden inferences: "it is called a fund/bond, therefore market"; "the sponsor is PE, therefore market"; "the investor is a DFI, therefore concessional"; "the tranche is junior, therefore concessional".
*Pilot:* `market` appears zero times across 15 `capital_in` Legs. The single evidenced `concessional` comes from loan terms (`F-114`: ~1% p.a., 25 years, 5-year grace).

---

## 9. Deployment and Payer

**CM-40 — Deployment Payer treatment follows economic substance.** `DMC` (v3, replaces v2's blanket rule; R15)

| `deployment_class` | Payer |
|---|---|
| `ordinary_return_seeking_deployment` | `not_applicable` |
| `non_return_capital_funding_qualifying_activity` | **a Payer may exist** (E5) — the fact must not be lost because the transfer is operationally a deployment |
| `procurement_payment_in_substance` | classified by substance as a payment; not hidden inside deployment |
| `downstream_movement_of_identified_nature_payment` | `not_applicable` **plus a mandatory `upstream_payer_leg`** — never double-count, never create a second Payer |

*Worked case:* `F-121-L2` (fund → project holders) is downstream of the mécénat payment identified at `F-121-L1`.

**CM-41 — F11 aggregation boundaries.** `CI`
Where the same chain is observable at more than one point, each relationship carries `aggregation_boundary: at_entry | at_delivery` and an analysis declares one.
*Worked chain (`F-10`):* at_entry investors → issuer $225m; at_delivery issuer → developer ~$36m. Never summed. `F-10-L5` (a purchaser paying for an outcome) is a **different** chain, also at_entry, and not additive with the principal (F7.11).

---

## 10. Economic support vs earned revenue vs investor return

**CM-42 — Three questions, never merged.** `CI`/`DMC`
(A) what funds or supports the structure — `support_type`; (B) what revenues or payments the structure receives — `revenue_source`, only on `earned_revenue_or_payment`; (C) what supports return to capital providers — `investor_return` + `attribution`.

**CM-43 — A grant and earned revenue are never the same economic category.** `CI`
`support_type` values: `earned_revenue_or_payment`, `non_return_public_funding`, `philanthropic_grant`, `other_evidenced_support`. Only earned revenue carries a `revenue_source` (validation S6). A public view must never compare a grant with earned revenue as one category.

**CM-44 — Choose the revenue source by the object of the payment**, except for non-return funding, where the funding itself is the support. `DMC`
A carbon credit bought by a state-owned enterprise is `carbon_payment` with a public payer, not public funding.

**CM-45 — Multiple sources are multiple relationships; `mixed` is never authored.** `CI`
**CM-46 — No separate habitat/mitigation source.** `DMC`
**CM-47 — Add a vocabulary value when the evidence exercises it, not before.** `DMC`
**CM-48 — No authored Object-level support.** `DMC` (S6) — every `economic_support` entry references supporting relationships.

---

## 11. Investor return and attribution

**CM-49 — `investor_return_form` describes what the investor receives**, not the Object's revenue and not the instrument's mechanics. `DMC` (R14)
**CM-50 — `no_financial_return` is derived from the capital side.** `DAR`
**CM-51 — Absence of a capital-side record is `unresolved`, not `no_financial_return`.** `CI`

**CM-52 — `attributable_to_specific_engine` requires an evidenced or instrument-mechanic link.** `CI` (v3, R9)
> "No other engine evidenced" is not "no other engine exists."

Where only one source is observed and exclusivity or linkage is not established, use `supported_by_general_vehicle_economics` or `unresolved`.
*v3 re-audit:* all three v2 specific-engine attributions (`F-134`, `F-04#MSLF2`, `F-108`) were downgraded. None survives.

**CM-53 — Attribution sits per investor-return form, not per Object.** `DMC`
`F-10`: fixed coupon `supported_by_general_vehicle_economics`; variable coupon `unresolved`.

**CM-54 — `attributable_to_multiple_engines_allocation_undisclosed` is a complete answer.** `CI`
Not a gap. F7.7 forbids the percentage that would appear to fill it.

**CM-55 — Never manufacture percentages or causal allocation.** `CI`
**CM-56 — Attribution confidence describes the state, not the allocation.** `DMC`
**CM-57 — `return_source_traceable` is internal only.** `DMC` — a QA/coverage concept; never a public Product field.

---

## 12. Lifecycle, accessibility and the E11 mapping

**CM-58 — Five independent dimensions; no master enum.** `CI`
**CM-59 — Absence of closure evidence is not `open`.** `CI`
**CM-60 — A derived lifecycle value records its derivation basis.** `DMC`
**CM-61 — `scope_of_state` where a state applies to something narrower than the Object.** `DMC`
**CM-62 — Product UX labels are derived downstream, never stored.** `CI`
**CM-63 — Accessibility belongs to the level at which investors transact**, and `not_applicable` is a real state distinct from `closed_to_new_investors`. `CI`

**CM-64 — E11 terminology mapping.** `DMC` (v3, §13)

| Constitution E11 / G3 | Model | Definition |
|---|---|---|
| — | Leg `prospective` | no relationship established |
| **contracted** | Leg `contracted` | the payment relationship is contractually established |
| **operating** | **Object** `derived.qualifying_payment_state: operating` | ≥1 **realised qualifying** payment evidenced — an Object-level derived state |
| — | Leg `realised` | ≥1 payment or transaction evidenced on that relationship, qualifying or not |
| **continuing** | Leg and Object | realised across ≥2 periods |

Constitutional terminology is not silently replaced: `operating` exists, as a derived Object state. A realised **deployment** does not make an Object `operating`.
*Pilot:* two realised deployments; **no Object is `operating`**.

**CM-65 — A dated contract is `contracted`, whatever its term.** `CI` (F7.19)
**CM-66 — `not_realised` requires positive evidence under F12.** `CI`

---

## 13. Ecosystem-service vs biodiversity payments

**CM-67 — A payment for an ecological function can satisfy B2.3.** `CI` — settled; not escalatable.

**CM-68 — The separator is the object of the payment.** `DMC`

| | Payment object |
|---|---|
| **biodiversity payment** | biodiversity as such — a biodiversity state, habitat condition, species outcome, biodiversity unit or equivalent |
| **ecosystem-service payment** | an ecosystem-mediated service or function delivered to a beneficiary — water regulation, flood regulation, ecologically mediated wildfire-risk reduction |

**CM-69 — Ecological mediation must be evidenced.** `CI`
Generic resilience, avoided financial loss and risk reduction are **not** ecosystem-service payments unless ecological mediation is evidenced.
*Pilot outcome:* the pilot contains **no evidenced ecosystem-service payment**. The only candidate (`F-108`) fails at B2.2 — no contract, counterparty or term — before the separator is reached, and its `revenue_source` is retained provisionally at low confidence with a flag. The separator is defined and coded; it has **not** been empirically stress-tested. `UMI` on the empirical question, `DMC` on the definition.

---

## 14. Payer, Payment Object, Driver, Binding

**CM-70 — Payer blocks sit on `existence`, `terms` and `unclear` relationships only.** `CI` (R3)
On `terms`: `not_applicable`, no identity (C4). **On `none`: no payer block at all** — do not create one for schema completeness.
**CM-71 — Silence is `unknown`; `none` requires positive evidence.** `CI`
**CM-72 — Never infer Payer from legacy `anchor`.** `CI`
**CM-73 — E2's stopping rule is recorded where it does visible work.** `DMC`

**CM-74 — Payment Object is single-valued by default.** `DMC` (v3, §14)
Where separate payments exist for separate Nature objects, represent separate relationships. Multi-valued only where **one indivisible payment genuinely pays for several Nature objects**. One source sentence mentioning two things is not that.
*Worked case:* `F-121` resolves to `biodiversity_outcome`; carbon is named among delivered services but no separate carbon payment is evidenced.

**CM-75 — Payer Benefit is never inferred.** `CI` (v3, §15)
Reputation, ESG benefit, strategic benefit and social licence are not inferred. Tax or fiscal treatment may be represented where evidenced. Where the working vocabulary lacks an exact value, prefer `other_evidenced` plus a verbatim evidence basis over changing the Constitution.
*Worked case:* `F-121` → `unknown`. This is an **evidence gap, not a vocabulary gap**.

**CM-76 — Time-sensitive Payer claims carry a `time_basis`.** `CI` (v3, R18, E12)
`phase`, `effective_from` where evidenced, `relationship_state`, `payer_state`. A Payer identity is never frozen as timeless where the economics change after a trigger.
*Worked case:* `F-10` — investors bear the exposure at issuance; after verification the payer is the purchaser or the issuer. Two phases, neither collapsed.
Full event history is backlog, not V1.

---

## 15. Amount vs Quantity

**CM-77 — Monetary Amounts carry value, currency, economic_type, basis, period.** `CI`
**CM-78 — Non-monetary Quantities never carry a currency.** `DMC` (S4)
**CM-79 — Projections and expectations get their own types and are never aggregated with realised or committed amounts.** `DMC`
**CM-80 — `mobilised_capital` stays distinct.** `CI` (F8)
**CM-81 — `value: null` is valid.** `DMC`
**CM-82 — An observed transaction price sits on the Leg that produced it.** `DMC` (D6)

---

## 16. Negative findings

**CM-83 — Source silence is never a negative finding.** `CI` (F12, G4)
**CM-84 — A negative finding requires a protocol**: what was checked, result, verification (protocol, sources, as_of), uncertainty. `CI`
**CM-85 — Never create synthetic negative Legs.** `CI`
**CM-86 — Rejected candidates leave the Object space but stay traceable.** `CI` (B10)
Two dispositions: `rejected_no_entity_retained` and `entity_retained_leaves_object_population` (P-05 cases).

**CM-86a — A rejected candidate's disposition and basis reach generated public data.** `DMC` (P-09)
P-09 requires entity-only outcomes to stay discoverable, which is only implementable if the disposition, the rejection rule and the B2 assessment at rejection survive generation instead of stopping at staging. Write the rejection rule so that it supports the sentence *"No distinct financing structure established."* and nothing stronger. It is a statement about what the evidence establishes, not a verdict on the company.

**CM-86b — `unresolved` is written, never nulled.** `CI` (P-09, F7.5)
P-09 renders `unresolved` as **`Not established`**, so the state must exist to be rendered. Do not emit a null, do not omit the key, and do not normalise `none`, `unknown`, `not_applicable` and `unresolved` into one absence at generation. Where the unresolved element has a `basis`, that basis is what exposes the missing evidentiary element.

---

## 17. Evidence linkage and confidence

**CM-87 — Record linkage honestly.** `CI`
**CM-88 — `record_level_only` caps confidence at `medium`.** `CI` (v3, R8 — now enforced)
This rule existed in v2 as CM-71 and was violated 47 times in staging. Stating a rule in a manual is not the same as enforcing it; the lesson is that evidence-discipline rules need machine checks wherever they are machine-checkable.
**CM-89 — Confidence is never raised because a classification seems obvious.** `CI`
**CM-90 — Keep observation and interpretation apart.** `CI`
**CM-91 — A market-level claim attached to a record is evidence about the market.** `DMC`
**CM-92 — Legacy `confidence` is not carried to observations.** `DMC`

**CM-93 — Never describe validator output as proof that this manual was followed.** `DMC`
The only permitted phrasing is: *"0 violations of implemented validation rules."* Most rules here are judgements about evidence and are not machine-checkable.

---

## 18. Uncertainty and null semantics

**CM-94 — `none`, `unknown`, `not_applicable`, `unresolved` are distinct and never collapsed.** `CI` (F7.5)
**CM-95 — Fields are not filled for completeness.** `CI`
**CM-96 — Preserve legacy uncertainty qualifiers verbatim.** `CI`
**CM-97 — Record model pressure rather than resolving it silently.** `DMC`

---

## Index of unresolved methodological issues

Open at freeze:

| Rule | Issue | Owner |
|---|---|---|
| CM-02 / CM-69 | Is `F-114`'s programme a Mechanism, and are the qualifying Objects the winning suppliers? Purely evidentiary. | Methodology |
| CM-69 | Is `ecosystem_service_payment` genuinely distinct from `biodiversity_payment`? Defined and coded; **not empirically stress-tested** — the pilot contains no evidenced ecosystem-service payment. | Database & Schema, at migration |
| CM-28a | Does a dedicated Nature **mandate** constitute a B7 allocation at all where the evidence does not establish what is financed? (`F-134`) P-07 tells us where such an allocation would qualify; it does not tell us whether an undocumented mandate is an allocation. | Methodology |

Closed at freeze:

| Rule | Issue | Resolution |
|---|---|---|
| CM-28a–c | Does a qualifying designated allocation pull a large generalist vehicle into the corpus, or does B7 need a scope rule? (`F-128`) | **Closed by P-07** (2026-08-26): narrowest identifiable financing boundary, with the boundary test recorded on the record and the Vehicle-level attribution prohibition enforced by R19/R20. |
| CM-01 | Is an operating company a Vehicle? | Closed by P-05 (2026-08-25) on the Product-scope half; the canonical half is unchanged. |
| CM-20 | How many levels of counterparty knowledge, and where does `class_identified` stop? | Closed in Pilot v3: four levels, mandatory `class_basis`, `class_confidence` forbidden. |

Everything else in this manual is a direct constitutional implementation, a Product-scope implementation, a Data Model convention, or a derived analytical rule whose derivation is recorded on the data.
