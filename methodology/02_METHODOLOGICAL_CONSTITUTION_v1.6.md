# Follow the Money --- Methodological Constitution

**Status:** Normative methodological specification\
**Purpose:** Canonical methodological reference governing scope,
inclusion, representation, payer logic, evidence, claims and research
use\
**Depends on:** `01_PRODUCT_BRIEF.md`\
**Governs:** Data Model · Coding Manual · YAML implementation ·
Analytical Protocols · Public methodology\
**Version:** v1.6\
**Approved:** 1 September 2026\
**Change scope:** Positive B2.4 Mechanism-inapplicability representation and
class/path-specific R1 derivation; supersedes v1.5 while preserving strict
R12/P-16 Vehicle semantics and the existing Object/Leg/Entity architecture

## How to use this document

This document defines the methodological rules under which Follow the
Money operates.

The Product Brief defines **what the product is and why it exists**.
This Constitution defines **what the research is allowed to treat as
evidence, how qualifying structures are represented, and what claims may
be made from the resulting data**.

The hierarchy is:

**Product Brief → Methodological Constitution → Data Model → Coding
Manual / Analytical Protocols → YAML Source of Truth → Public Outputs**

Implementation must conform to this Constitution. A convenient schema
design is not sufficient reason to change a methodological rule.

Where implementation reveals a genuine methodological problem, the
Constitution should be changed explicitly, versioned, and propagated
downstream.

------------------------------------------------------------------------

# A --- Field Definition

## A1. What Follow the Money studies

Follow the Money studies identifiable financial structures and payment
mechanisms with a demonstrable, specifically qualifying relationship to
Nature.

Its subject is not every economic activity that depends on Nature,
affects Nature, owns natural assets or carries a sustainability label.
Its subject is the **financial and payment architecture through which
Nature becomes an explicit object of capital allocation, payment or
contractual terms**.

The unit of interest is therefore not "Nature-related economic activity"
in the broadest sense. It is a narrower field of observable Nature
Finance structures.

## A2. Nature

For the purpose of the database, Nature refers primarily to **biotic
systems and their ecological functions**: species, habitats, ecosystems,
ecological processes and the living components of landscapes and
seascapes.

Abiotic phenomena qualify only where their relevance is mediated through
or explicitly connected to an ecosystem or ecological function.

The purpose of this boundary is operational clarity, not a philosophical
claim that non-living natural systems lack value.

## A3. Nature Finance

A financial relationship is Nature Finance for Follow the Money where a
**Nature-related asset, activity, outcome or obligation is itself the
object of a payment, allocation or contractual term**.

This is the core object-of-payment condition.

Nature dependence alone is insufficient.

A forestry business does not qualify merely because trees are productive
assets. A hotel does not qualify merely because its revenues depend on a
healthy reef. Agriculture does not qualify merely because soil, water
and pollination support production.

Those structures may become relevant where a distinct payment,
allocation or contractual relationship explicitly makes a Nature-related
asset, activity, outcome or obligation the object of the financial
relationship.

## A4. Directionality

Qualification attaches to the **receiving, organising or intermediation
side** of Nature Finance.

An otherwise conventional company, farm, infrastructure project or
developer does not become a Follow the Money Object merely because it
makes a Nature-related payment as a cost, compliance requirement,
mitigation expense or condition of permission.

The payment mechanism, receiving Vehicle or other qualifying structure
may enter the database. The entire universe of obligated payers does
not.

This directionality rule prevents the scope from expanding into the
whole economy merely because economic actors incur Nature-related costs.

## A5. Nature Finance is not assumed to be successful

Qualification does not imply:

-   ecological effectiveness;
-   additionality;
-   environmental integrity;
-   commercial viability;
-   scalability;
-   realised demand;
-   private-market superiority;
-   endorsement by Follow the Money.

A structure can qualify while remaining prospective, unsuccessful,
dependent on public support or without an identifiable buyer.

------------------------------------------------------------------------

# B --- Inclusion Boundary

## B1. Identifiable Object

A database record must represent an identifiable **Vehicle** or
**Mechanism** rather than a general strategy, aspiration, market
narrative, project pipeline or product label.

### Vehicle

A structure with its own capital through which money passes.

Examples may include funds, bonds, facilities, project-finance
structures and comparable financing vehicles.

### Mechanism

A system of rules under which money passes between third parties.

Examples may include regulated biodiversity markets, habitat/mitigation
banking systems and comparable payment mechanisms.

A programme, auction or scheme is a Mechanism only where evidence
establishes an identifiable common rule system governing third-party
transfers. The evidence must establish:

1.  an identifiable bounded rule system;
2.  participant roles or classes;
3.  the economic object;
4.  the rule by which an award, obligation, price, quantity or
    entitlement is formed; and
5.  the rule by which payment or transfer occurs, including material
    conditions.

Qualification under B2 and the lifecycle of each relationship are
assessed separately. A programme, auction or scheme label, a general
policy ambition, an isolated procurement announcement or a winner list
is insufficient on its own.

Participation does not confer Object status. A winning supplier,
project or operating company becomes a V1 Object only where it
independently satisfies the existing Vehicle or Mechanism requirements.
Otherwise it remains an Entity, activity or recipient associated with
the Mechanism or payment relationship.

## B2. Qualification test

A candidate Object qualifies when:

1.  it is an identifiable Vehicle or Mechanism;
2.  available evidence establishes a payment, allocation or contractual
    term;
3.  the object of that relationship is a Nature-related asset, activity,
    outcome or obligation **as such**;
4.  the Object sits on the receiving, organising or intermediation side
    of that qualifying relationship.

The detailed coding implementation may operationalise these conditions
through fields and validation rules, but it may not weaken them.

The four propositions remain the canonical qualification test, but B2.4
has a class-specific applicability rule. A Vehicle must positively meet
B2.4 under the strict test below. A positively established Mechanism may
record B2.4 as `not_applicable` only under the governed positive
Mechanism rule below. `not_applicable` is not `met`, does not waive an
applicable test and does not cure missing, insufficient or conflicting
evidence.

### B2.4 Vehicle entity and directional participation

For a **Vehicle**, condition B2.4 is met only where both of the following
are established:

1.  **Entity match.** The Vehicle's established own entity is evidenced
    in the qualifying relationship or valid designated-allocation path
    that establishes B2.3. Where B2.3 is established through a valid
    designated allocation, the Vehicle's own entity must be the
    evidenced Object-side entity through which that allocation is
    received, organised or intermediated.
2.  **Directional participation.** Separate evidence establishes that
    the Object receives, organises or intermediates that qualifying
    relationship or designated-allocation path.

These requirements are cumulative. Neither substitutes for the other.
For this purpose, a **qualification-supporting relationship** means
narrowly the relationship or valid designated-allocation path that
establishes B2.3. A relationship supporting only another B2 condition,
including an ordinary capital, financing, guarantee, service or
operational relationship, cannot by itself satisfy the entity-match
requirement for B2.4.

The following non-equivalences govern interpretation:

-   identifying `vehicle_entity` does not establish the entity match;
-   establishing the entity match does not establish B2.4 without
    directional participation;
-   being party to the qualifying relationship does not establish that
    the Object receives, organises or intermediates it;
-   B2.3 met does not imply B2.4 met; and
-   citing `qualification_support` does not establish a directional
    role.

For a Vehicle, `b2_4: met` together with `vehicle_entity: null` is not a
coherent final V1 state. A null `vehicle_entity` may coexist with
`b2_4: unresolved` during research or adjudication. If the Vehicle's own
entity cannot be established, the entity match cannot be established
and B2.4 cannot be met. Structure-level participation without an
established own entity is insufficient for V1.

The qualifying relationship used for B2.3 and B2.4 must independently
satisfy C3. Nature Relationship remains a Leg-level, evidence-driven
classification and is neither inherited nor derived from B2.3.

### B2.4 Mechanism positive inapplicability rule

For a **Mechanism**, `b2_4: not_applicable` means that B2.4 has no
Vehicle subject on the established Mechanism path because the explicit
applicability rule excludes that path from P-16's Vehicle own-entity and
party-side directional-participation test. It is a positive, evidenced
classification of genuine test inapplicability. It is not missing
evidence, uncertainty, exemption by convenience, deemed satisfaction or
a substitute for `met`.

Code B2.4 `not_applicable` if and only if all of the following are
established:

1.  the Object is positively established as a Mechanism under the
    authoritative common-rule-system test and B2.1 is `met`;
2.  B2.2 is `met` on evidence of the relevant payment, allocation or
    contractual relationship governed by that Mechanism;
3.  B2.3 is `met` through an eligible existing qualification-support
    path;
4.  the same evidenced common rule system places the Mechanism in the
    organising role for that qualifying B2.3 path; and
5.  the B2.4 block records the positive inapplicability basis, cites the
    same qualifying support/path and carries evidence for the Mechanism
    classification and organising function.

A Mechanism label, the absence of `vehicle_entity`, the fact that Vehicle
R12 does not execute, or the absence of contrary evidence is never
sufficient. If the common rule system, same-path organising function or
any B2.1--B2.3 requirement is absent, insufficient or conflicting, the
applicable unresolved condition remains `unresolved`; B2.4
`not_applicable` may not be used to bypass it.

Qualification is derived by Object class and governed path:

-   a Vehicle qualifies only where B2.1, B2.2, B2.3 and B2.4 are all
    `met`;
-   a Mechanism qualifies only where B2.1, B2.2 and B2.3 are all `met`,
    B2.4 is `not_applicable`, and the positive Mechanism applicability
    rule passes;
-   `not_applicable` never counts as `met` and is not authorised for any
    other B2 field, Object class or qualification path by this version.

## B3. What does not qualify on its own

The following are insufficient without the qualification test above:

-   Nature, green, ESG or sustainability branding;
-   portfolio screens or exclusions;
-   thematic investment tilts;
-   ecological dependence;
-   ownership of natural assets;
-   Nature-related risk exposure;
-   environmental co-benefits;
-   an announced ambition or financing target;
-   a project pipeline without an identifiable financing Vehicle or
    Mechanism.

## B4. Conventional products from Nature

A payment for a conventional commodity or service produced using Nature
is not automatically a payment for Nature.

Timber revenue, agricultural sales, tourism revenue or electricity
revenue therefore do not qualify merely because forests, ecosystems,
landscapes or water contribute to production.

This distinction is central to the database.

## B5. Mixed structures

A Vehicle may combine qualifying Nature relationships with conventional
commercial economics.

Once the Object qualifies, relevant conventional capital and revenue
relationships may be represented where necessary to understand the
complete economic model.

This enables analysis of structures such as:

-   Timber + Carbon;
-   agriculture + ecosystem-service payments;
-   tourism + conservation payments;
-   productive land + Biodiversity Credits.

The conventional revenue does not become a Nature payment merely because
it sits inside a qualifying Object.

The governing principle is:

> **Scope narrow. Economic model complete.**

## B6. Prospective structures

Realisation is not a prerequisite for inclusion.

A structure may qualify where the relevant Nature payment or revenue is
prospective, provided the underlying Vehicle or Mechanism and qualifying
relationship are sufficiently identifiable and evidenced.

Prospective, contracted and realised states must remain distinguishable.

## B7. Allocation

A designated Nature allocation is an **attribute of a financing
structure or financial amount**, not a Leg and not a Nature
Relationship.

A **designated allocation** is established only where evidence shows
all of the following:

1.  an identifiable capital base;
2.  sufficiently defined qualifying uses;
3.  an evidenced assignment, earmark or binding use restriction; and
4.  a traceable boundary connecting that capital base to the qualifying
    uses.

Once these conditions are met, the existing narrowest-identifiable-
financing-boundary rule applies. A monetary allocation amount is not
mandatory, but the identifiable capital base and evidenced assignment
or restriction are mandatory. A broad Nature mandate, thematic
strategy or eligibility criteria alone do not establish a designated
allocation.

Allocation remains an attribute. It is not a Leg, Nature-linked payment
or Payer-generating relationship.

For example, a \$500 million bond with \$100 million designated for
qualifying Nature purposes represents \$500 million of financing with a
\$100 million Nature allocation. It does not represent \$600 million of
financial flow.

Allocation may establish qualification where the allocation itself
satisfies the object-of-payment condition, but it must remain
analytically distinct from capital flows and realised payments.

## B8. Certification premiums and sustainability attributes

A certification, ecolabel or sustainability attribute does not qualify a
commodity payment merely because it affects eligibility, market access
or price.

A distinct premium may qualify where evidence separates an identifiable
payment component whose object is the Nature-related attribute, outcome
or obligation itself.

A price difference inferred by comparing certified and conventional
products is not sufficient on its own to create a Nature Payment Leg.

Certification, ecolabel or sustainability attributes affecting the
price, eligibility or market access of a conventional commodity do
**not** by themselves create a `terms` Nature Relationship on the
conventional commodity-revenue Leg. That Leg remains `none` unless a
separate contractual or financial term independently satisfies the
`terms` definition. Where evidence separates a distinct payment
component whose object is the Nature-related attribute, outcome or
obligation itself, that distinct component may instead be represented as
an `existence` relationship.

## B9. Resource and extraction rights

A right to extract, harvest or use a natural resource does not qualify
merely because the right concerns Nature.

A payment for restricting, foregoing or modifying such use may qualify
where the ecological restriction, activity or outcome is itself the
object of payment.

This distinction separates ordinary rights to use Nature from payments
whose economic object is conservation or ecological constraint.

## B10. Rejected candidates

Candidates that fail the inclusion boundary should be capable of being
retained separately with the rule and evidence supporting rejection.

A rejected candidate is not a negative judgement about its environmental
quality or financial relevance. It means only that it does not satisfy
the Follow the Money inclusion boundary.

------------------------------------------------------------------------

# C --- Flow Relationship

## C1. Why relationships matter

Nature Finance Vehicles are rarely single economic relationships.

A fund can contain investors, debt, grants, guarantees, operating
revenues, Carbon sales, Biodiversity payments and conventional
commercial revenues simultaneously.

The methodology therefore represents economic relationships explicitly
rather than assigning one economic category to an entire Vehicle.

## C2. Leg

A **Leg** is a directed economic relationship:

**from Entity → to Entity**

with an explicit economic function.

Legs are the basic representation of how capital, payments, revenues and
relevant risk relationships move through an Object.

## C3. Nature Relationship

Each relevant Leg can be classified according to how it relates to the
qualifying Nature proposition.

### existence

The Nature-related asset, activity, outcome or obligation is itself the
object of the payment, allocation or economic relationship.

### terms

Nature affects the contractual or financial terms of the relationship,
but the payment is not itself made for a Nature-related asset, activity,
outcome or obligation.

### none

The Leg forms part of the economic model of a qualifying Object but is
not itself Nature-related.

### unclear

Available evidence does not support reliable classification.

Nature Relationship is classified independently for each Leg from the
evidence for that concrete relationship. It is not inherited from the
Object-level B2.3 finding and must not be logically derived from B2.3.
An unresolved B2.3 assessment therefore does not by itself force an
individual Leg to `unclear`.

`none` is a positive evidentiary finding, not a default absence state.
It requires sufficient evidence of the Leg's economic object and
relevant terms to establish that Nature is neither the object nor a
relevant contractual or financial term. Use `unclear` where available
evidence is insufficient or conflicting such that `existence`, `terms`
or `none` cannot be determined reliably.

The Payer consequence follows the Leg classification:

-   `existence`: an explicit Payer state is required under A-3/P-11;
-   `terms`: the Payer state is explicitly `not_applicable`;
-   `unclear`: an explicit Payer state is required under A-3/P-11; and
-   `none`: no Payer block is permitted.

## C4. Terms do not create a Nature Payer

A `terms` relationship has **no Nature Payer by construction**.

For example, a financing instrument may change its coupon according to a
Nature-linked KPI. The resulting payment between issuer and investor is
economically real, but it is not thereby a payment for Nature.

Payer fields for such a relationship should therefore preserve a
`not_applicable` state or its machine equivalent.

This is a methodological consequence of the definition, not an empirical
finding about the effectiveness of the instrument.

## C5. Which non-qualifying Legs belong in a qualifying Object?

Non-qualifying Legs are represented where they are relevant **sources of
capital or revenue to the qualifying Object**.

The methodology does not require an exhaustive accounting map.

Costs, fees, operating expenses and internal transfers are not recorded
merely to make every cash movement visible.

This boundary has an important methodological consequence: **commercial
viability is structurally outside what the core data model can
establish**. Because the model does not reconstruct a complete
profit-and-loss account, an inability to determine commercial viability
is not merely a research gap that more Leg-level investigation will
necessarily solve.

## C6. Capital, payment and risk are different functions

Capital provision, Nature payment, conventional revenue and risk-bearing
are analytically distinct.

A capital provider expecting repayment or return is not a Payer merely
because capital enters a Nature Finance Vehicle.

A guarantor may bear economic risk without making a Nature payment.

A donor providing non-return capital may simultaneously be both a
capital provider and the actor economically paying for the qualifying
Nature purpose.

## C7. Conditionality

A contracted or committed economic relationship must preserve whether
the economic obligation is fixed or contingent on a future condition.

The methodology requires at least three distinct semantic states:

### none

The relevant payment or exposure is not contingent on a specified
performance outcome or risk event beyond ordinary contractual
performance.

### performance

Payment is contingent on achieving, verifying or maintaining a specified
performance condition or outcome.

### risk_event

Payment or economic exposure is triggered by a defined risk event, loss,
default or comparable contingency.

This distinction prevents a fixed contracted Nature payment, an
outcome-contingent payment and a guarantee from appearing economically
equivalent merely because all are forward-looking commitments.

The precise machine vocabulary belongs to the Data Model, but these
semantic distinctions must be preserved.

## C8. Economic Source

An **Economic Source** is an evidenced source of earned revenue,
payment, non-return funding or other economic support available at the
relevant Object boundary that contributes to financing its operation,
obligations, capital repayment, distributions or financial return.

Economic Source is distinct from:

-   capital provided to the Object;
-   deployment of that capital;
-   the counterparty or Payer on a payment;
-   the object of a payment; and
-   the repayment, distribution or return received by a capital
    provider.

An Object may have multiple Economic Sources. Each remains a separate
evidenced relationship with its own economic type, Nature Relationship,
lifecycle, amount and period where available. `Mixed` is not an authored
source.

Non-return public funding and philanthropy may economically support an
Object without being earned revenue. Avoided cost, risk reduction or
asset appreciation does not become a payment merely because it creates
value. It constitutes an Economic Source only where evidence establishes
how that economic benefit is available within the relevant Object
boundary.

Economic analysis stops at the relevant Object boundary unless a lower-
or higher-level relationship is independently represented and evidenced
under the Object-boundary rules.

## C9. Nature contributes materially to economic value

Nature contributes materially to the economics of a qualifying Object
where evidence establishes:

1.  a specific Nature asset, function, condition or outcome;
2.  a specified pathway to revenue, price, quantity, cost, avoided
    loss, risk, productive capacity, permission or asset value;
3.  the beneficiary and relevant Object boundary; and
4.  a decision-relevant contribution evidenced through quantification,
    contractual or instrument mechanics, an operating or financial
    model, or corroborated primary evidence.

Generic ecological dependence, sector classification, Nature mandate,
sustainability branding or ownership of natural assets is insufficient.

This classification is an analytical claim about the economic model of
an otherwise qualifying Object. It is not an independent route to
qualification and does not establish that Nature is the object of a
payment.

Where the pathway is established but materiality is not, the claim is
unresolved. If application to migrated records cannot apply this rule
consistently without sector inference or promotional interpretation,
the analytical dimension should be deferred or removed from V1 rather
than weakened or used to expand the schema.

------------------------------------------------------------------------

# D --- Unit of Analysis

## D1. Core representation

The conceptual architecture is:

**Object → Leg → Entity**

### Object

The Vehicle or Mechanism being analysed.

### Leg

A directed economic relationship inside or associated with that Object.

### Entity

An identifiable actor participating in a Leg.

Roles belong to relationships, not permanently to Entities. The same
institution can be an investor in one structure, Payer in another,
guarantor elsewhere and intermediary in a fourth.

## D2. Object boundary

An Object exists at each level where an **external counterparty
transacts**.

This rule creates reproducible boundaries in nested structures.

For example:

**Fund → SPV → Project**

may contain several Objects if external counterparties transact at those
levels.

The purpose is to avoid researchers arbitrarily collapsing or expanding
structures according to the analytical question of the day.

## D3. No automatic transitive look-through

A parent Object does not automatically inherit the Legs of a child
Object.

Ownership, financing or control is not sufficient to copy payment
relationships upward through the structure.

This prevents double counting and preserves the economic location of
each relationship.

## D4. Contractual-terms exception

A limited exception applies where contractual terms at one level
explicitly reference Nature activity or performance at another level and
that relationship is necessary **to establish qualification or to
represent the qualifying economics**.

The exception establishes only the evidenced cross-level relationship
needed for qualification or faithful representation. It does not create
general transitive inheritance.

## D5. Granularity follows evidence

The representation must not imply more economic granularity than the
evidence supports.

Where a source establishes an aggregate relationship but does not
reliably identify its constituent counterparties, payments or sub-legs,
the research should preserve the relationship at the evidenced level
rather than manufacture synthetic detail.

This is one reason Leg counts are not a valid default denominator for
comparative shares: the number of Legs partly reflects disclosure and
research granularity rather than the underlying economic importance of a
structure.

## D6. Mechanism-wide observations

A Mechanism may have credible aggregate observations such as annual
transaction volume or total market activity without those observations
being reconstructable as individual Legs.

Such mechanism-wide observations remain analytically separate from
bottom-up Object/Leg data.

They must not be inserted as synthetic Legs simply to make aggregation
easier.

------------------------------------------------------------------------

# E --- Payer, Reason & Binding Boundary

## E1. The Payer question

The central analytical question is:

> **Who bears the economic cost of the qualifying Nature payment?**

This is different from asking who invested, who transferred the money
operationally, who intermediated the transaction or who ultimately bears
economic incidence in the broadest macroeconomic sense.

## E2. Payer stopping rule

> **The Payer is the first upstream actor whose own resources are
> diminished by the payment and who is not acting merely as agent,
> trustee, broker, collection agent or fiscal conduit.**

The analysis stops there.

It does not continue through ordinary downstream incidence until a
payment can be attributed to consumers, citizens or taxpayers.

This stopping rule is necessary for consistent coding over time.

## E3. Payer states

The methodology must preserve the semantic distinction between:

### identified

A specific Payer is evidenced.

### class identified

The Payer class is evidenced, but the specific counterparty is not
publicly identifiable.

### unknown

A Payer may exist, but available evidence does not establish who bears
the payment.

### none

Evidence supports that no Nature Payer currently exists for the relevant
proposition.

### not applicable

Payer logic does not apply, including `terms` relationships.

These states must never be collapsed into one generic "no payer data"
value.

## E4. Self-funded structures

Where the relevant qualifying economic cost is borne internally by the
Object or sponsor rather than by an external buyer, the data model
should preserve a `self` payer mode or equivalent representation.

## E5. Non-return capital

Where capital is provided with **no return expectation** and directly
funds the qualifying Nature purpose, the provider can itself constitute
the Payer.

This is particularly relevant for grants, philanthropy and certain
public funding.

Capital provision and Payer identity are conceptually distinct, but they
may coincide.

## E6. Concessional capital

Concessional capital must remain analytically distinct.

It is neither ordinary market-return capital nor automatically
equivalent to a Nature payment.

The Data Model should permit it to be identified and analysed
separately.

## E7. Payment Object

Payer analysis should preserve what is actually being paid for.

A working Payment Object classification includes:

-   biodiversity outcome;
-   carbon outcome;
-   ecosystem service;
-   land-use restriction;
-   commodity attribute;
-   other;
-   unknown.

The precise machine vocabulary belongs to the Data Model, but the
concept is methodologically required because questions such as whether
biodiversity itself has found buyers cannot otherwise be tested.

## E8. Payment Driver

Payment Driver answers:

> **What occasions the payment?**

Working concepts include:

-   obligation;
-   commitment;
-   operational need;
-   mandate to spend;
-   discretionary;
-   unknown.

The purpose is to classify observable economic/institutional logic
rather than infer subjective motivation.

## E9. Payer Benefit

Payer Benefit answers:

> **What does the Payer receive from the relationship?**

Working concepts include:

-   permission;
-   input or service;
-   risk reduction;
-   claim;
-   none identified;
-   unknown.

Benefit and Driver are separate.

A company may be legally obliged to make a payment and receive
permission to proceed with development. Obligation is the Driver;
permission is the Benefit.

## E10. Binding Instrument

Binding Instrument answers:

> **What currently makes the payment relationship enforceable or
> institutionally binding?**

Working concepts include:

-   contract;
-   statutory or regulatory rule;
-   budget appropriation;
-   standard or scheme rule;
-   internal policy;
-   none;
-   unknown.

The origin of demand and the instrument binding a specific payment are
separate questions.

A regulatory regime may create the need to purchase, while a private
contract binds a specific buyer to a specific seller.

## E11. Term and continuity

Contracted duration and observed continuity are different dimensions.

A 20-year contract signed yesterday has a 20-year contractual term but
no demonstrated multi-year payment history.

Observed realisation should distinguish at least:

### contracted

The qualifying payment relationship is contractually established.

### operating

At least one realised payment is evidenced.

### continuing

Realised payments are evidenced across at least two periods.

These states are evidence descriptors, not universal measures of
durability.

For operational coding:

-   `prospective` requires an identifiable sourced expectation or
    planned relationship but no established enforceable payment
    obligation;
-   `contracted` requires an executed enforceable agreement establishing
    the payment obligation or determinable formula, including material
    conditions;
-   `realised` requires evidence that at least one payment or transaction
    occurred on the relevant relationship; and
-   `continuing` requires realised payments across at least two periods.

An announcement, memorandum, non-binding term sheet, target or expected
buyer does not establish `contracted`. Contracted does not establish
realised, and realised does not establish continuing.

## E12. Time-sensitive Payer claims

Payer identity and counts are period-sensitive.

A historical grant, expired contract or former buyer must not
permanently inflate a claim about current Payers.

Any analysis of "who pays" must therefore state the relevant time basis.

## E13. Financial Investor Return

**Financial Investor Return** is financial value contractually expected
or actually received by a capital provider because of its capital
relationship with the Object, excluding the mere restoration of that
provider's original principal.

The methodology distinguishes:

-   expected return;
-   contractual return entitlement;
-   realised return;
-   return of principal;
-   interest or coupon;
-   dividend or distribution;
-   realised capital gain or exit proceeds; and
-   non-financial or impact outcomes.

Principal repayment is return **of** capital, not positive return **on**
capital. A distribution must not be treated entirely as financial return
where returned principal is not separable. Unrealised appreciation is
not realised return. Impact or ecological outcome is not Financial
Investor Return.

Not every Capital Provider expects financial return. Where return
expectation is not established by terms, targets, instrument mechanics
or equivalent evidence, it remains unresolved.

## E14. Nature-linked payment to Investor Return linkage

A Nature-linked payment and Financial Investor Return are separate
economic relationships.

> **The existence of both does not establish that the payment supports
> the return.**

FTM may claim that a Nature-linked payment supports Financial Investor
Return only where evidence establishes:

1.  the qualifying Nature-linked payment;
2.  the relevant investor-facing return relationship;
3.  a common Object boundary or independently evidenced cross-level
    relationship;
4.  an economic connection through explicit evidence or contractual or
    instrument mechanics; and
5.  the linkage's lifecycle and scope.

The claim must distinguish a specific source from one of multiple
contributing sources and from general Vehicle economics. It must not
manufacture relative contribution, materiality, necessity or
exclusivity.

An explicit cash-flow waterfall, repayment-source provision, assigned
or pledged offtake, audited cashflow, fund document, financial model or
equivalent may establish the connection to the extent supported. A
management statement or secondary analysis is attributed and ordinarily
supports a weaker conclusion unless corroborated.

Where only some steps are evidenced, the established steps and
unresolved gap remain separate. Where evidence conflicts, the conflict
is preserved. Where no return-seeking capital exists, the linkage
question is not applicable.

------------------------------------------------------------------------

# F --- Claim & Coverage Boundary

## F1. Dataset is not market

The open database is a continuously expanding **research corpus**.

Its composition reflects both real-world activity and the process by
which structures become observable.

Therefore:

> **Dataset ≠ market.**

A frequency in the corpus is not automatically a prevalence estimate for
Nature Finance as a whole.

## F2. Three evidentiary universes

### Research corpus

Qualifying records found and verified through ongoing research.

No population claim is implied.

### Search-defined cohort

Records produced through a documented, repeatable search protocol within
defined bounds.

The cohort is reproducible but not necessarily exhaustive.

### Enumerable population

A population whose members can be identified through an external
register or equivalent source.

This is the strongest basis for true prevalence, coverage or
market-share analysis.

## F3. Discovery is part of the measurement system

Discovery provenance should be preserved because selection bias may
correlate with the variables being analysed.

Working analytical discovery modes include:

-   register or systematic search;
-   announcement-driven discovery;
-   submitted.

Operational ingestion routes may be more detailed internally.

## F4. Directional bias

Known or expected biases should be documented together with their likely
direction.

Examples include:

-   announcement-driven research overrepresenting large, public and
    institutionally sophisticated Vehicles;
-   English-language research underrepresenting structures documented
    primarily in other languages;
-   public-source research underrepresenting private bilateral
    arrangements;
-   bottom-up discovery underrepresenting mechanisms with strong
    aggregate reporting but weak deal-level disclosure;
-   failed or abandoned fundraising being harder to observe than
    launches and successful closes.

Where a bias plausibly affects a claim, the expected direction should
accompany the analysis rather than sit only in a generic disclaimer.

## F5. Backfill

The database is continuously researched and historical observations may
be added later.

Recent periods are therefore incomplete by construction.

A later dataset snapshot may contain more activity for an earlier year
than an earlier snapshot did.

Changes between snapshots must not automatically be interpreted as
market growth or decline.

## F6. Coverage ratios

Where a credible external total exists for a well-defined segment,
bottom-up observed activity may be compared with it to estimate
coverage.

The external and internal quantities must refer to comparable:

-   economic types;
-   periods;
-   geographic/market boundaries;
-   aggregation boundaries.

A coverage ratio is not valid merely because two large numbers appear to
describe the same topic.

## F7. Claim Constitution

The following rules govern quantitative and analytical claims.

1.  **Dataset ≠ market.**
2.  **Every quantitative claim has an explicit unit and denominator.**
3.  **Prefer counts to shares** where discovery bias may correlate with
    the variable analysed.
4.  **Object is the default count denominator.** Leg-count proportions
    are prohibited by default.
5.  **Unknown ≠ none ≠ not applicable.**
6.  **Headline capital is context, not a generic aggregate.**
7.  **There is no universal Nature-attributable amount.**
8.  Standard quantitative views are **Realised Nature Payments,
    Contracted Future Nature Payments, Designated Nature Allocation,
    Nature-linked Financing and Risk Exposure.** They are never summed
    together.
9.  **Every amount requires economic type, basis and period.**
10. Payment-chain aggregation uses a declared boundary: **at_entry** or
    **at_delivery**.
11. **Capital, payments, allocations, risk exposure and mechanism-wide
    market volumes are not additive.**
12. **Count-weighted ≠ amount-weighted.**
13. **Missingness is disclosed directionally** where it may bias a
    result.
14. **Mechanism-wide observations remain separate from bottom-up Legs.**
15. **Commitments and realised cashflows are separate temporal
    analyses.**
16. **Progression/failure claims require defined cohorts and explicit
    verification.**
17. **Every published aggregate belongs to a dated snapshot and
    reproducible query definition.**
18. **Interface outputs obey the same rules as editorial outputs.**
19. **Methodological consequences are not empirical findings.**
20. **Structural claims are easier to support than prevalence claims.**
21. **Economic Source ≠ capital ≠ deployment ≠ payment ≠ Payer ≠
    Investor Return.**
22. **Nature mandate ≠ material Nature value contribution ≠ Nature-linked
    payment.**
23. **Nature-linked payment + Investor Return ≠ payment-to-return
    linkage.**
24. **Payment-to-return attribution requires an evidenced connecting
    path and stated scope.**
25. **Return of principal ≠ return on capital.**
26. **No linkage established ≠ evidence of no linkage.**
27. **“Does not rely on Nature-linked payments” requires evidence of all
    material Economic Sources and repayment/return mechanics for the
    stated boundary and period.**

## F8. Amount ontology

Amounts must retain their economic meaning.

The methodology distinguishes, where relevant:

-   Vehicle size;
-   capital target;
-   capital committed;
-   capital raised;
-   capital deployed;
-   realised payment;
-   realised revenue;
-   contracted future payment;
-   designated allocation;
-   guarantee or risk exposure;
-   asset value;
-   mechanism-wide market volume.

These values must not be treated as interchangeable.

**Mobilised capital** is especially sensitive to reporting methodology.
A reported amount described as "mobilised" should be preserved as a
distinct attributed amount and must not automatically be treated as
Object capital, deployed capital, designated Nature allocation or Nature
payment.

## F9. No universal Nature-attributable amount

There is deliberately no single generic amount representing "money for
Nature."

Nature attribution depends on the economic relationship being analysed.

The product therefore uses separate analytical views rather than forcing
all financial quantities into one number.

## F10. Amount basis and period

An analytical amount requires an appropriate basis, for example:

-   annual;
-   cumulative to date;
-   contract total;
-   one-off;

and a relevant period or date.

## F11. Aggregation boundary

Where the same payment chain can be observed at multiple points,
analysis must declare one aggregation boundary.

### at_entry

Where money enters the Nature Finance system from outside it.

### at_delivery

Where money reaches the Nature activity, project or operator.

The same chain must not be counted at both boundaries in one total.

## F12. Failure claims

Silence is not failure.

Statements such as "failed to raise," "did not transact" or "never
launched" require a defined verification procedure and date.

Where definitive failure cannot be established, language should describe
the evidence state, for example:

> No public evidence of progression found as of \[date\] after searching
> \[defined sources\].

Negative evidence is valuable only when its evidentiary basis is
explicit.

## F12a. Non-establishment and economic non-reliance

Where a defined and dated review does not establish a Nature-linked
payment, the default formulation is:

> No Nature-linked payment was established in the reviewed evidence as
> of [date].

This is a statement about evidence, not affirmative absence.

A stronger claim that a structure does not rely on Nature-linked
payments requires affirmative evidence of the relevant Object boundary,
period, all material Economic Sources, repayment or distribution
mechanics, and the absence or immateriality of Nature-linked payments
within that scope.

Every such claim must remain bounded to the period, capital class and
return form established by the evidence.

## F13. Corrections and challenge

Because the product may publish analytical classifications about named
market participants, it should maintain a correction/challenge process.

Corrections, duplicate merges and classification changes should be
traceable.

Methodology changes should be versioned separately from ordinary factual
updates.

## F14. Reproducibility

Every published aggregate should be recoverable from:

-   a dated dataset snapshot or version;
-   a query definition;
-   an explicit unit;
-   an explicit denominator;
-   classified and unknown counts where relevant;
-   the aggregation boundary and amount ontology used.

A living dataset and a citable research product are compatible only if
historical analytical states can be reconstructed.

------------------------------------------------------------------------

# G --- Research North Star & Falsifiable Questions

## G1. Research North Star

> **For documented Nature Finance structures, reconstruct who provides
> capital, whether an identifiable payment for a Nature-related outcome
> exists, who pays, why, what binds the payment and for how long ---
> while distinguishing realised and contracted Nature payments from
> capital that is allocated to, conditioned by or otherwise linked to
> Nature.**

This is the central research purpose of the database.

The objective is not to estimate the total size of Nature Finance from
an open corpus.

It is to make the economic machinery of documented structures
sufficiently observable that questions about payment, recurrence,
realisation and economic architecture can be tested against evidence
rather than market narratives.

## G2. Core research questions

The research programme currently centres on five questions.

### RQ1 --- Payment existence

For structures carrying a Nature claim, does an identifiable Nature
payment exist, and who makes it?

### RQ2 --- Voluntary biodiversity demand

Do voluntary, non-mandated, non-philanthropic payments for biodiversity
outcomes recur across distinct Payers and become realised payments?

### RQ3 --- Regulation and realised demand

Where regulation creates an obligation to pay for Nature, do realised
payments and transactions actually follow?

### RQ4 --- Mixed economic models

In structures combining Nature-specific and conventional commercial
revenues, does the Nature-payment layer become realised and economically
material over time, or remain prospective or minor?

### RQ5 --- Continuity architecture

Which Payer types, Payment Drivers and Binding Instruments recur among
structures showing observed payment continuity?

These questions support observations and associations.

They do not, without additional research designs, establish:

-   ecological effectiveness;
-   causal superiority;
-   commercial viability;
-   market-wide prevalence;
-   scalability.

## G3. Evidence dimensions

Evidence should not be compressed into a single maturity score.

Three dimensions are particularly important.

### Replication

**Exists** --- an independently verified structure demonstrates that the
arrangement exists.

**Recurs** --- the relevant arrangement appears across independent
cases.

Independence is judged on the dimension being tested.

Two projects purchased by the same company may show repeated
transactions but do not establish independent recurrence of buyer
demand.

### Realisation

**Contracted** --- a payment relationship is established.

**Operating** --- at least one realised payment is evidenced.

**Continuing** --- realised payments are evidenced across at least two
periods.

### Magnitude

Magnitude requires comparable typed amounts.

Prevalence and market-share claims additionally require a defensible
population or denominator.

Replication, realisation and magnitude are independent dimensions.

## G4. H1 --- Payment Gap

### Hypothesis

A meaningful subset of structures carrying a Nature claim will contain
no identifiable Nature payment.

### What would seriously challenge it?

Within an enumerable segment, nearly all structures carrying the
relevant Nature claim contain identified and realised Nature payments.

The taxonomy must not redefine "payment" to protect the hypothesis.

## G5. H2 --- Binding Hypothesis

### Hypothesis

Observed payment continuity will be associated with obligation,
operational need and/or multi-year contractual binding more often than
with purely discretionary payment.

### What would seriously challenge it?

Discretionary payment relationships repeatedly show equal or stronger
observed continuity, while beneficiary-linked or strongly contracted
arrangements frequently stop after the first term or first payment
period.

## G6. H3 --- Biodiversity Buyer Hypothesis

### Hypothesis

Where biodiversity outcomes themselves are the payment object, recurring
demand will be concentrated among relatively few Payers and frequently
associated with obligation or philanthropic mandate.

### What would seriously challenge it?

A broad set of independent commercial Payers repeatedly purchases
biodiversity outcomes through realised, multi-period, non-mandated and
non-philanthropic payment relationships.

## G7. Higher-order business-model hypothesis

A broader hypothesis motivates part of the project but does **not**
define the inclusion boundary:

> Durable private finance for Nature may emerge more readily where
> conservation can be connected to existing economic beneficiaries and
> cashflows than where entirely new voluntary demand must be
> manufactured for a new environmental commodity.

Examples of potentially relevant beneficiary-linked economics include
water, agriculture, tourism, forestry, insurance and infrastructure.

This hypothesis sits above the database.

Follow the Money does not expand its scope to encompass every
Nature-dependent business in order to test it. Instead, qualifying mixed
structures may provide evidence about how Nature-specific payment layers
interact with existing commercial cashflows.

## G8. Summer 2027 objective

By Summer 2027:

1.  published qualifying structures should be reconstructable under a
    common protocol;
2.  the database should show whether an identifiable Nature payment
    exists, who the Payer is, what the Payment Object is, what drives
    and binds the payment, its conditionality, its contracted duration
    and, where observable, its realised payment history;
3.  at least one **enumerable segment** should be analysed separately;
4.  for that segment, the project should be able to report the share of
    relevant structures with **no identified Nature payment** under a
    predefined query and evidence protocol.

That result may be high, low or near zero.

The research objective is successful if the system can answer the
question defensibly --- not if it produces a preferred answer.

------------------------------------------------------------------------

# Constitutional Principles

The following principles should survive changes in schema, interface and
publication format.

### Follow evidence before narratives

A target is not a realised flow.

### Follow the payment, not the label

Economic relationships matter more than branding.

### Capital provider ≠ Payer

Financing and sustaining economics are different functions.

### Scope narrow. Economic model complete.

Keep the field bounded without flattening mixed qualifying structures.

### Observation ≠ interpretation

Source-supported facts and analytical classifications remain
distinguishable.

### Prospective ≠ contracted ≠ realised

Do not collapse lifecycle/evidence states.

### Unknown ≠ none ≠ not applicable

Missing evidence, evidence of absence and semantic non-applicability are
different.

### Dataset ≠ market

Open-corpus frequencies are not automatically prevalence claims.

### Discovery is part of measurement

Selection and observability affect what the corpus contains.

### Negative evidence requires a protocol

Silence alone is not failure.

### Granularity follows evidence

Do not manufacture detail that sources do not support.

### The same money is counted once

Declare economic type, basis, period and aggregation boundary.

### Methodological consequences are not findings

A result created by definition must not be presented as an empirical
discovery.

### Hypotheses do not govern taxonomy

The database must be capable of disproving the ideas that motivated it.

### One methodological hierarchy

Product purpose informs methodology. Methodology governs implementation.
Implementation does not silently rewrite methodology.

------------------------------------------------------------------------

# Relationship to downstream documents

## Data Model

The Data Model must translate this Constitution into
machine-representable Objects, Legs, Entities, evidence, observations
and controlled vocabularies.

It should specify exact field names, types, nesting, cardinality, null
semantics and validation rules.

This Constitution defines the **semantic distinctions** the system must
preserve. Working vocabularies in this document illustrate those
distinctions but do not, unless explicitly stated otherwise, freeze the
final machine labels. The Data Model is responsible for exact controlled
vocabularies for concepts including Payment Object, Payment Driver,
Payer Benefit, Binding Instrument, conditionality, term and return
expectation without weakening the constitutional distinctions.

## Coding Manual

The Coding Manual should translate these rules into repeatable
researcher decisions and worked edge cases.

Approved cases should be coding-precedential for comparable structures
unless superseded by a methodological change.

## Analytical Protocols

Analytical Protocols should define executable calculations for published
metrics and research questions, including denominators, amount types,
time bases, missingness treatment and aggregation boundaries.

## YAML Source of Truth

The YAML database is the canonical implementation and factual research
register.

It must conform to the Methodological Constitution and Data Model.

## Public documentation

GitBook or equivalent public documentation should explain these rules
progressively and accessibly rather than reproduce this Constitution as
a dense specification.

The public documentation may simplify presentation but must not alter
the underlying rules.

------------------------------------------------------------------------

# Change Control

This Constitution should change less frequently than the database
schema.

A change is **methodological** when it changes:

-   what qualifies;
-   where Object boundaries sit;
-   what a Leg represents;
-   who can count as Payer;
-   the meaning of a classification;
-   how evidence states are interpreted;
-   what claims are permitted;
-   the research hypotheses or falsifiers.

Such changes should be explicit and versioned.

Changes to field names, file layout, interface labels or implementation
details that preserve the same meaning are Data Model or engineering
changes rather than constitutional changes.

When in doubt, ask:

> **Would this change alter which structures enter the database, how
> their economics are interpreted, or what we are allowed to claim from
> the data?**

If yes, it belongs here.
