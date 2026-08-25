# Explorer

**Status:** WORKING page; PLACEHOLDER taxonomy and filters
**Page job:** Provide a straightforward directory/database experience for finding and comparing documented Nature Finance structures.

## User jobs

- Find a known structure by name or keyword.
- Browse unfamiliar structures without first learning the research framework.
- Narrow roughly 100+ entries efficiently.
- Enter through questions such as where capital goes, what is financed, where returns or revenue come from, and who pays.
- Understand what is known, unknown, prospective, contracted, or realised without false precision.

## Core page structure

### 1. Orientation

**Status:** ACCEPTED purpose; WORKING copy

Briefly state what the directory contains and its boundary: a living research corpus of identifiable Nature Finance structures, not a census of the whole market. Avoid implying that listed structures are endorsed or successful.

### 2. Search

**Status:** ACCEPTED

Provide prominent search across supported public fields such as structure name and other canonically available text. Search behavior and indexing are implementation decisions, but results must not expose unpublished staging data.

### 3. Question-led quick filters / preset views

**Status:** WORKING interaction; PLACEHOLDER definitions

Offer a small set of understandable entry points based on user questions. Candidate directions include:

- Where is capital going?
- What does the structure finance?
- What generates return or revenue?
- Who pays?
- Where do Nature Markets matter?

These labels are not controlled vocabulary and must not silently redefine canonical concepts. Each preset must map to a documented, supported query before launch.

### 4. Scalable filters

**Status:** ACCEPTED need; PLACEHOLDER fields and taxonomy

For a corpus of approximately 100+ entries, quick filters alone will not scale. Provide a sidebar, filter drawer, or comparably scalable UI that supports multi-dimensional narrowing and clear reset/removal of selections.

Final filter fields, groupings, labels, values, counts, and combinations are **PLACEHOLDER pending Database & Schema**. Do not finalize them from legacy labels or website convenience. Public labels may simplify canonical concepts, but must preserve their meaning.

### 5. Results directory

**Status:** ACCEPTED; PLACEHOLDER card/row fields

Results should prioritize recognition and comparison. The exact fields shown on cards or rows depend on canonical availability. All values, tags, counts, and status signals must come from generated public data derived from the canonical source.

The interface must represent missingness and uncertainty honestly. It must not infer values for visual completeness.

### 6. Possible analytics below results

**Status:** OPEN / PLACEHOLDER

Lightweight aggregate views may appear below the directory if the data model, coverage, and claims rules support them. Their job would be to orient users, not to present unsupported market totals. Any aggregation must disclose denominator, coverage, missingness, and relevant evidence limits.

### 7. Newsletter CTA

**Status:** ACCEPTED element; WORKING copy

Provide a newsletter/update invitation after the directory or analytics area so users can follow additions, changes, and analysis.

## Language and integrity rules

- Use public questions and plain-language labels before internal categories.
- Do not expose Objects, Legs, Entities, Return Seeking, Protection, or other internal terms without explanation.
- Keep Capital Provider distinct from Payer wherever both appear.
- Do not collapse prospective, contracted, and realised economics into one undifferentiated claim.
- Do not turn Nature Markets into an overly broad catch-all filter.
- Treat filter totals as corpus counts, never market-size claims.
- Make the difference between “no evidence,” “unknown,” and “not applicable” visible where the canonical model supports it.

## Gated decisions

- **OPEN:** Final public page label: `Explorer`, `Database`, `Directory`, or another clearer label.
- **PLACEHOLDER:** Final filters, taxonomy, controlled vocabularies, and result fields.
- **PLACEHOLDER:** Supported comparison behavior.
- **OPEN:** Whether analytics belong on Explorer and which claims are methodologically valid.
- **DEFERRED:** Vehicle Details and its route/record structure.
