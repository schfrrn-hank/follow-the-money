# Follow the Money --- Product Brief

**Status:** Core product definition\
**Purpose:** Canonical product-level reference for Database, Website,
Research, Methodology, Editorial and future product development\
**Working title:** Follow the Money\
**Working descriptor:** Reconstructing the economic machinery behind
Nature Finance\
**Core question:** Who pays for Nature, and what keeps them paying?\
**Product type:** Living research database + analytical framework +
publication layer\
**Internal source of truth:** YAML research database\
**Public functions:** Database · Analysis · Framework · Editorial\
**Version:** v1.3 FINAL\
**Status:** Canonical --- frozen for current Data Model / YAML audit

## How to use this document

This is the canonical product-level reference for Follow the Money. It
defines the product thesis, purpose, scope, audiences, architecture and
research ambition. All workstreams --- Database, Website, Methodology,
Research and Editorial --- should remain consistent with it.

Detailed methodological rules and database implementation live in
separate specifications. The Methodological Constitution governs
classification, evidence, coverage and analytical claims. Downstream
documents such as the Data Model, Coding Manual, YAML implementation and
public documentation may make those rules more operational or
accessible, but they may not alter them. Where a downstream document
conflicts with the Product Brief or Methodological Constitution, the
upstream canonical document governs until the conflict is explicitly
resolved and versioned.

The hierarchy is:

**Product Brief → Methodological Constitution → Data Model → Research
Database → Public Products**

The Product Brief explains what we are building and why. The
Methodological Constitution defines the rules under which the research
operates. The Data Model implements those rules. The YAML database is
the canonical factual source of truth. Website, analysis, documentation
and editorial products are outputs of that system.

------------------------------------------------------------------------

## 1. Product Thesis

**The best way to understand the nature economy we are building is to
follow the money.**

Nature Finance is usually described through ambitions: financing gaps,
investment needs, emerging markets, new asset classes and trillions
supposedly waiting to be mobilised. Follow the Money starts somewhere
else. It looks at what can actually be documented.

It tracks identifiable Nature Finance vehicles and mechanisms and
reconstructs their underlying economic machinery: where capital comes
from, where it goes, what it finances, whether identifiable
Nature-related payments exist, who bears those payments, what they are
paying for, why the payment occurs, what binds it and whether the
economics are prospective, contracted or realised.

The resulting dataset provides an empirical view **into** the economic
structures appearing within the emerging nature economy. It does not
claim to measure the market as a whole. Instead, it makes documented
structures comparable enough to investigate what people are actually
willing, required or contractually committed to pay for.

In that sense, financial flows become signals about the future. Capital
tells us what somebody is willing to finance. Payments tell us what
somebody is willing, required or economically motivated to keep paying
for. What gets funded, contracted, realised and repeated tells us
something about which parts of the nature economy are becoming
economically real.

------------------------------------------------------------------------

## 2. The Problem

Nature Finance has an unusual amount of discussion about money without
much visibility into how the money actually works.

Funds, bonds, biodiversity credits, carbon projects, debt conversions,
habitat banks, conservation facilities and blended-finance structures
are announced constantly. They are generally described individually and
through their own terminology.

This makes apparently similar structures difficult to compare.

A \$500 million timber strategy, a \$150 million wildlife bond, a
biodiversity-credit project and a sovereign debt conversion may all
appear under the heading of Nature Finance. Economically, however, they
are fundamentally different machines.

The usual classifications --- asset class, vehicle type, geography,
Nature outcome --- do not reveal the distinction at the centre of this
product:

**Who ultimately bears the economic cost of the Nature-related payment,
and what keeps that payment in place?**

Nor do conventional directories reliably distinguish between capital
that has merely been announced and capital actually raised; prospective
revenues and realised payments; buyers and investors; voluntary demand
and demand manufactured by regulation; a long-term contract and a
one-off purchase; or a Nature-specific revenue stream and conventional
commercial economics carrying Nature alongside them.

This creates a **payer gap** in the way Nature Finance is usually
discussed. Mobilising capital into Nature is only one side of an
economic system. Unless somebody has a reason to sustain the economics
on the other side, financing eventually runs out of road.

Follow the Money therefore separates **capital provision** from
**payment**. An investor, lender, donor, buyer, guarantor and ultimate
cost-bearing Payer may all be different actors.

The Payer analysis stops at the first upstream actor whose own resources
are diminished by the relevant payment and who is not merely acting as
agent, trustee, broker, collection agent or fiscal conduit. It does not
continue tracing ordinary economic incidence until every payment
ultimately becomes a consumer or taxpayer payment.

------------------------------------------------------------------------

## 3. Product Proposition

Build a living Nature Finance intelligence database organised around the
economic machinery underneath each documented structure.

The product does two things simultaneously.

### It documents the market

A continuously maintained research corpus tracks identifiable Nature
Finance vehicles, mechanisms, payment relationships, actors, evidence
and changes over time.

It is deliberately described as a **research corpus rather than a
census**. Discovery is incomplete and uneven. Absence from the database
does not establish absence from the market.

### It interprets the market

A common Follow the Money framework makes otherwise heterogeneous
structures economically comparable and allows patterns to emerge across
the corpus.

The original analytical intuition can be expressed as:

**Capital → Vehicle → Deployment → Nature → Payment → Payer → Reason →
Binding**

The operational model may represent this through Objects, Legs and
Entities, but the purpose remains the same: move from a directory of
interesting examples towards a dataset capable of reconstructing
economic relationships.

The product should eventually allow a user to look at a Nature Finance
structure and understand not merely what it is called, but **what
economic machine it represents**.

------------------------------------------------------------------------

## 4. Scope

Follow the Money is intentionally narrower than the Nature Economy.

Ecological dependence alone is not sufficient for inclusion.
Agriculture, forestry, fisheries, tourism, infrastructure and other
conventional economic activities do not enter simply because their
economics depend on Nature.

An identifiable Vehicle or Mechanism qualifies where a **payment,
allocation or contractual term has a Nature-related asset, activity,
outcome or obligation as its object as such**. Detailed tests and edge
cases belong to the Methodological Constitution.

This narrow boundary does not mean qualifying structures are
economically simple.

Once a structure qualifies, the research may represent conventional
capital and revenue relationships where they are necessary to understand
its economic model. A Timber + Carbon + Biodiversity strategy is
therefore useful precisely because its different revenue layers can be
separated rather than forcing the entire Vehicle into a single Nature
Finance category.

The principle is:

> **Scope narrow. Economic model complete. Analysis broad.**

One broader hypothesis sits above the database rather than inside its
inclusion rules: durable private finance for Nature may ultimately
emerge more readily where conservation can be connected to existing
economic beneficiaries and cashflows --- for example water, agriculture,
tourism, forestry, insurance or infrastructure --- than where entirely
new voluntary demand must be manufactured for a new environmental
commodity.

Follow the Money does not assume this is true, and it does not expand
its scope to the entire Nature Economy in order to prove it. Mixed
qualifying structures can nevertheless provide evidence relevant to the
question.

------------------------------------------------------------------------

## 5. Primary Audiences

The primary audience is people who need to understand how Nature Finance
works economically rather than merely discover that initiatives exist.

That includes investors and financial institutions assessing emerging
structures; fund managers and project developers designing vehicles;
companies considering Nature-related expenditure; policymakers designing
mechanisms capable of creating or mobilising demand; foundations and
development-finance institutions deciding where catalytic capital is
needed; and researchers, journalists and practitioners trying to
understand the emerging market.

The common denominator is not profession. It is the question:

> **Show me where the money actually comes from, where it goes, and what
> makes it move.**

The product should remain sufficiently accessible that an informed
newcomer can explore it without first learning the vocabulary or data
model of Nature Finance.

If the market evidence turns out to be disappointing --- for example if
biodiversity itself has very few durable buyers --- that is not a
product failure. The product must remain useful to people trying to
understand that reality.

------------------------------------------------------------------------

## 6. Jobs to Be Done

A user should be able to use Follow the Money to:

1.  Discover documented Nature Finance vehicles and mechanisms.
2.  Understand how a particular structure actually works economically.
3.  Compare structures that use different financial forms but solve
    similar Nature-financing problems.
4.  Trace relevant capital and payment relationships through the
    structure.
5.  Distinguish capital providers from Payers and other economic actors.
6.  Identify whether an actual Nature-related payment exists, what is
    being paid for and who bears it.
7.  Understand what drives and binds a payment and for how long.
8.  Distinguish prospective, contracted and realised economics.
9.  Understand mixed economic models in which Nature-specific revenues
    sit alongside Timber, Carbon, agriculture or other conventional
    revenues.
10. See patterns across documented structures rather than evaluate
    examples in isolation.
11. Track change as new capital raises, payments, buyers, contracts,
    evidence and failures become observable.
12. Understand the evidentiary and coverage limits behind every
    analytical claim.

The product should increasingly allow users to move from:

**"Here is an interesting Nature Finance vehicle."**

to:

**"Here is the economic model it represents, here are comparable
structures, and here is the evidence for which parts of that model are
actually operating."**

------------------------------------------------------------------------

## 7. Core Research Questions

The database is designed to make a family of questions testable against
documented structures.

These are research questions, not permissions to publish unrestricted
distributional or prevalence claims. Any quantitative answer must follow
the denominator, coverage, missingness and aggregation rules in the
Methodological Constitution's Claim & Coverage Boundary.

### Where is capital going?

Which geographies, ecosystems, activities and Nature outcomes attract
documented capital?

### What actually pays for Nature?

Where do identifiable Nature-related payments come from? Carbon
outcomes? Biodiversity outcomes? Ecosystem services? Public budgets?
Philanthropy? Commercial revenues? Other sources?

### Who pays?

Corporates, governments, developers, donors, commodity buyers, users,
consumers or other actors?

### Why do they pay?

What occasions the payment: legal obligation, contractual commitment,
operational need, mandate to spend, discretionary demand or another
driver?

### What keeps them paying?

What binds the relationship: contract, regulation, budget appropriation,
scheme rule, internal policy --- or nothing beyond continued
willingness?

### What role does Nature actually play?

Is Nature itself the object of payment? Does it affect financing terms?
Does a qualifying Vehicle combine Nature-specific and conventional
economic relationships?

### Where does regulation manufacture demand?

Which mechanisms create a buyer because someone is legally or
institutionally required to pay?

### Where does voluntary demand work?

Do voluntary, non-mandated and non-philanthropic payments recur across
independent Payers and become realised over time?

### Which models move from promise to operation?

What progresses from announcement to capital, from prospective buyer to
contract, and from contract to realised and repeated payment?

### What fails or remains unproven?

Which announced structures never raise, issue or transact? Which revenue
propositions remain prospective? Where can no buyer be identified?

Failure, silence and absence can be informative, but they require
explicit evidence rules. Silence alone is not proof of failure.

------------------------------------------------------------------------

## 8. Research North Star and Hypotheses

The research North Star is:

> **For documented Nature Finance structures, reconstruct who provides
> capital, whether an identifiable payment for a Nature-related outcome
> exists, who pays, why, what binds the payment and for how long ---
> while distinguishing realised and contracted Nature payments from
> capital that is allocated to, conditioned by or otherwise linked to
> Nature.**

Three working hypotheses currently organise part of the research
programme.

### Payment Gap

A meaningful subset of structures carrying a Nature claim will contain
no identifiable Nature payment.

### Binding Hypothesis

Observed payment continuity will be associated with obligation,
operational need and/or multi-year contractual binding more often than
with purely discretionary payment.

### Biodiversity Buyer Hypothesis

Where biodiversity outcomes themselves are the payment object, recurring
demand will be concentrated among relatively few Payers and frequently
associated with obligation or philanthropic mandate.

These are hypotheses, not assumptions encoded into the taxonomy. The
data must be capable of contradicting them.

By Summer 2027, published structures should be reconstructable under a
common protocol. For at least one **enumerable segment**, the project
should be able to report the share of relevant structures that have no
identified Nature payment. That result may be high, low or near zero.

------------------------------------------------------------------------

## 9. Core Product Objects

The product should not conceptually reduce Nature Finance to a list of
funds.

Its central research objects include:

**Objects** --- identifiable Vehicles and Mechanisms that satisfy the
inclusion boundary.

**Vehicles** --- funds, bonds, facilities, project-finance structures
and other structures with their own capital through which money passes.

**Mechanisms** --- systems of rules under which money passes between
third parties, including regulated Nature-payment markets and similar
systems.

**Legs / payment relationships** --- directed economic relationships
showing how capital, payments, revenues or risk move between actors.

**Entities** --- investors, Payers, issuers, governments, operators,
donors, intermediaries and other recurring actors.

**Evidence** --- sources and confidence underlying factual observations
and analytical classifications.

**Events / observations** --- raises, transactions, payments, contracts,
closures, maturities and other developments allowing structures to be
observed over time.

The Methodological Constitution defines the concepts. The Data Model
determines their precise technical implementation.

------------------------------------------------------------------------

## 10. Product Architecture

Follow the Money has four public functions.

### Database --- the empirical core

Users can explore, search, filter and inspect documented Vehicles,
Mechanisms and their economic relationships.

### Analysis --- the intelligence layer

Aggregate and comparative research asks what the corpus can tell us
about Payer structures, payment objects, economic engines, regulatory
dependence, capital allocation, realisation and change over time.

Quantitative claims must respect the coverage and denominator rules of
the Methodological Constitution. Corpus observations are not
automatically market estimates.

### Framework --- the intellectual layer

This explains the Follow the Money approach, the Payer Gap, definitions,
inclusion boundary, evidence standards, analytical limitations and
research questions.

The **Anchor Matrix** belongs here as the intellectual and visual
predecessor of the current operational model. It is not a parallel
canonical taxonomy. Legacy `anchor` or `quadrant` fields may be retained
during migration or recreated as derived analytical views where useful,
but they must not independently govern classification once the current
methodology is implemented.

Hank belongs here as part of the project's intellectual and narrative
origin. Hank is capital with a face: an investor trying to understand
Nature Finance by repeatedly asking who is actually on the hook. The
Hank series led from individual instruments to the Anchor Matrix and
ultimately to the systematic research product.

Hank is not a prerequisite for using the database.

### Editorial --- the living publication layer

New database entries, meaningful changes, unusual structures and
aggregate patterns continuously generate research notes, charts, market
observations and longer analysis.

The relationship is circular:

**Research → Database → Analysis → Editorial → New Questions →
Research**

The database does not merely support content. It should continuously
generate questions worth investigating and writing about, while
editorial research improves the database.

------------------------------------------------------------------------

## 11. Research and Data System

The existing register is already the foundation of the product and
should evolve rather than be replaced.

The canonical internal Source of Truth is the **YAML research
database**.

Information currently enters through multiple research processes,
including manual research, systematic analysis of reports and PDFs, and
ongoing analysis of Nature Finance news. These processes may discover
new Objects or add evidence and observations to existing ones.

Conceptually:

``` text
Reports / PDFs ─┐
News ───────────┤
Manual research ┤
Other sources ──┘
        ↓
   RESEARCH / INGEST
        ↓
   YAML SOURCE OF TRUTH
        ↓
Validation / transformation
        ↓
     PUBLIC DATA
        ↓
Database · Analysis · Website · Editorial
```

Publication systems such as the website or Notion are outputs, not
independent sources of factual truth.

The internal dataset may remain richer than anything publicly displayed.
Public publication is therefore a controlled transformation rather than
a mirror of every internal research field.

The system should preserve enough provenance to distinguish how
observations entered the corpus, what evidence supports them and when
they were last verified.

------------------------------------------------------------------------

## 12. Differentiation

The ambition is not to build the largest Nature Finance directory.

Breadth matters, but the differentiating asset is the analytical model
applied consistently across documented structures.

Most directories naturally answer questions such as:

What funds exist?\
How large are they?\
Where do they invest?\
What asset class are they?\
What Nature outcome do they target?

Follow the Money should additionally ask:

**Where does the relevant payment or capital come from?**\
**What is actually being paid for?**\
**Who bears the payment?**\
**What economic engine supports it?**\
**What binds the relationship?**\
**Has the payment actually happened?**\
**Does it repeat?**\
**And what can we defensibly infer from that evidence?**

This is the meaning of Follow the Money.

The database is therefore differentiated less by having another list of
instruments than by decomposing heterogeneous structures into comparable
economic relationships.

------------------------------------------------------------------------

## 13. Product Principles

### Follow evidence before narratives

An announced \$500 million target is not \$500 million flowing into
Nature.

### Follow the payment, not the label

A Nature Finance fund may ultimately rely on Timber revenue. A
biodiversity Vehicle may depend on government expenditure. Branding is
weaker evidence than economic machinery.

### Capital provider ≠ Payer

Who finances an activity and who bears the relevant payment are
different questions.

### Scope narrow. Economic model complete.

Do not absorb the entire Nature Economy. Once an Object qualifies,
represent enough of its economics to understand how it works.

### Separate observation from interpretation

Source-supported facts and analytical classifications must remain
distinguishable.

### Separate prospective, contracted and realised economics

A forecast, a contract and a payment are different evidence states.

### Track change, not merely state

A living market cannot be understood from snapshots alone.

### Preserve uncertainty

Unknown, none, not applicable, unverified and prospective are meaningful
states and should not be collapsed for convenience.

### Negative evidence matters --- carefully

A market without buyers or a Vehicle without evidence of progression can
be informative. Absence of public evidence is not automatically evidence
of failure.

### Dataset ≠ market

The open research corpus is shaped by discovery and disclosure.
Structural claims are easier to support than prevalence claims unless a
defensible population exists.

### One source of truth

Publications and interfaces derive from the research register rather
than creating competing factual databases.

### Build for analysis, not just display

The data model should support comparison, aggregation and longitudinal
research rather than merely render attractive profiles.

### Keep the human readable

The sophistication belongs underneath the product. Users should not need
to understand the schema to understand the economic structure.

### Let the evidence challenge the thesis

The taxonomy must never be modified to make the market look more
successful --- or less successful --- than the evidence supports.

------------------------------------------------------------------------

## 14. What This Is Not

Follow the Money is not a ranking of good and bad Nature Finance.

It is not an investment recommendation platform.

It is not primarily a project marketplace.

It is not a comprehensive database of every sustainability-labelled
financial product.

It is not a repository for every announced financing ambition or
pipeline.

It is not a census of the Nature Finance market unless a specific
analysis explicitly works with an enumerable population.

It is not a comprehensive map of the entire Nature Economy.

It is not built around the assumption that private markets are
inherently preferable to public or philanthropic finance.

It does not establish ecological effectiveness, additionality, integrity
or commercial viability merely by including a structure.

And it is not designed to prove in advance that Nature Finance works.

Its job is to make the underlying economic evidence sufficiently visible
that we can investigate where identifiable models exist, how they work,
what sustains them, where they remain prospective and where the evidence
contradicts prevailing narratives.

------------------------------------------------------------------------

## 15. Open Product Questions

Two questions remain deliberately unresolved at this stage. They should
be treated as product-development priorities rather than filled with
assumptions.

### Product economics

Follow the Money currently defines the economic system it studies more
precisely than the economic system sustaining the product itself.

Before substantial investment in coverage, interface complexity or data
depth, the project should identify:

-   the primary decision user;
-   the decision that becomes materially better because Follow the Money
    exists;
-   the actor willing to pay for that improvement;
-   the product or service through which that value is delivered;
-   the mechanism capable of sustaining the research infrastructure over
    time.

Possible models may include an editorial/reputation asset, institutional
data product, research service, subscription product, funded public-good
infrastructure or a combination of these. None is assumed by this Brief.

The product should eventually be able to answer its own question:

> **Who pays for Follow the Money, why, and what keeps them paying?**

### Product Model Gate

No major investment in custom interface development, systematic corpus
expansion or materially deeper per-Object research should begin until
the primary decision user, the decision improved by the product, the
value proposition and the likely Payer model have been selected.

Schema migration, methodology implementation, measurement of current
research economics **and continued longitudinal observation of already
included Objects** may continue before that decision. These are
necessary to understand the existing production system, preserve
time-sensitive evidence and evaluate the product options themselves.

The Gate restricts systematic expansion of coverage, materially deeper
research requirements for new Objects and major custom-interface
investment. It does **not** justify interrupting the observation history
of the existing corpus. Time-sensitive observations that are not
recorded when they occur may not be recoverable later.

This is a stage gate, not a requirement to know every detail of the
eventual business model. Its purpose is to prevent breadth, depth and
interface complexity from becoming commitments before the product knows
which decision it is designed to improve.

### Research economics

A living longitudinal corpus creates a maintenance obligation that grows
with the stock of records, not merely with new discovery.

Before corpus size becomes a success metric, the project should measure
at minimum:

-   research time per new Object;
-   time per update and reverification;
-   achievable weekly research throughput;
-   proportion of effort spent on maintenance versus new discovery;
-   how maintenance burden changes as the corpus grows;
-   which parts of ingestion, verification and monitoring can be
    automated without weakening evidentiary standards.

"Track change, not merely state" is only a viable product principle if
the research system can economically sustain the resulting maintenance
load.

Research Economics and Product Economics are therefore not independent
workstreams. The current cost of maintaining and updating records should
be measured immediately because it is observable under any product
model. The **target depth, breadth and service level** of the research
system should be set only after the primary decision user and product
model are chosen: an editorial product, institutional data product and
funded public-good infrastructure imply materially different research
economics.

------------------------------------------------------------------------

## 16. Success

Initially, success is not traffic or the number of database rows.

The first test is whether the product produces **better questions and
defensible answers**.

A successful dataset should make analyses possible that were difficult
to produce before, such as:

Which documented structures rely on Carbon revenues, and which of those
revenues are realised rather than prospective?

Which Biodiversity-payment mechanisms have identified, contracted or
realised buyers?

Which documented Nature payments ultimately have governments, donors or
commercial actors bearing the cost?

Which regulatory regimes have demonstrably produced transactions and
identifiable private Payers?

Which Payers or Payer classes recur across independent structures?

Which economic models have moved from prospective to contracted and then
to realised or continuing payments?

In mixed Vehicles, how material is the Nature-specific payment layer
relative to conventional commercial revenues where comparable data
exists?

Where have announced structures failed to produce public evidence of
raising, issuance, transactions or payments under a defined follow-up
protocol?

Which patterns recur within the research corpus, and which can be tested
more strongly within search-defined cohorts or enumerable populations?

Over time, success means becoming a useful reference for people trying
to understand where the Nature Finance market is actually moving.

The ultimate test remains simple:

> **Does following the money through this dataset tell us something
> about the emerging nature economy that we could not see by looking at
> individual deals, funds and announcements alone?**

If yes, the product is doing its job.

------------------------------------------------------------------------

## Core Proposition

**Follow the Money is a living research and data product reconstructing
the economic machinery behind Nature Finance. Rather than simply
cataloguing funds and instruments, it reconstructs how documented
structures actually work: where capital comes from, what it finances,
whether identifiable Nature-related payments exist, who bears those
payments, what they are paying for, why the payment occurs and what
keeps it in place. By continuously tracking real Vehicles, Mechanisms,
transactions and market developments --- while distinguishing
prospective claims from contracted and realised economics --- the
product uses financial flows as evidence for understanding the nature
economy we are actually building, not merely the one we talk about.**
