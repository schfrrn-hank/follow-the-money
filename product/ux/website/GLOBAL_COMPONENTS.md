# Global Components

**Status:** WORKING specification
**Scope:** Shared navigation, contribution, updates, newsletter, language, and footer behavior across the public website.

## Sticky header

**Status:** ACCEPTED

Use a sticky header so primary routes and the contribution action remain available as users move through longer pages.

### Main navigation

**Status:** ACCEPTED route set; WORKING labels

- `Home`
- `Explorer` or a clearer public label — **OPEN**
- `How It Works`
- `Research & Analysis`

Do not add internal taxonomy to the primary navigation. The name `Follow the Money` must retain clear Nature Finance context through the surrounding page language, descriptor, or equivalent framing; final brand treatment is outside this content specification.

### Persistent contribution CTA

**Status:** ACCEPTED function; WORKING wording

Keep an `Add a structure`-type CTA persistently available. Its job is to invite additions, corrections, and updates. Candidate wording includes `Add a structure`, but the final label and workflow remain **WORKING**.

Submissions enter a reviewed research/ingest process. They do not write directly to canonical data and must not be presented as immediately published.

## Understandable preset database views

**Status:** ACCEPTED principle; PLACEHOLDER views

Preset views may appear in navigation, menus, Home, Explorer, or footer only when their labels are understandable without knowledge of the internal framework. Each must map to an approved query over generated public data.

Do not expose labels such as Objects, Legs, Entities, Return Seeking, Protection, or any controlled vocabulary merely because it exists internally. Where a technical term is genuinely useful, explain it before asking users to navigate by it.

## Updates

**Status:** ACCEPTED shared element; PLACEHOLDER content model

Updates should make the living nature of the database visible. A shared update item should identify, where available:

- what changed;
- the type of change;
- when it changed or was documented;
- the affected record, analysis, or method;
- the supporting route or source.

Do not collapse a newly discovered source, a real-world event, a database correction, and an analytical publication into the same unlabeled status.

## Newsletter

**Status:** ACCEPTED shared element; WORKING copy and data handling

Use newsletter invitations on Home, Explorer, and Research & Analysis where they follow naturally from the user's job. The promise may cover new structures, material updates, analysis, and research notes. Final frequency, form fields, consent language, and delivery system remain **OPEN** and must comply with applicable privacy requirements.

## Contribution flow

**Status:** ACCEPTED purpose; WORKING workflow

The contribution experience should support at least:

- proposing a missing structure;
- correcting an inaccurate or outdated record;
- providing a new source or evidence;
- identifying one's relationship to the structure where relevant.

**PLACEHOLDER:** Exact fields, evidence requirements, moderation state, acknowledgements, and contributor identity treatment. These must align with research governance and the canonical ingest lifecycle.

## Footer

**Status:** ACCEPTED information architecture; WORKING labels

Include:

- a short description of Follow the Money as a living Nature Finance research database and analytical product;
- primary and useful secondary routes;
- Explorer/database route;
- How It Works;
- Research & Analysis;
- methodology/GitBook route;
- understandable preset database views only;
- `Contact`;
- `Contribute`;
- `Newsletter`;
- `Imprint`;
- `Privacy`.

Do not fill the footer with internal taxonomy or duplicate every possible filter.

## Global language rules

**Status:** ACCEPTED

- Use `Nature Finance` early enough that `Follow the Money` is not context-free.
- Prefer direct questions and concrete economic relationships over abstract framework labels.
- Distinguish investors/lenders/donors or other capital providers from buyers and ultimate payers.
- Use `structure` as practical working language only where it remains accurate; public terminology may change after Database & Schema work.
- Explain any unavoidable technical term in place.
- State uncertainty and missingness plainly.
- Never present database inclusion as endorsement or proof of impact.
- Never present the corpus as complete market coverage.
- Never fabricate counts, tags, statuses, findings, or example records.

## Accessibility and responsive behavior

**Status:** ACCEPTED requirement; implementation detail not specified

Sticky navigation, filter controls, card previews, flows, tickers, charts, newsletter forms, and contribution actions must remain understandable and operable across viewport sizes and input methods. Do not make meaning depend only on animation, hover, color, or a visual diagram; provide equivalent text and labels.

## Deferred component

**DEFERRED:** Vehicle Details and record-level component architecture. Do not infer its content model from temporary Explorer cards.
