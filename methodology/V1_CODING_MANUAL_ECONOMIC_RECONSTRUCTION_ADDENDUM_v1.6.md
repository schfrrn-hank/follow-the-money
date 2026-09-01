# V1 Coding Manual addendum — Economic Reconstruction

**Status:** APPROVED — normative Coding Manual addendum

**Version:** v1.6

**Approved by:** Product HQ, 1 September 2026

**Basis:** frozen Minimum V1 Model internal v1.2 and Coding Manual internal v1.2 under `BLK-E23-B24-NA-R1-001`

**Relationship to base manual:** applies together with Coding Manual internal v1.2 and supersedes it only where this addendum is more specific about the approved Economic Reconstruction concepts

**Constraint:** preserves the existing Object/Leg/Entity architecture and introduces no parallel state system

## Change record

Version v1.6 retains the v1.5 rules and adds the Product-HQ-approved
positive B2.4 Mechanism-inapplicability rule and class/path-specific R1
derivation. `not_applicable` is restricted to B2.4 on a positively
established Mechanism path and never counts as `met`. Strict Vehicle
P-16/R12 is unchanged.

Version v1.5 retains the v1.4 rules and adds the Product-HQ-approved
specific-engine return-attribution threshold. It also supersedes the
prior CM-53 worked-case conclusion for the prospective CRU-linked
variable coupon while preserving that historical disagreement in the
change record.

Version v1.4 retained the v1.3 rules and added the Product-HQ-approved
strict R12/B2.4 Vehicle entity-match and directional-participation rule.

Version v1.3 retained the v1.2 Economic Reconstruction rules and added the
Product-HQ-approved Batch-1 clarifications for Nature Relationship,
designated allocation and Mechanism identification.

Version v1.2 operationalised the Product-HQ-approved definitions of
Economic Source, material Nature value contribution, Financial Investor
Return, payment-to-return linkage, lifecycle evidence and negative
non-reliance claims.

It does not change Payment Object, Payer, Payment Driver, Binding,
qualification, Object boundaries or the frozen Object → Leg → Entity
architecture.

The following remain separate Database & Schema vocabulary questions:

- principal repayment within `capital_return`;
- ordinary loan/private-credit interest;
- equity dividend; and
- direct exit proceeds outside `fund_distribution`.

Existing values such as `coupon` and `fund_distribution` must not be
misused to close those gaps.

---

# R12 / B2.4 — Strict Vehicle test

For a Vehicle, code `b2_4: met` only where both requirements below are
independently evidenced:

1. **Entity match:** the established `vehicle_entity` is evidenced in
   the qualifying relationship or valid designated-allocation path that
   establishes B2.3. For designated allocation, it must be the evidenced
   Object-side entity through which the allocation is received,
   organised or intermediated.
2. **Directional participation:** separate evidence establishes that
   the Object receives, organises or intermediates that same qualifying
   relationship or designated-allocation path.

Apply `qualification-supporting relationship` narrowly here: only the
relationship or valid designated-allocation path that establishes B2.3
can supply the R12 entity match. An ordinary capital, financing,
guarantee, service or operational relationship supporting only another
B2 condition cannot do so.

Do not infer any of the following:

- identified `vehicle_entity` → R12 satisfied;
- R12 satisfied → B2.4 met;
- party to qualifying relationship → receives/organises/intermediates;
- B2.3 met → B2.4 met; or
- cited `qualification_support` → directional role established.

For a Vehicle, `b2_4: met` with `vehicle_entity: null` is prohibited as a
final V1 conclusion. During research or adjudication,
`vehicle_entity: null` may coexist with `b2_4: unresolved`. If the own
entity cannot be established, R12 cannot be established and B2.4 cannot
be met. Do not substitute structure-level participation for an
established own entity.

Apply P-13 independently to the qualifying Leg. Do not inherit or derive
its `nature_relationship` from B2.3.

---

# R12M / B2.4 — Positive Mechanism inapplicability

For a positively established Mechanism, code `b2_4: not_applicable` only
where all of the following are evidenced:

1. B2.1 is `met` under the common-rule-system test;
2. B2.2 and B2.3 are `met` on an eligible qualifying support path;
3. that same common rule system organises the qualifying B2.3 path; and
4. the B2.4 block records a positive inapplicability basis, the same
   resolvable support/path and structurally valid evidence for the
   Mechanism classification and organising function.

`not_applicable` means that P-16's Vehicle own-entity and party-side
directional-participation test has no semantic subject on this governed
Mechanism path. It is not `met`, not a waiver and not a response to
missing, insufficient or conflicting evidence.

Do not infer it from a Mechanism label, absent `vehicle_entity`, the fact
that Vehicle R12 does not execute, or lack of contrary evidence. If the
positive Mechanism rule does not pass, do not skip R12 silently and do not
derive qualification.

R1 derives:

- Vehicle: B2.1--B2.4 all `met` → `qualifies`;
- Mechanism: B2.1--B2.3 all `met` + B2.4 `not_applicable` + valid R12M
  → `qualifies`;
- `not_applicable` anywhere else → invalid encoding.

---

# CM-02 — Programme, auction and scheme Mechanism test

Treat a programme, auction or scheme as a Mechanism only where evidence
establishes an identifiable common rule system governing third-party
transfers. Require all of:

1. an identifiable bounded rule system;
2. participant roles or classes;
3. a defined economic object;
4. a rule determining or constraining award, obligation, price,
   quantity or entitlement;
5. a transfer/payment rule, including material conditions; and
6. a separate B2 and lifecycle assessment from the available evidence.

Requirements 1–5 establish Mechanism identifiability. Requirement 6
does not follow from the label or from Mechanism identification: assess
qualification and whether each relationship is prospective, contracted,
realised or continuing independently.

A programme, auction or scheme label, general policy objective,
procurement announcement or winner list is insufficient. Winning
suppliers or projects do not automatically become V1 Objects; assess
each independently under the existing Object requirements.

# CM-28 — Antecedent test for designated allocation

Before applying the existing CM-28a–c boundary rules, establish:

1. an identifiable capital base;
2. sufficiently defined qualifying uses;
3. evidenced assignment, earmark or binding use restriction; and
4. a traceable capital-to-use boundary.

A monetary amount is not mandatory. The identifiable capital base and
evidenced assignment or restriction are mandatory. A broad Nature
mandate, thematic strategy or eligibility criteria alone are
insufficient.

Only after all four conditions are established should the existing
P-07/CM-28a narrowest-boundary test be applied. Allocation remains an
attribute: it is not a Leg, Nature-linked Payment or Payer-generating
relationship.

# CM-29–CM-33 — Leg-level Nature Relationship and Payer consequence

Classify `nature_relationship` independently for each Leg from evidence
for that concrete relationship. Never inherit it from Object-level B2.3
or derive it logically from B2.3. An unresolved B2.3 finding does not by
itself make a Leg `unclear`.

- `existence`: Nature is itself the object of the concrete relationship.
- `terms`: Nature changes or constrains contractual or financial terms
  but is not the Payment Object.
- `none`: positive finding that the economic object and relevant terms
  are sufficiently established and Nature is neither the object nor a
  relevant term. Never use `none` as the default for missing evidence.
- `unclear`: evidence is insufficient or conflicting such that
  `existence`, `terms` or `none` cannot be determined reliably.

Apply the existing A-3/P-11 Payer rule: `existence` and `unclear` require
an explicit Payer state; `terms` requires explicit `not_applicable`;
`none` permits no Payer block.

# CM-69 — Payment-object classification follows Object establishment

CM-69 classifies the object of an already established Payment. It does
not determine whether a programme, auction or scheme is a Mechanism and
does not confer Object status on a winner, supplier or project. Apply
CM-02 and the existing Object tests first; then classify the evidenced
Payment Object and its lifecycle independently.

---

# ER-01 — Economic Source uses existing economic-support relationships

Code an Economic Source through the existing supporting Leg and Object-level derived `economic_support`. Do not author a new Object-level source.

For every source establish:

- Object boundary;
- `support_type`;
- `revenue_source` only for `earned_revenue_or_payment`;
- `nature_relationship` on the supporting Leg;
- lifecycle/realisation;
- evidence and uncertainty.

Capital provision is not earned support. Deployment is not a source. Non-return public or philanthropic funding is support but not earned revenue. Multiple sources remain multiple relationships; never code `mixed`.

# ER-02 — Code at the Object boundary

Apply the frozen Object-boundary stopping rule. For a lending Vehicle, borrower debt service is the Vehicle's source; borrower commodity/customer revenue is not imported unless an evidenced canonical cross-level relationship permits it.

Taxpayer incidence, consumer incidence, portfolio-company operating economics and project-level sources are not traced indefinitely.

# ER-03 — Source classification follows economic object

Classify earned source by what the counterparty pays for, not by counterparty sector, sponsor identity, Nature mandate or impact narrative.

- State purchase of a carbon credit → `carbon_payment`, not public funding.
- Timber sale → land/resource production, `nature_relationship: none`, unless a distinct qualifying Nature payment is evidenced.
- Government appropriation/grant → non-return public funding, not earned revenue.
- Beneficiary payment for evidenced ecosystem service → ecosystem-service payment.

# ER-04 — Avoided cost and appreciation require realised economic availability

Avoided cost or risk reduction is not a payment. Record it as economic support only where evidence establishes that the benefit is economically available within the Object boundary and relevant to operation or return. Otherwise it may support a Nature-value analysis but not an Economic Source claim.

Unrealised asset appreciation is not realised revenue or Investor Return. Preserve its state and basis.

# ER-05 — Nature materially contributes to economics: four-part test

Do not create a new canonical field. For the derived analytical claim, require:

1. specific Nature factor;
2. specified economic pathway;
3. boundary and beneficiary;
4. materiality evidence.

Acceptable materiality bases are:

- quantified contribution/sensitivity;
- contractual or instrument mechanics;
- operating/financial model; or
- corroborated primary evidence showing that material degradation/removal changes the economics.

Sector, land ownership, biological dependence, Nature mandate, sustainability label and uncorroborated promotional statement are insufficient.

If pathway is evidenced but materiality is not, record the derived assessment as unresolved. Never use this dimension to qualify an Object.

# ER-06 — Financial Investor Return is capital-side

Code return expectation from capital-side terms, targets, instrument mechanics or equivalent evidence. Never infer it from “fund,” “bond,” DFI, sponsor or tranche labels.

Distinguish in basis and amount semantics:

- return of principal;
- interest/coupon;
- dividend/distribution;
- realised gain/exit proceeds;
- outcome-linked financial payment;
- non-financial impact.

Impact is not Financial Investor Return. Principal repayment alone is not positive return on capital. Where a distribution combines principal and return without separation, do not classify the whole amount as return.

# ER-07 — Payment-to-return attribution uses existing attribution

For each relevant `capital_return` form, apply the existing `attribution` block.

Use `attributable_to_specific_engine` where the available evidence
provides both:

1. an affirmative connection stating that receipts from an identified
   economic or Nature-linked payment engine fund, support or are used to
   fund a specified Investor Return form; and
2. instrument mechanics connecting the performance of that same engine
   to the amount or existence of that specified Investor Return form.

Code `link_basis: instrument_mechanics` and reference the identified
engine. A complete contractual cash-flow formula, segregated account,
realised payment, proof of exclusive legal funding, or complete
settlement mechanics is not required for this attribution state.

`attributable_to_specific_engine` establishes only that the identified
engine is affirmatively evidenced as economically supporting the
specified Investor Return form. It does not by itself establish
exclusivity, full magnitude, one-to-one cash pass-through, legal source
of payment, segregation of proceeds, realised cash flow or complete
contractual settlement mechanics. Each stronger claim requires its own
evidence.

The following alone are insufficient: existence of Nature revenue; a
Nature mandate; indexation to a Nature metric; variation with a Nature
outcome; absence of another identified engine; or thematic/structural
proximity between revenue and return. Indexation alone is insufficient.
Never interpret the absence of another observed engine as evidence of
attribution or exclusivity.

Use `attributable_to_multiple_engines_allocation_undisclosed` where the Nature-linked payment is one of an evidenced set of contributing sources but relative allocation is not disclosed.

Use `supported_by_general_vehicle_economics` where return is supported by pooled/general economics but the Nature payment's contribution is not established.

Use `unresolved` + `link_basis: not_established` where the connecting path is not established. This supports “no linkage established,” not “no linkage exists.”

Use `not_applicable` where no return-seeking capital or relevant return form exists.

Preserve conflicting evidence and leave attribution unresolved pending adjudication. Never create a new linkage-state field.

# CM-53 — Current worked-case resolution for separate coupon forms

The prior CM-53 worked case classified the prospective CRU-linked
variable coupon as `unresolved`. PH-K2 supersedes that normative outcome.
The historical disagreement is retained in this version's change record
and Product Decision P-17; it is not an alternative current rule.

For the evidenced prospective CRU-linked variable coupon, code:

```yaml
attribution: attributable_to_specific_engine
link_basis: instrument_mechanics
engine: carbon_payment
```

The threshold is met because the evidence identifies the variable
Investor Return form and carbon-payment engine, affirmatively states
that receipts from that engine will fund the variable coupon, and
provides matching instrument mechanics under which lower engine
performance produces a lower or zero variable coupon.

Keep the fixed coupon separate and code it:

```yaml
attribution: supported_by_general_vehicle_economics
link_basis: instrument_mechanics
```

Do not merge the return forms. The CRU-linked payment and the
investor-facing variable coupon remain separate economic relationships.
This prospective attribution does not establish realised cash flow or
any stronger claim excluded by ER-07.

# ER-08 — Linkage evidence ceiling

Apply the following ordinary ceiling:

| Evidence | Maximum coding/claim consequence |
|---|---|
| Audited/transaction-level cashflow | realised linkage for covered flow/period |
| Executed waterfall, repayment-source provision, assigned/pledged offtake | contracted linkage |
| Binding fund/instrument mechanics | established designed/contracted linkage |
| Financial/revenue model | expected linkage unless binding terms independently establish contract |
| Management statement | attributed/partial expected linkage unless corroborated |
| Credible secondary analysis | corroborating/partial; normally insufficient alone for definitive attribution |
| Mere coexistence | unresolved / not established |

# ER-09 — Never overstate contribution

The hierarchy is:

`contributes to` < `materially supports` < `primary source` < `necessary for` < `sole source`.

Code and publish only the weakest proposition established. Do not manufacture percentages or causal allocation.

# ER-10 — Lifecycle minimum evidence

- `prospective`: sourced expectation/plan; no executed enforceable payment established.
- `contracted`: executed enforceable agreement with relevant parties/classes, economic object, obligation/formula and material conditions.
- `realised`: evidence of at least one payment/transaction on the relationship.
- `continuing`: realised across at least two periods.

An announcement, target, MOU, non-binding term sheet or named intended buyer remains prospective. Payment realisation does not establish return realisation or attribution.

# ER-11 — Default non-establishment wording

When the negative-finding protocol was executed but no Nature-linked payment was established, use:

> No Nature-linked payment was established in the reviewed evidence as of [date].

Record Object boundary, source set/protocol, period, result and uncertainty. Source silence alone is not a negative finding.

# ER-12 — Strong negative dependency claim

Code or publish “does not rely on Nature-linked payments” only where evidence establishes:

- complete relevant Object boundary and period;
- all material Economic Sources;
- repayment/distribution mechanics;
- absence or immateriality of Nature-linked payments in those sources; and
- affirmative verification under the negative-findings protocol.

Otherwise use the ER-11 formulation.

# ER-13 — Mandatory second-read areas

For migrated records testing this addendum, the independent second read must cover:

1. Object boundary used for Economic Source;
2. `support_type` / `revenue_source`;
3. Nature Relationship;
4. Nature-value four-part claim, if assessed;
5. return expectation and return form;
6. attribution state, link basis, engines and evidence;
7. lifecycle evidence; and
8. negative-finding protocol and wording.

Any disagreement affecting a public claim follows existing P-10/QA adjudication governance.

# ER-14 — Batch-1 test and kill condition

Test the Nature-value four-part rule and payment-to-return wording on real migrated Batch-1 records without changing canonical data or performing extra research merely to complete the chain.

If Nature-value classifications depend materially on sector assumptions, generic biological dependence, or uncorroborated promotional statements, return to Product HQ with a recommendation to drop the dimension from V1.
