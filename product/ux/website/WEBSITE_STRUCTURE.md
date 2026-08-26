# Website Working Product Spec

**Status:** WORKING — Product HQ baseline
**Scope:** Public website structure, content, elements, and user journeys; not visual design or implementation

## Authority and change control

This specification records the current Product HQ website baseline. It is subordinate to, and must remain consistent with:

1. `governance/01_PRODUCT_BRIEF_v1.3_FINAL.md`
2. `methodology/02_METHODOLOGICAL_CONSTITUTION_v1.2_FINAL.md`
3. the approved Data Model and canonical research data

The website is a public output and data consumer, not a source of methodological or factual truth. Where this specification conflicts with an upstream source, the upstream source governs. Any website change that implies new product scope, methodology, inclusion rules, evidence standards, database semantics, or factual claims is a **proposal requiring Product HQ approval**.

## Status vocabulary

- **ACCEPTED** — Product direction approved as the baseline.
- **WORKING** — Direction retained, but content or execution still needs refinement.
- **PLACEHOLDER** — Cannot be finalized until canonical data, Database & Schema, or Research supplies the answer.
- **OPEN** — Product decision remains unresolved.
- **DEFERRED** — Explicitly outside the current website baseline.

## Product role

**ACCEPTED:** Follow the Money is a public research product combining **Database + Analysis + Framework/Methodology + Editorial/Research**. It is not merely a database interface.

**ACCEPTED:** The website should help people understand how Nature Finance works economically by following documented money flows and payment relationships.

**ACCEPTED:** The core public progression is:

> Show the product → explain why following money matters → make the journey of one dollar intuitive → let users explore → interpret the evidence → show change over time → establish credibility → invite continued engagement and contribution.

On Home, this progression should move **Abstract → Real**: show real database records first; establish the system-level Nature Finance need; reveal the financial structure and economic machinery into which capital moves; then turn the unresolved return/revenue question into the Follow $1 journey. The Why Follow the Money → Follow $1 transition is to be tested as a scroll-driven visual sequence, with an equivalent non-animated and accessible reading path.

## Primary user jobs

Visitors should be able to:

- understand within seconds what Follow the Money is and that a real research database sits underneath it;
- explore documented Nature Finance structures without learning the internal framework first;
- understand where capital goes, what it finances, whether and how money comes back, and who ultimately pays;
- distinguish the database from Follow the Money's interpretation of it;
- understand the research approach and reach the full methodology;
- follow updates, subscribe, correct records, or contribute a missing structure.

## Public information architecture

| Route | Status | Role |
| --- | --- | --- |
| Home | ACCEPTED | Introduce the product, its thesis, database, explanatory model, analysis, and ways to engage. |
| Explorer / clearer public label | WORKING | Search and browse the research corpus using understandable questions and filters. |
| How It Works | ACCEPTED | Explain the one-dollar journey and research framework at Feynman level, then route to methodology. |
| Research & Analysis | ACCEPTED | Provide context and publish evidence-led analysis without overstating the corpus. |
| Vehicle Details | DEFERRED | Record-level experience to be defined after the Database & Schema pilot. |

## Page relationships

**ACCEPTED:** Use progressive disclosure:

`Home → Explorer or Research & Analysis → How It Works → full methodology / GitBook`

Home previews the database and analysis but does not duplicate either destination. Explorer lets users interrogate the corpus. Research & Analysis contains Follow the Money's interpretation. How It Works explains the research logic. Full methodological detail belongs in the documented methodology route.

## Cross-product principles

- **ACCEPTED — Every section has a user job.** Remove, merge, or revise sections that cannot explain why the visitor needs them there.
- **ACCEPTED — Show before explaining.** Put recognizable product/database objects early.
- **ACCEPTED — Corpus proof before interpretation.** The Home Hero uses real published Database Record Cards, not analytical archetypes or framework cards. Analysis remains a distinct later layer.
- **ACCEPTED — Recognition over framework knowledge.** Lead with questions and concepts users already understand.
- **ACCEPTED — Feynman over finance jargon.** Explain simply before adding precise terminology.
- **ACCEPTED — No unexplained internal taxonomy.** Terms such as Objects, Legs, Entities, Return Seeking, or Protection must not appear as self-explanatory public navigation or filters.
- **ACCEPTED — No fabricated data or findings.** Database counts, metrics, tags, categories, and analyses remain placeholders until supported by canonical data.
- **ACCEPTED — Separate context from corpus evidence.** Label external Nature Finance statistics distinctly from Follow the Money database statistics.
- **ACCEPTED — Research corpus, not census.** Public copy must not imply complete market coverage or treat absence from the database as absence from the market.

## Current page specifications

- [Home implementation specification](HOME_IMPLEMENTATION_SPEC_V1.md) — Product-approved structural and interaction baseline for implementation
- [Home](HOME.md)
- [Explorer](EXPLORER.md)
- [How It Works](HOW_IT_WORKS.md)
- [Research & Analysis](RESEARCH_ANALYSIS.md)
- [Global Components](GLOBAL_COMPONENTS.md)

## Deferred and gated work

- **DEFERRED:** Vehicle Details.
- **PLACEHOLDER:** final Explorer filters and taxonomy.
- **PLACEHOLDER:** database counts and quantitative claims.
- **PLACEHOLDER:** controlled vocabulary for return/revenue sources and other public-facing categories.
- **DEFERRED:** forcing records into a 2×2/quadrant visualization; the underlying variables may be tested separately where evidence supports them.
- **OPEN:** final public label for Explorer.
