# Home Implementation Specification V1

**Status:** Product-approved implementation baseline

**Scope:** Public Home page only

**Purpose:** Define implementation behaviour, state, dependencies, responsive composition, destinations, and fallbacks without duplicating approved public copy

**Content sources:** [Opening Journey Working Copy V2](content/OPENING_JOURNEY_WORKING_COPY_V2.md) and [Remainder of Home Content Baseline V2](content/REMAINDER_HOME_CONTENT_BASELINE_V2.md)

## 1. Authority and implementation hierarchy

Implementation must follow this hierarchy:

1. Product Governance;
2. Methodological Constitution;
3. Product Brief;
4. approved Team 04 content baselines;
5. this implementation specification;
6. existing frontend implementation.

The frontend prototype is implementation precedent only. It does not override this specification.

This document does not reproduce or revise approved public copy. Component content must be sourced from the two approved Team 04 baselines linked above. Where this document names a heading or state, it does so only to identify the relevant content slot and behaviour.

## 2. Approved release principle

> **Dependency-blocked Home modules may remain absent until they can perform their approved user job.**

The intended Home architecture may therefore be longer than the released page.

Do not render:

- empty sections or headings;
- inactive anchors or navigation controls;
- disabled promises or calls to action;
- “coming soon” product theatre;
- speculative filters, queries, taxonomies, findings, update types, or publication promises;
- placeholder modules merely to preserve page anatomy.

Conditional absence must not transfer narrative ownership. An adjacent section must not absorb or re-explain the missing module's job. When a dependency resolves, the intended module must be able to enter its approved position without rewriting neighbouring sections.

## 3. Intended and launch-time sequences

### Intended full sequence

1. Global Header
2. Hero
3. Corpus Proof
4. Why Follow the Money
5. compact Nature ↔ Finance bridge
6. continuous Follow $1 money-map system
7. Database transition
8. Explore
9. Research & Analysis
10. What's Changing
11. How We Research
12. Participation
    - Stay Updated
    - Contribute
13. Footer

### Dependency-conditioned launch sequence

The likely initial sequence is:

1. Global Header
2. Hero
3. Corpus Proof, when supported metrics exist
4. Why Follow the Money
5. compact Nature ↔ Finance bridge
6. Follow $1
7. Database transition
8. Research & Analysis — pre-findings state
9. How We Research
10. Stay Updated, only when a real subscription action exists
11. Contribute, only when a real reviewed-submission route exists
12. Footer

Explore and What's Changing remain in the intended architecture but are absent until their gates pass.

## 4. Conditional render contract

| Module or element | Render condition | Behaviour when the condition fails |
| --- | --- | --- |
| Hero | Always | None |
| Hero record preview | At least one published public record has supported display fields | Use a single-column Hero; do not invent records |
| Corpus Proof | Canonically supported corpus measures exist | Omit unsupported measures; omit the band when it cannot provide meaningful proof |
| External context module | Source, edition, figures, and wording pass publication validation | Do not render unresolved figures, citations, or placeholders |
| Why FTM | Always | None |
| Nature ↔ Finance bridge | Always | Static paired composition |
| Follow $1 | Always | Ordered static sequence if enhanced interaction is unavailable |
| Database transition | A working generic Database destination exists | Home cannot pass launch verification without this destination |
| Explore | Meaningful supported Database entry points and approved labels exist | Entire module absent |
| R&A pre-findings state | Approved baseline content exists | None |
| R&A evidence-supported state | Canonical evidence or actual published analysis exists | Continue using pre-findings state |
| What's Changing | Typed and dated update model plus qualifying update items exist | Entire module absent |
| How We Research | At least one working deeper documentation route exists | Render only valid routes; never render dead actions |
| Stay Updated action | Operational subscription action and validated promise exist | Omit the action; prefer omitting the full module if it cannot perform its job |
| Contribute | Operational reviewed-submission route exists | Entire module absent |
| Footer item | Destination exists | Omit that item |

Gate evaluation happens before rendering a module's heading, landmark, anchor, navigation item, spacing, or background treatment.

## 5. Global Header

- Use a sticky header.
- Account for its height in anchor and sticky-region offsets.
- Include only functional primary routes and actions.
- Do not expose in-page links to conditionally absent sections.
- Preserve clear Nature Finance context around the Follow the Money name.
- Header contraction or transition on scroll is optional and must not carry meaning.

## 6. Hero

### Desktop anatomy

Use a two-column composition:

- proposition, approved product-definition slot, and generic Database action on the left;
- real record preview on the right.

The Hero renders completely without staged explanation. It does not preview the Follow-$1 questions or show the P-05 boundary.

### Generic Database action

The Hero's Database action opens the generic, unfiltered Database destination. It must not jump only to the record preview or transfer a hidden filter.

### Record preview

The record preview proves what is in the product. It does not perform a full economic reconstruction.

Preferred desktop state:

- one complete record;
- partial previous and next records where space and record count allow;
- persistent previous and next controls;
- textual position indicator;
- no autoplay.

Rules:

- use only published records and supported public fields;
- do not use invented examples, analytical archetypes, migration status, or unpublished data;
- changing a record does not alter Hero copy or its Database action;
- swipe or trackpad gestures may supplement visible controls but never replace them;
- a record is interactive only when a real destination exists;
- if a public record route exists, use it;
- otherwise, a supported Database result state containing that record may be used;
- if neither exists, the record remains non-interactive and must not receive link styling or pointer affordance.

When only one published record is available, show one static record without carousel controls. When no supported public record is available, omit the preview and use a single-column Hero.

## 7. Corpus Proof

- Render immediately after the Hero when supported measures exist.
- Use two to four canonically supported corpus measures.
- Each measure consists of a value and concise label from the approved data contract.
- Do not add narrative copy.
- Do not animate values.
- Do not mix external market context with corpus evidence.
- Treat counts as corpus measures, not market totals.
- Omit unsupported measures individually.
- Never render `[DATA PLACEHOLDER]` in production.

## 8. Why Follow the Money

Use the approved content slots from Opening Journey V2:

- section identifier and heading;
- external context module;
- scale-versus-mechanism statement;
- financial-structure statement;
- visible V1 research boundary.

Desktop may use a two-column composition with narrative and external context. The external module must be visibly identified as external context, include its source and date, and remain distinct from Corpus Proof.

This is a conventional reading section. Follow-$1 state changes do not begin here. Do not add return-source, payer, binding, or uncertainty explanations.

The P-05 boundary remains visible and is not hidden behind progressive disclosure.

## 9. Compact Nature ↔ Finance bridge

Treat the bridge as part of the transition from Why FTM into Follow $1, not as a separate full-screen chapter.

Desktop anatomy:

```text
Nature-side statement
          ↘
 Shared financial structure
          ↗
Finance-side statement
```

Rules:

- both approved perspective statements remain visible;
- a shared financial-structure element makes their relationship explicit;
- do not add a visible synthesis paragraph;
- do not add a perspective toggle or a second interaction system;
- the structure's position should visually continue into the money map so the interaction does not reset;
- provide a programmatic group label or accessible description expressing that the two perspectives meet at the financial structure.

## 10. Follow $1 — shared interaction model

### Purpose

Use one cumulative mental model. Do not reintroduce separate Money Machinery, numbered recap, or final summary diagram sections.

### Persistent map anatomy

The stable model reserves positions for:

```text
Capital provider
      │ capital
      ▼
Financial structure
      │ allocation / deployment
      ▼
Nature-related activity, asset, or intervention

Return/revenue source
      ▲ relevant payment/revenue
Payer
      │
Reason / binding
```

This is explanatory public architecture, not a canonical data graph.

The map must preserve these distinctions:

- capital provision and payment are separate relationships;
- capital provider and payer are separate roles, even when evidence identifies the same actor;
- Nature is not the payer by default;
- deployment does not prove ecological impact, additionality, success, or realised cashflow;
- expected return does not establish its source or realisation;
- reason and binding attach to the relevant payment relationship;
- unresolved information remains unresolved;
- unknown, none, and not applicable must not be visually collapsed when canonical data requires the distinction.

### Desktop composition

Use a two-column persistent region:

- sticky cumulative map: approximately 55–60%;
- scrolling state narrative: approximately 40–45%.

The map becomes sticky after the approved Follow-$1 introduction. Its top offset accounts for the Global Header. It releases before the Database transition.

### State activation

- Activate a state when its narrative block crosses a stable reading threshold, approximately 40–50% of the viewport.
- Use deterministic state boundaries rather than whichever block has the largest intersection ratio.
- Fast scrolling may skip transitions but must resolve to the correct state.
- Reverse scrolling restores the appropriate earlier cumulative state.
- Nodes keep stable positions across states.
- Previously introduced relationships stay visible.
- The current relationship receives emphasis without hiding prior context.
- State meaning must not require stopping at an exact scroll position.

### State sequence

| State | Map behaviour | Content source |
| --- | --- | --- |
| Introduction | Show capital token and stable empty map frame | Opening Journey V2, Follow $1 introduction |
| 1 — destination | Reveal capital provider, capital relationship, and financial structure | Opening Journey V2, State 1 |
| 2 — deployment | Reveal structure-to-Nature-related support relationship | Opening Journey V2, State 2 |
| 3 — return expectation | Reveal three equal outcomes | Opening Journey V2, State 3 |
| 4 — branch consequence | Visualise selected outcome without a new default paragraph | Opening Journey V2, State 4 |
| 5 — economic source | Reveal return/revenue-source relationship on the return-expected path | Opening Journey V2, State 5 |
| 6 — payer | Reveal payer separately from capital provider | Opening Journey V2, State 6 |
| 7 — reason/binding | Attach reason/binding to the relevant payment relationship | Opening Journey V2, State 7 |
| Completed model | Retain the accumulated selected model and approved integrity slot | Opening Journey V2, Completed model |

### Return-expectation branching

Expose three equal outcomes:

- Return expected;
- No financial return expected;
- Not established.

Use a semantic single-select group. No outcome receives default visual priority.

Users do not have to select a branch to continue. The authored sequence introduces all three outcomes before demonstrating the deeper return-expected path.

Branch behaviour:

- **Return expected:** open an unresolved money-back path. Do not complete the source, payer, or binding in advance.
- **No financial return expected:** retain the capital/deployment path as a valid complete outcome and draw no return loop.
- **Not established:** retain the expectation as explicitly unresolved and infer neither of the other outcomes.

The active Return expected branch remains visibly and semantically present through States 5–7. This continuation must not imply that return-seeking capital is normal, preferred, or more successful.

Provisional State 4 testing copy is not baseline public copy and does not render by default.

### Progressive disclosure within Follow $1

- State 5 source examples remain absent until publication validation.
- State 7 examples remain absent until Methodology and Database validate suitable public labels and grouping.
- Do not render empty disclosure controls.
- If validated later, secondary examples use an explicit disclosure beside the applicable state.
- The completed model contains no recap list or second diagram.

## 11. Database transition

- Begin after the persistent map releases.
- The completed map may remain visible in normal document flow but is no longer sticky.
- Use the approved Database-transition content slot from Opening Journey V2.
- The action opens the generic, unfiltered Database.
- Do not transfer a selected return branch, scroll state, query, filter, or inferred taxonomy.
- The Hero and Database-transition actions share the same destination contract.
- Do not add a standalone Explore module until its gate passes.

## 12. Explore — supported state only

Explore remains in the intended architecture directly after the Database transition.

It renders only when:

- Database and Schema confirm meaningful entry points;
- each entry maps to a supported query or documented Database state;
- Team 04 provides approved supported-state orientation and labels.

When active:

- show a small set of supported question-led entry points;
- retain a generic unfiltered Database action;
- do not reproduce the full filter system on Home;
- do not repeat Follow-$1 explanations;
- do not promote Nature Markets into a standalone Home taxonomy.

Before all gates pass, render no Explore heading, anchor, background band, disabled card, or placeholder.

## 13. Research & Analysis

### Pre-findings state

Use the approved pre-findings content slots from Remainder Home V2:

- section identifier;
- pre-findings heading;
- product-mode definition;
- primary research-question label and question;
- optional secondary-question disclosure.

The primary research question is content, not a finding. It is non-interactive unless a real destination is later approved. Do not use pointer cursor, hover elevation, arrow icon, link semantics, or card affordance.

### Routing Option 1 — approved

- Do not render an inline CTA in the pre-findings state.
- Global navigation provides the Research & Analysis route.
- Do not invent a CTA label or artificial destination.
- A section-level route may be proposed later only when meaningful published Research & Analysis exists.

### Secondary questions

- Keep secondary questions collapsed initially.
- Use the approved group label.
- Implement as an accessible disclosure or move the questions to the deeper route.
- Expanded items remain visibly identified as research questions, not findings.
- Do not make individual questions interactive without destinations.

### Evidence-supported state

Activate only when canonical evidence or actual published analysis supports it. It may contain one supported flagship analysis with:

- research question or title;
- evidence or corpus basis;
- supported result;
- limitation or status context;
- real destination.

Only this state may use the approved findings heading. Do not display chart shells, fabricated sample numbers, result placeholders, or a generic blog grid in the pre-findings state.

## 14. What's Changing

Render only when a typed and dated update model exists and qualifying items are available.

Each visible update requires, where supported:

- date;
- canonical update type;
- affected record, evidence item, analysis, or method;
- concise supported description;
- real destination where one exists.

Recommended initial display: three recent items plus the approved updates action.

Do not:

- use autoplay, ticker, or marquee behaviour;
- mix real-world events, newly discovered evidence, corrections, and publications without type labels;
- invent a sort order or definition of recent;
- render the approved prose without actual update evidence;
- render the section when no qualifying items exist.

## 15. How We Research

- Use the approved content from Remainder Home V2.
- Keep the trust statement compact and fully visible.
- Route the approved How It Works action to the accessible explanatory route.
- Route the approved Methodology action to the full methodology documentation.
- If a destination is external, make that destination behaviour clear.
- Do not replace the two actions with an ambiguous Learn more action.
- Do not add methodology cards, definitions, a process stepper, evidence taxonomy, or another flow diagram on Home.

## 16. Participation

Stay Updated and Contribute share a Participation region but remain separate user jobs and actions.

### Desktop composition

Use two sibling modules:

- Stay Updated: low-commitment subscription action;
- Contribute: higher-intent reviewed evidence or correction action.

Do not combine their forms, consent, data requirements, or success states.

### Stay Updated

- Render a subscription control only when it performs a real action.
- Do not state an unsupported frequency or content promise.
- The action may open an inline form or a working subscription destination.
- Validation, consent, error, and success states must be real.
- Prefer omitting the full module when no action exists; do not present a completed conversion panel with an inactive control.

### Contribute

- Render only when a working reviewed-submission destination exists.
- Keep the approved review-integrity statement visible beside the action.
- Do not expose the full contribution form on Home.
- The contribution flow does not write directly to canonical data.

## 17. Footer

- Follow the approved shared Footer requirements.
- Include only functional destinations.
- Do not expose inactive Home anchors.
- Do not reproduce unsupported Database presets or internal taxonomy.
- Do not duplicate Participation copy.
- Keep legal, privacy, contact, methodology, and primary product routes distinguishable.

## 18. Mobile behaviour

### General

- Use normal document flow.
- Do not reproduce desktop sticky-scroll behaviour.
- Do not convert every module into a full-height screen.
- Preserve narrative order when conditional modules are absent.
- Support reflow without horizontal page scrolling at 200–400% zoom.

### Hero and record preview

Order:

1. identifier;
2. heading;
3. approved product-definition slot;
4. generic Database action;
5. record preview;
6. supported Corpus Proof.

Show one full record with a visible next-record edge where multiple records exist. Use horizontal snap as an enhancement with labelled previous and next controls and a textual position indicator. Do not require swipe.

### Corpus Proof

- Use two columns when labels fit.
- Use one column at narrow widths or high zoom.
- Do not use a horizontal carousel.

### Why and bridge

- Keep the external context associated with its source.
- Keep the P-05 boundary visible.
- Stack the bridge as Nature-side statement → shared financial structure → Finance-side statement.
- Preserve the semantic group relationship.

### Follow $1 snapshots

Replace the persistent desktop map with cumulative static snapshots in this order:

1. introduction;
2. destination;
3. deployment;
4. three-way return branch;
5. branch consequence;
6. economic source, explicitly on the Return expected path;
7. payer, with Return expected still visible;
8. reason/binding, with Return expected still visible;
9. completed model;
10. Database transition.

Each snapshot contains its question heading, labelled current map, active branch where applicable, approved visible state copy, and semantic text equivalent. No interaction is required to understand all three return outcomes.

### Post-Opening modules

- Explore entry points become a short vertical list only when active.
- R&A shows the primary research question before the secondary disclosure.
- The R&A primary question remains non-interactive.
- Secondary research questions use a full-width accessible disclosure control.
- An evidence-supported R&A state shows one primary analysis, not a carousel.
- What's Changing uses a vertical typed and dated list, not horizontal cards or a ticker.
- How We Research uses two distinct full-width actions.
- Stay Updated and Contribute stack as separate panels inside one Participation region.
- Do not combine subscription and contribution forms.

## 19. Accessibility and semantic alternatives

### Semantic order and landmarks

- DOM order follows the visible narrative order.
- CSS must not create a materially different reading order.
- Conditionally absent modules are absent from both the visual layout and accessibility tree.
- Use one appropriately labelled region per rendered major module.
- Preserve a logical heading hierarchy.

### Money-map alternative

Provide one structured accessible description covering:

1. capital provider;
2. capital relationship;
3. financial structure;
4. supported Nature-related activity, asset, or intervention;
5. three return-expectation outcomes;
6. applicable source relationship;
7. payer distinct from provider;
8. reason/binding;
9. unresolved relationships.

Associate each accessibility-only text block from Opening Journey V2 with its relevant state.

Also provide semantic explanations for:

- the selected State 4 branch consequence;
- State 5 applying to the Return expected path and not equating source with investor return;
- State 7 reason/binding not guaranteeing continuation;
- the completed selected model in ordered form.

### Interactive controls

- Implement return outcomes as a semantic radio group, single-select tabs, or an equivalent correctly managed single-select pattern.
- Expose group name and selected value.
- User-triggered branch changes may use a polite announcement.
- Scroll-triggered changes do not produce repeated live announcements.
- Branch selection never moves focus automatically.
- Record controls, disclosures, forms, and actions are keyboard operable with visible focus.
- Record changes do not move focus automatically.
- Expanded disclosure state is programmatically exposed.
- Form errors are associated with their fields and announced.

Meaning must not depend only on motion, grayscale contrast, line pattern, node position, hover, card styling, or iconography.

## 20. Reduced-motion behaviour

Under `prefers-reduced-motion: reduce`:

- disable smooth scrolling;
- disable path drawing and node movement;
- use immediate state changes or the cumulative static snapshot sequence;
- retain the relationship between each state and its explanation;
- do not reveal every future relationship beside the first state;
- do not remove information otherwise provided by motion.

## 21. Non-JavaScript fallback

Render in semantic document order:

- static Hero and first supported record preview;
- supported Corpus Proof measures;
- complete Why FTM and bridge;
- ordered Follow-$1 snapshots;
- all three return outcomes;
- completed-model integrity slot;
- working generic Database link;
- R&A pre-findings state;
- active typed updates, when their gate passes;
- How We Research links;
- functional Participation links;
- Footer.

The same dependency gates apply. Nothing essential depends on an intersection observer, carousel script, branch selection, or disclosure script.

## 22. CTA and destination contracts

| Source | Action | Destination contract |
| --- | --- | --- |
| Global Header | Database route | Generic, unfiltered Database |
| Hero | Approved Database action | Generic, unfiltered Database |
| Hero record | Record action, when available | Public record detail |
| Hero record fallback | Supported record-result action | Database state containing the record |
| Database transition | Approved Database action | Generic, unfiltered Database |
| Explore entry | Approved future label | Supported documented query state |
| Explore generic action | Approved future action | Generic, unfiltered Database |
| R&A primary question | No action | Non-interactive in pre-findings state |
| Global Header | R&A route | Research & Analysis landing route |
| What's Changing | Approved updates action | Working updates destination |
| Update item | Item-specific action | Affected record, update, analysis, or method destination |
| How We Research | How It Works action | How It Works route |
| How We Research | Methodology action | Full methodology route |
| Stay Updated | Subscription action | Operational subscription flow |
| Contribute | Contribution action | Reviewed-submission workflow |
| Footer | Route-specific action | Functional destination only |

No Follow-$1 branch or current scroll state becomes a Database filter unless Database and Schema later approve and support that mapping.

## 23. Dependency and publication gates

Before a release is considered ready, verify:

- external context source, edition, figures, and wording;
- public P-05 wording alignment;
- published record availability and supported preview fields;
- supported corpus measures;
- generic unfiltered Database destination;
- supported Explore entry points and Team 04 labels, if Explore is active;
- canonical evidence for any finding, chart, result, or claim;
- typed update model and qualifying items, if What's Changing is active;
- How It Works and Methodology destinations;
- operational subscription action and validated promise, if Stay Updated is active;
- operational reviewed contribution route, if Contribute is active;
- publication validation for any State 5 examples;
- Methodology and Database validation for any State 7 examples.

A failed gate removes the dependent element. It does not permit substitute copy, fake data, or speculative UI.

## 24. Verification checklist

Before merging frontend implementation, verify:

- all rendered modules have a current user job;
- inactive modules leave no visible or semantic residue;
- conditional absence has not changed narrative ownership;
- Hero and Database-transition actions open the same generic unfiltered Database;
- record-preview interactions use only supported public data and destinations;
- Corpus Proof uses no placeholders or external market measures;
- desktop Follow $1 uses one cumulative sticky map;
- mobile Follow $1 uses cumulative static snapshots;
- all three return-expectation outcomes have equal status;
- the deeper path remains explicitly scoped to Return expected;
- the completed model has no duplicate recap or second diagram;
- the R&A pre-findings question has no interactive affordance or inline CTA;
- findings, updates, subscriptions, and queries pass their gates;
- all visible actions have working destination contracts;
- reduced-motion and non-JavaScript paths contain the complete semantic journey;
- public copy comes from the approved Team 04 baselines rather than component-local rewrites.
