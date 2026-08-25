# Home

**Status:** WORKING — established V3 structure and current copy
**Page job:** Explain the product, show that a real database exists, make its central question intuitive, and route visitors into exploration, analysis, methodology, updates, and contribution.

## Sequence

### 1. Hero and early product preview

**Status:** ACCEPTED structure and interaction direction; WORKING copy; PLACEHOLDER data labels

**User question:** What is this, and what can I do here?
**Job:** Establish Nature Finance context, the living database, and the promise of following actual economic structures. Show the product immediately.
**Element:** Use a classic two-column SaaS hero: proposition and calls to action on one side, with a carousel of real Database Record Cards on the other. The carousel is corpus/product proof, not interpretation: it should feature a small mix of recognizable and recently added or researched structures from the published database. Do not use analytical framework cards, archetypes, invented structures, or cards such as `Payment Vehicle` or `Mixed Forest Vehicle` in the Hero. Those belong in later analysis or explanatory sections where clearly labelled.

Record names, fields, tags, statuses, and displayed values must come from canonical published data. If that data is not yet available to the prototype, use visibly marked layout placeholders rather than fictional records or claims. The exact carousel motion, card count, and responsive treatment remain implementation decisions.

**Current working copy — preserve exactly:**

- Eyebrow: `NATURE FINANCE, FOLLOWED TO THE MONEY`
- Headline: `Nature needs capital. Where can it actually go?`
- Body: `Follow the Money is a living database of the funds, bonds, facilities and other structures financing Nature — tracing what they finance, who provides the capital, who ultimately pays, and what keeps the money moving.`
- Primary CTA: `Explore the database`
- Secondary CTA: `Why we built this`

**OPEN:** Whether “funds, bonds, facilities and other structures” should change after the Database & Schema pilot establishes stable public terminology.

### 2. Metrics band

**Status:** ACCEPTED element; PLACEHOLDER values and final measures

**User question:** Is there a substantive research corpus underneath this?
**Job:** Give immediate evidence of scale, research effort, and currency without repeating the product preview.

Candidate database-dependent measures:

- `[DATA PLACEHOLDER] structures researched`
- `[DATA PLACEHOLDER] geographies`
- `[DATA PLACEHOLDER] source references`
- `[DATA PLACEHOLDER] updated recently`

Do not invent values. Any external financing-gap or policy statistic must be clearly identified as external context, not a database metric.

### 3. Why Follow the Money

**Status:** ACCEPTED purpose; WORKING narrative and copy

**User question:** Why is following existing money useful when Nature needs much more finance?
**Job:** Move from abstract financing-gap discussion to observable economic machinery.

The section should communicate, in plain language:

- Nature Finance is often discussed through how much money is needed. Use current UNEP context to establish the scale of that need, with a direct source and date; do not hard-code an unsupported or stale figure into this specification.
- Closing the gap requires mobilising private capital alongside public and philanthropic finance.
- Capital comes with its own economic logic: it needs somewhere to go and moves into identifiable financial structures that allocate or deploy it toward Nature.
- When money is expected back, the structure needs a source for that money. Ecological value does not automatically create cash flow.
- Follow the Money therefore traces what could generate the money, who ultimately pays, why they pay, and what keeps the payment in place.
- Follow the Money starts with where money is already going, through which structures, and what economics keep those structures working.
- Documented flows can help us reason about which parts of the emerging nature economy are becoming economically real, without claiming to measure the whole market.

**CTA:** May anchor to Follow $1, link to How It Works, or remain without a CTA. **WORKING.**

### 4. Follow $1

**Status:** ACCEPTED concept, question sequence, and scroll-prototype direction

**User question:** What does “follow the money” mean in practice?
**Job:** Turn the research logic into a simple visual story before exposing methodology.

Use this question sequence:

> Where can it go? → What does it finance? → Do you expect money back? → What would generate that money? → Who ultimately pays? → What keeps them paying?

The visual should distinguish capital provision from payment without requiring internal model terms. It may link to **How It Works**.

### Why FTM → Follow $1 scroll sequence

**Status:** ACCEPTED prototype direction; WORKING visual execution

Prototype the transition from **Why Follow the Money** into **Follow $1** as a scroll-driven sequence so the argument develops from abstract need to a concrete economic journey:

1. establish the Nature Finance need or gap;
2. introduce the need to mobilise private capital;
3. reveal an identifiable financial structure as the place capital can go;
4. show capital moving into the structure and being deployed toward Nature;
5. introduce the question of whether money is expected back;
6. reveal the unresolved return/revenue source as `$ ?`;
7. develop that unresolved question into the Follow $1 sequence above.

This is an **Abstract → Real** transition: begin with the system-level financing problem, then progressively expose a concrete structure, money flow, return/revenue question, payer, reason, and binding. It should feel explanatory rather than decorative. Scroll position may control pacing, but meaning must not depend on animation alone; provide an equivalent readable sequence for reduced-motion settings, smaller screens, keyboard navigation, and non-visual access.

### 5. Explore the Machinery

**Status:** ACCEPTED section; PLACEHOLDER preset views

**User question:** Which part of the machinery do I want to inspect?
**Job:** Offer question-led entry points into Explorer using language visitors recognize.

Candidate prompts:

- Where is capital going?
- What does the structure finance?
- What generates the return or revenue?
- Who ultimately pays?
- What role do Nature Markets play?

These are working user questions, not approved taxonomy. Preset views must resolve to supported database queries and use understandable labels.

**CTA:** `Explore the database` or a context-specific view label. **WORKING.**

### 6. What are we finding?

**Status:** ACCEPTED role; PLACEHOLDER analysis content

**User question:** What is Follow the Money learning from the corpus?
**Job:** Preview Research & Analysis and clearly distinguish interpretation from user-led exploration.

**Explore the Machinery** means the user interrogates the database. **What are we finding?** means Follow the Money interprets the evidence.

Provide a visual/editorial container for supported analysis. Potential questions include where returns come from, who provides capital versus who pays, how structures depend on Nature Markets, when payments are voluntary or bound, and what moves from prospective to contracted to realised. These remain research questions until canonical evidence supports findings.

**Rule:** Do not invent findings, charts, sample sizes, or quantitative claims.

### 7. Nature Markets treatment

**Status:** OPEN placement decision; ACCEPTED conceptual relevance

Nature Markets matter where they create or organize payment relationships: who pays, for what, why, under what rules, and whether the payment supports a structure's economics. Follow the Money must not be framed as only a carbon- or biodiversity-market database.

Product HQ must decide whether this treatment belongs:

- as a short standalone Home section;
- within Why Follow the Money;
- within Explore the Machinery;
- or primarily within Research & Analysis.

Until decided, preserve the concept without assigning a fixed standalone section.

### 8. What's changing

**Status:** ACCEPTED element; PLACEHOLDER feed content

**User question:** Is this database alive, and what has changed?
**Job:** Demonstrate that structures and evidence evolve.

Use a lightweight updates/ticker treatment for events such as raises, closes, contracts, realized payments, failures, revised evidence, and new records. Display only changes supported by canonical data and evidence. Link to the relevant destination when available.

### 9. Methodology and credibility

**Status:** ACCEPTED

**User question:** Why should I trust this, and how was it researched?
**Job:** Establish explicit definitions, evidence rules, uncertainty, and transparent methodology without placing the full methodology on Home.

Include a short credibility statement and routes to **How It Works** and the full methodology/GitBook. Do not imply that inclusion is endorsement, ecological success, commercial viability, or complete market coverage.

### 10. Newsletter

**Status:** ACCEPTED element; WORKING copy and form behavior

**User question:** How can I follow new structures, evidence, and analysis?
**Job:** Offer a low-friction subscription to product and research updates before the final contribution ask.

### 11. Contribute CTA

**Status:** ACCEPTED purpose; WORKING wording and workflow

**User question:** Can I add, correct, or update something?
**Job:** Make the living database visibly collaborative.

Candidate prompts:

- Are you working on one of these structures?
- Is something wrong or outdated?
- Know something we are missing?

Use an `Add a structure`-type action, with final wording **WORKING**. The contribution route must not bypass research review, evidence requirements, or canonical-data governance.

### 12. Footer

**Status:** ACCEPTED requirements

Use the shared footer specified in [GLOBAL_COMPONENTS.md](GLOBAL_COMPONENTS.md).
