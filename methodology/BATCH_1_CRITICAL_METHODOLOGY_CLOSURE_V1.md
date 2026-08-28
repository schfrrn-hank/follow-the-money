# Batch 1 — Critical Methodology Closure

**Status:** Proposed normative clarification for Product HQ approval  
**Date:** 28 August 2026  
**Scope:** D1 Nature Relationship; CM-28a designated allocation; CM-02/CM-69 Mechanism boundary  
**Architecture:** unchanged  
**Batch-1 records:** not modified  
**Validator:** not modified  
**Public GitBook:** unchanged and blocked

This closure is based only on the frozen V1 architecture, the active
Methodological Constitution v1.3, the active Economic Reconstruction
Coding Manual Addendum v1.2, the frozen Minimum V1 Model/Coding Manual
lineage, and the existing Batch-1 reader and reconciliation evidence.
No new research was performed.

---

# 1. D1 — Nature Relationship: `none` versus `unclear`

## 1.1 Current ambiguity

Constitution C3 defines four Nature Relationship states but does not
state explicitly whether an individual Leg's state is independent from
Object-level B2.3.

Batch 1 exposed two competing conventions:

- infer `unclear` across non-revenue Legs whenever B2.3 is unresolved;
- assess each Leg independently and use `none` where its economic object
  is evidenced as non-Nature-related.

This changes Payer eligibility. Under the frozen model a Payer block is
permitted and, under P-11/A-3, required on `existence`, `terms` and
`unclear`; a `none` Leg carries no Payer block.

## 1.2 Normative clarification

> **Nature Relationship describes how the economic object or terms of a
> specific Leg relate to Nature. It is assessed at Leg level from the
> evidence for that relationship. It is not inherited from, and is not
> logically determined by, the Object's B2.3 state.**

The four states mean:

### `existence`

Evidence establishes that a Nature-related asset, activity, outcome or
obligation is itself the object of the specific economic relationship.
Every `existence` classification requires an independent evidence basis
for that Leg.

### `terms`

Evidence establishes that Nature changes or constrains the contractual
or financial terms of the relationship, while the payment or transfer is
not itself for a Nature-related asset, activity, outcome or obligation.

### `none`

Evidence establishes the economic object and material terms of the Leg
well enough to conclude that Nature is neither:

- the object of the relationship; nor
- a contractual or financial term of the relationship.

`none` is a positive classification. It may not be inferred from source
silence, from the absence of a Nature label, or merely because the Leg
is capital, deployment, revenue or return.

### `unclear`

Available evidence does not establish the economic object or relevant
terms well enough to distinguish reliably among `existence`, `terms`
and `none`, or credible evidence supports incompatible classifications.

`unclear` is an epistemic state, not a weaker form of `existence` and
not a default for every Leg inside an unresolved Object.

## 1.3 Relationship to B2.3

B2.3 asks whether the qualifying relationship for the Object has Nature
as its object as such. Nature Relationship classifies each relevant Leg.

Therefore:

- an Object with B2.3 unresolved may contain Legs classified `none`,
  `terms` or `unclear` where each state is independently evidenced;
- B2.3 unresolved does **not** force any individual Leg to `unclear`;
- an `existence` Leg may support B2.3 only if it is an eligible,
  evidenced qualification-support relationship and B2.2 is met;
- the fact that all currently represented Legs are `none` does not by
  itself establish B2.3 `not_met` unless the evidence/search boundary is
  sufficient to exclude another qualifying relationship; and
- B2.3 is derived from eligible qualification support, not propagated
  downward to Legs.

## 1.4 Operational decision rule

For each Leg, in this order:

1. **Identify the economic object and relevant terms from evidence.**
   If they cannot be established sufficiently, code `unclear` and stop.
2. **Is a Nature asset/activity/outcome/obligation itself the object?**
   If yes, code `existence` and record the independent evidence basis.
3. **Does Nature alter or constrain contractual/financial terms without
   being the object of payment/transfer?** If yes, code `terms`.
4. **Does evidence affirmatively establish a conventional/non-Nature
   object and no Nature-linked term on this Leg?** If yes, code `none`.
5. If competing readings remain supportable, code `unclear`.

Do not consult the Object's derived qualification verdict to choose the
Leg state.

## 1.5 Short decision tree

```text
Economic object + relevant terms sufficiently evidenced?
├─ no  → unclear
└─ yes
   ├─ Nature is object of relationship? → existence
   ├─ Nature changes relationship terms? → terms
   ├─ conventional/non-Nature object and no Nature term evidenced? → none
   └─ competing interpretation remains? → unclear
```

## 1.6 Counterfactual Batch-1 impact

No record is modified here. “Reconsider” means only that the existing
value should be tested under the clarified rule.

| Record | Counterfactual implication |
|---|---|
| `F-03` | Any capital-in, ordinary lending deployment, credit-service revenue or capital-return Leg coded `unclear` **solely because B2.3 is unresolved** would require reconsideration. Where evidence establishes ordinary finance/credit service and no Nature-linked term, `none` is available. The wetland-specific deployment remains separately subject to its own evidence and the CM-28a allocation test; it is not resolved by D1. Values already reached through independent Leg analysis would not require reconsideration. |
| `F-10` | Existing `terms` on the Nature-linked bond terms, `existence` on evidenced Nature-payment relationships and `none` on conventional relationships would not require reconsideration merely because B2.3 is met. Any value derived from the Object verdict rather than the Leg evidence would require reconsideration. |
| `F-73` | Any `unclear` assigned only because Object qualification/Object identity was unresolved would require reconsideration. Each debt, contractual-term and Nature-payment relationship must be classified independently. This clarification does not resolve K-1, B2.1/B2.4 or the existing payment-versus-term adjudication. |
| `F-108` | Any represented company-equity, capital or prospective-beneficiary Leg coded `unclear` only because the proposed fund's B2.3 is unresolved would require reconsideration. A relationship whose endpoint/object itself is not established remains `unclear`; no new Leg is created. |
| `F-114` | An ordinary concessional capital Leg may be `none` if its economic object and absence of a Nature-linked term are affirmatively evidenced, even while the programme/auction payment relationship remains `unclear`. Auction/offtake Legs remain `unclear` where the payment relationship or its object is not sufficiently evidenced. |
| `F-121` | The mécénat relationship must be classified from what the contribution is for and its economic substance, not from the Object's B2.3 result or the label `capital_in`/`revenue_in`. An `unclear` value based only on unresolved qualification would require reconsideration; the existing payment-versus-capital adjudication is not reopened. |
| `F-128` | Evidenced unit-sale/payment Legs remain eligible for `existence`; conventional capital/revenue Legs may remain `none`; the covenant may remain `terms`. No value requires reconsideration solely because the Object qualifies. Any omitted Payer block on an eligible Leg remains subject to A-3. |

## 1.7 Payer consequence

- `existence`: explicit Payer state required under A-3/P-11; Payer may
  be identified, class-identified, unknown or otherwise constitutionally
  permitted.
- `terms`: explicit `payer_state: not_applicable`; no Payer identity.
- `unclear`: explicit Payer state required under A-3/P-11; normally
  `unknown` unless the economic substance independently makes Payer logic
  not applicable and the existing model permits that state.
- `none`: no Payer block is permitted.

The clarified rule can change the number of payer-eligible Legs, but it
does not weaken A-3: every Leg that remains eligible must carry an
explicit state.

## 1.8 Required document change

- Constitution v1.3: clarify C3 immediately after the four Nature
  Relationship states and clarify the B2.3 relationship in B2/C3.
- Frozen Coding Manual lineage: revise CM-29/CM-33 through a versioned
  addendum; state the positive-evidence requirement for `none` and the
  independence from B2.3.
- P-11/A-3: no change; add a cross-reference only.

## 1.9 Validator consequence

No immediate validator change is required to adopt the methodology.

Potential future validator coverage, owned by Database & Schema:

- continue forbidding Payer blocks on `none`;
- require `not_applicable` on `terms`;
- enforce presence of an explicit Payer state on `existence`, `terms`
  and `unclear`, as already recorded in the P-11 enforcement gap.

The evidentiary distinction between `none` and `unclear` is a reader
judgement and is not safely machine-derivable.

## 1.10 Architecture / confidence

**Architectural change required:** NO  
**Confidence:** HIGH

---

# 2. CM-28a — Designated allocation versus thematic tilt

## 2.1 Current ambiguity

B7 says a designated Nature allocation can qualify, while B3 says a
thematic tilt or Nature branding is insufficient. CM-28a determines the
level at which an allocation qualifies, but the antecedent question—what
counts as an allocation at all—was left open.

Without a rule, every Nature-focused fund or facility risks becoming a
designated allocation merely because its mandate or eligible investment
universe concerns Nature.

## 2.2 Normative clarification

> A **designated allocation** exists only where evidence connects an
> identifiable capital base to defined qualifying Nature uses through an
> allocation act or binding restriction that is specific and traceable
> enough to distinguish assigned capital from thematic intent.

A monetary amount is not mandatory; `value: null` remains valid. What is
mandatory is an identifiable capital base and an evidenced assignment or
restriction governing its use.

## 2.3 Operational distinctions

| Evidence type | B7 treatment |
|---|---|
| Broad investment mandate | Not an allocation. States purpose or ambition only. |
| Thematic strategy/tilt | Not an allocation. Directs attention or portfolio preference without assigning capital. |
| Eligibility criteria | Not an allocation by themselves. They define what may qualify, not whether identified capital has been assigned. |
| Contractual restriction | Can evidence allocation only where it binds an identifiable capital base/proceeds to qualifying uses. A general Nature KPI or operating covenant is not enough. |
| Earmarking | Allocation where identified proceeds, a tranche, sleeve, facility, commitment or other bounded capital base is reserved for defined qualifying uses and traceability is evidenced. |
| Designated allocation | Identifiable capital base + defined qualifying uses + evidenced assignment/binding restriction + traceable boundary. |
| Project/activity-level allocation | Allocation where identified capital is actually assigned or deployed to a specified qualifying project/activity. It remains distinct from realised ecological delivery and from any Nature-linked payment. |

## 2.4 Operational decision rule

B7 applies only if all four conditions are met:

1. **Capital base:** evidence identifies the proceeds, tranche, sleeve,
   facility, commitment or other bounded capital to which the claim
   applies. A value may be undisclosed.
2. **Qualifying uses:** evidence defines the Nature assets, activities,
   outcomes or obligations to which that capital may or must be assigned
   with enough specificity to test B2.3.
3. **Assignment or restriction:** evidence shows an allocation decision,
   earmark, executed use-of-proceeds rule or binding restriction that
   assigns the identified capital to those uses. Mission, target market,
   investment thesis or eligibility language alone is insufficient.
4. **Traceability/boundary:** evidence supports the connection between
   the capital base and the qualifying use at an identifiable financing
   boundary. Then apply P-07/CM-28a's narrowest-boundary test.

If conditions 1–2 are evidenced but 3 or 4 is not, the allocation is
`unresolved`, not established. If the evidence affirmatively shows only
a non-binding thematic orientation, B7 does not apply.

## 2.5 Short decision tree

```text
Identifiable capital base?
├─ no → no designated allocation established
└─ yes
   └─ qualifying uses specifically defined?
      ├─ no → thematic/eligibility only
      └─ yes
         └─ assignment, earmark or binding use restriction evidenced?
            ├─ no → thematic/eligibility only or unresolved
            └─ yes
               └─ capital-to-use boundary traceable?
                  ├─ no → allocation unresolved
                  └─ yes → designated allocation; run P-07 boundary test
```

## 2.6 Counterfactual Batch-1 impact

### `F-03`

A dedicated Nature lending mandate, “probiodiversity business” target
class, eligibility criteria and biodiversity indicators do not by
themselves establish B7.

Under the clarified rule:

- any existing or proposed designated-allocation value based only on
  the facility's Nature mandate/target borrowers would require
  reconsideration;
- B7 would be established only if the evidence shows that an
  identifiable capital base of the facility is assigned or bindingly
  restricted to qualifying Nature uses and is traceable at the relevant
  boundary;
- the evidenced EUR 75,000 loan “to purchase and conserve the restored
  Linnunsuo wetland” is a candidate project/activity-level assignment,
  but whether it supplies B7 support for this Object still requires the
  existing P-07 narrowest-boundary test and evidence that the stated use
  is an allocation condition rather than descriptive borrower purpose;
  and
- the current unresolved B2.3 value is not silently changed here.

### `F-134`

A Nature debt-fund mandate, borrower eligibility or thematic lending
strategy alone does not establish B7. Without evidence tying an
identifiable capital base to qualifying uses through an allocation act
or binding restriction, any designated-allocation claim would require
reconsideration. The current unresolved state is not converted to
`not_met` merely because reviewed evidence did not establish the
allocation.

## 2.7 Qualification / Payer consequence

- A B7 allocation may support B2.2/B2.3 only after all four allocation
  conditions and the P-07 boundary test are satisfied.
- An allocation remains an attribute, not a Leg and not a Nature-linked
  payment.
- An allocation creates no Payer by itself.
- Thematic strategy, eligibility or mandate may remain relevant evidence
  of purpose but cannot carry qualification.

## 2.8 Required document change

- Constitution v1.3: add the four-condition antecedent test to B7 before
  the existing amount example.
- Coding Manual: versioned clarification immediately before CM-28a;
  retain CM-28a–c unchanged for the boundary step after allocation is
  established.

## 2.9 Validator consequence

No validator change is necessary for the normative decision.

If Database & Schema later implements machine coverage, it could require
an allocation basis to record the capital base, qualifying-use basis,
assignment/restriction basis and allocation boundary. The evidence
judgement itself is not machine-derivable. Do not implement now.

## 2.10 Architecture / confidence

**Architectural change required:** NO  
**Confidence:** HIGH

---

# 3. CM-02 / CM-69 — Mechanism and Object boundary

## 3.1 Current ambiguity

For programme/auction cases, readers need a deterministic way to decide
whether:

- the programme or auction is a Mechanism/Object;
- winning suppliers/projects are Objects; or
- no V1 Object is established.

The labels “programme,” “auction,” “market” or “project” do not decide
the question.

## 3.2 Normative clarification

> A programme, auction or scheme is a **Mechanism** only where evidence
> establishes an identifiable rule system that governs qualifying
> economic transfers among participating third parties. The rule system,
> rather than a single bilateral negotiation or general policy ambition,
> must determine or constrain who may participate, what is paid for, how
> an obligation/award is formed, and how payment or transfer occurs.

A buyer's one-off procurement announcement, a list of winners, a funding
programme without evidenced transfer rules, or a general policy does not
become a Mechanism by label alone.

Winning suppliers, projects or operating companies are not Objects by
virtue of participating. Each is an Object only if it independently
satisfies B1/P-05 as an identifiable financial Vehicle or Mechanism.
Otherwise it is an Entity, activity or recipient associated with the
Mechanism or payment relationship.

## 3.3 Operational Mechanism rule

Treat the programme/scheme as a Mechanism candidate only if evidence
establishes all of:

1. **Identifiable rule system:** named/bounded rules or procedures exist
   beyond a general objective or isolated transaction.
2. **Participant roles:** the rules identify or determine eligible
   payer/buyer and provider/supplier roles or classes.
3. **Economic object:** the rules define what payment, unit, service,
   activity, outcome or obligation is being transferred or procured.
4. **Formation rule:** the rules determine or constrain how an award,
   obligation, price, quantity or entitlement is formed—for example by
   auction, tariff, standard formula or scheme rule.
5. **Transfer rule:** the rules establish how payment becomes due or
   passes, including material conditions.
6. **B2 evidence:** available evidence establishes the relevant payment,
   allocation or contractual relationship and the Nature object as such;
   an announcement of intended future contracts is not silently promoted
   to a contract or realised payment.

If 1–5 are evidenced but the current transaction state under 6 is not,
the Mechanism may be identifiable under B1 while qualification remains
unresolved. If 1–5 are not evidenced, no Mechanism is established from
the label or result announcement alone.

## 3.4 Object selection rule

```text
Identifiable common rule system satisfying 1–5?
├─ yes → programme/scheme is a Mechanism candidate
│        └─ assess B2.2–B2.4 and relationship lifecycle from evidence
└─ no
   └─ identifiable financing Vehicle at another level?
      ├─ yes → assess that Vehicle independently
      └─ no → no V1 Object established

For each winner/project:
independently an identifiable financial Vehicle or Mechanism under B1/P-05?
├─ yes → candidate Object at that boundary
└─ no → Entity/activity/recipient, not Object
```

## 3.5 CM-69 relationship

Where a payment is established, classify its object using existing
CM-68/CM-69:

- carbon unit/outcome → carbon payment where the qualifying Nature
  connection is evidenced;
- biodiversity state/unit/outcome → biodiversity payment;
- ecosystem-mediated service/function to a beneficiary → ecosystem
  service payment, with ecological mediation evidenced.

CM-69 does not determine whether the programme is a Mechanism. It
classifies an evidenced payment relationship after the Object/Mechanism
and relationship evidence tests are applied.

## 3.6 Counterfactual application to `F-114`

On the existing Batch-1 evidence described by both readers:

- the label ProFloresta+, the auction result, named winners, prices and
  volumes are relevant but do not alone establish all Mechanism elements;
- evidence would need to establish the governing participant,
  formation and transfer rules, including when payment becomes due;
- language that contracts “will run” and that winners “may access”
  financing must not be promoted to executed contracts or realised
  payment;
- ProFloresta+ is a Mechanism/Object only if the common rule system
  satisfies conditions 1–5 and B2 evidence is then assessed separately;
- winning suppliers/projects are not V1 Objects unless each independently
  qualifies as a financial structure; and
- if the common rules are not established and no distinct financing
  Vehicle is evidenced at another level, no eligible V1 Object is
  established on that evidence.

**Counterfactual impact:** the existing `object_class: unresolved` does
not require automatic reconsideration under this clarification. Any
encoding that treats the auction label/result alone as an established
Mechanism, or automatically treats winners/projects as Objects, would
require reconsideration. The existing B2.2 award-versus-contract dispute
remains evidence-sensitive and is not decided by the Object rule.

## 3.7 Payer / qualification consequence

- A Mechanism can qualify on the organising side; it need not receive
  the payment itself.
- Payer belongs to the evidenced qualifying payment relationship, not
  to the programme label or auction administrator by default.
- An award is not automatically contracted or realised.
- Mechanism identification under B1 does not by itself satisfy B2.2 or
  B2.3.
- Winning projects do not inherit Object status or qualification from
  the Mechanism.

## 3.8 Required document change

- Constitution v1.3: clarify B1 `Mechanism` with the common-rule-system
  test and add the non-inheritance rule for participants.
- Coding Manual: replace/close CM-02 with the six-condition Mechanism
  test; add a cross-reference before CM-69 stating that payment-object
  classification follows, and does not decide, Object status.

## 3.9 Validator consequence

None. Identifiability, rule sufficiency and evidence of payment formation
are methodological judgements. Existing B2 and Object validation remain
unchanged. Do not implement a programme/auction label rule.

## 3.10 Architecture / confidence

**Architectural change required:** NO  
**Confidence:** MEDIUM-HIGH

Confidence is below HIGH because the available F-114 evidence does not
contain the full primary rule system. The operational rule itself is
deterministic; the record outcome remains evidence-sensitive by design.

---

# 4. Product-HQ readiness

| Item | Ready for Product HQ approval? | Architecture change? | Remaining methodological blocker |
|---|---|---|---|
| D1 — `none` vs `unclear` | **YES** | NO | None. Record-level evidence application remains for readers. |
| CM-28a — allocation vs thematic tilt | **YES** | NO | None. F-03/F-134 remain evidence-sensitive. |
| CM-02/CM-69 — Mechanism boundary | **YES** | NO | None. F-114 remains evidence-sensitive and may remain unresolved. |

## Remaining Methodology blockers to G3

**None among D1, CM-28a and CM-02/CM-69 once Product HQ approves these
clarifications.**

This closure does not resolve and does not claim to resolve:

- K-1;
- K-2;
- record-specific adjudication or recoding;
- incomplete/contradictory F-114 evidence;
- the four separate return-vocabulary questions; or
- any validator enforcement gap.

Those are outside the authorised scope. G3 readiness still depends on
the responsible workstream applying approved rules and resolving its
remaining non-Methodology gates.
