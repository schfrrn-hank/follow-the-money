# Legacy Field Disposition — F-Register → Canonical Model

**Artefact type:** field-level migration disposition
**Status:** RECOMMENDATION — NON-CANONICAL. Input to a Data Model decision.
**Scope:** all 22 field names occurring in `database/legacy/nature_funds_register.yaml.md`
**Evidence base:** `v1_legacy_profile.md` (mechanical), `v1_pilot_reencoded.yaml` (12 records)
**Produced:** 2026-08-25, branch `data/v1-minimum-model`

## Definitions used

| Disposition | Meaning |
|---|---|
| **KEEP** | Semantics survive substantially unchanged. The field maps to a canonical field of the same meaning. |
| **MODIFY** | The information remains useful but must be re-represented, decomposed or renamed downstream. The legacy field does not survive in its current shape. |
| **DROP FROM CANONICAL MODEL** | A legacy analytical or publication field that should not govern the new canonical representation. |

**Dropping from the canonical model does not mean deleting historical information.** Legacy values remain in the immutable legacy file, and are carried into pilot records inside a clearly marked `legacy_snapshot` block that governs nothing. Where a dropped field is worth surfacing publicly, it may be recreated as a **derived analytical view** — provided a derivation rule exists. Where no derivation rule exists, the field can only be frozen, not derived.

**Deterministic migration** means: an automated transformation can produce the canonical value from legacy content alone, with no human judgement and no new evidence.

## Summary

| Disposition | Fields | Count |
|---|---|---:|
| KEEP | `id`, `name` | 2 |
| MODIFY | `type`, `size`, `geo`, `instrument`, `flow`, `payer_obligation`, `capital`, `status`, `scope`, `market_role`, `enabler_ref`, `sources`, `updated`, `note` | 14 |
| DROP FROM CANONICAL MODEL | `quadrant`, `anchor`, `mismatch`, `confidence`, `nature_thesis`, `board_a` | 6 |

Deterministic migration is possible for **2 of 22** fields (`id`, `name`). All 20 others require human or evidence review. This is the single most consequential number in this document: **there is no automated migration of this corpus.**

---

# KEEP

## `id`

- **Current semantic payload.** Stable record identifier, pattern `F-nn`, assigned in intake order. 134 distinct values in the range F-01…F-136; F-19 (deleted) and F-64 (moved to the enabler register) are retired and documented in-file.
- **Proposed disposition.** **KEEP** as `legacy_id`.
- **What must be preserved.** The identifier itself; the retirement of F-19 and F-64; the fact that identifier order is intake order and carries no analytical meaning. 62 records cross-reference other F-IDs in prose, so the identifier space must remain resolvable after migration.
- **Deterministic migration.** Yes.
- **Human/evidence review.** No — with one caveat. `legacy_id` is not the canonical primary key. The pilot produced `F-04#MSLF2` and `F-128#habitat-bank` because one legacy record can resolve to more than one Object under D2. The relationship between `legacy_id` and `object_uid` is one-to-many and requires review per record.

## `name`

- **Current semantic payload.** Object name as used by the researcher. 134 distinct values, no duplicates. Some names carry disambiguation (`Mirova Sustainable Land Management Fund (MSLF1 + MSLF2)`, `Kering Regenerative Fund for Nature (+ LVMH ACT for Biodiversity)`).
- **Proposed disposition.** **KEEP**.
- **What must be preserved.** The name string. Where a name contains a disambiguating parenthetical covering two structures, that is an Object-multiplicity signal and must not be lost when the name is cleaned.
- **Deterministic migration.** Yes for the string.
- **Human/evidence review.** Only for the ~4 records whose name encodes more than one structure.

---

# MODIFY

## `type`

- **Current semantic payload.** Free-text description of legal and commercial form, 129 distinct values across 134 records. Routinely carries analytical and lifecycle content as well as form: `Konzeptionelles Framework — Resilience Bond (Cat-Bond-Variante + Project-Finance-Hybrid). NIE EMITTIERT.`; `Projektentwicklungs-Plattform (Software/Tech, Forest Carbon) — KEIN Fonds, kein Investor`.
- **Proposed disposition.** **MODIFY** — decompose into `object_class` (vehicle / mechanism / neither / unresolved), a legal-form descriptor, and lifecycle states.
- **What must be preserved.** All three payloads. In the pilot, `F-118`'s entire lifecycle state (`never_established`) lives in this field, and `F-97`'s and `F-122`'s object-class problem is visible only here.
- **Deterministic migration.** No. 129 free-text values, with lifecycle claims embedded in prose in at least 7 records.
- **Human/evidence review.** Yes, per record. `object_class` is B2 condition 1 and the pilot could not resolve it for 3 of 12 records even with the full text in front of it.

## `size`

- **Current semantic payload.** A single free-text string holding every quantity known about the record. 77 of 134 contain two or more distinct amounts. Economic type is asserted inside the string (`Ziel` 46, `AUM` 22, first close 12, committed 11, raised 7, issuance 5). 28 strings contain a negation or unknown qualifier. Two records carry explicit non-mixing instructions inside the value itself.
- **Proposed disposition.** **MODIFY** — decompose into typed amounts under F8 (`value`, `currency`, `economic_type`, `basis`, `period`).
- **What must be preserved.** Every amount; its economic type; its date or period; its approximation markers (`ca.`, `~`, 53 records); its attribution (`F-128` distinguishes manager AUM from fund volume in the same string); and the non-mixing instructions.
- **Deterministic migration.** No. Amount extraction is partially automatable; **economic typing is not**, and typing is the entire point (F8: these values must not be treated as interchangeable).
- **Human/evidence review.** Yes, per record. The pilot additionally found **three amounts with no valid `economic_type` in F8**: an expected deployment scale (`F-116`, "≥$50m expected financing"), a revenue projection (`F-128`, "~£17m over 10 years"), and contracted volumes with no price (`F-37`, `F-97`, `F-114` — unit counts, not money). F8's amount ontology needs extension before this field can be migrated.

## `geo`

- **Current semantic payload.** Free text, 114 distinct values across 134 records. 87 contain a parenthesis or slash carrying a qualifier alongside a place.
- **Proposed disposition.** **MODIFY** — a list of jurisdictions/regions plus a retained free-text qualifier.
- **What must be preserved.** Multi-jurisdiction records (`LATAM (Panama, Mexiko) / global`), the distinction between an Object's domicile and its area of activity (currently conflated), and the qualifiers (`Schwerpunkt`, `Sitz`).
- **Deterministic migration.** Partially — a gazetteer can normalise place names. The domicile/activity distinction cannot be recovered from the string.
- **Human/evidence review.** Yes, where the string mixes domicile and activity.

## `instrument`

- **Current semantic payload.** Free text, median 115 characters, max 530. Describes the financial mechanics: instrument form, tranching, terms, credit methodologies, covenant structures. This is where the pilot found most of its `conditionality` and `binding_instrument` evidence.
- **Proposed disposition.** **MODIFY** — the content redistributes across `capital_type` on `capital_in` Legs, `conditionality`, `contracted_term`, `binding_instrument`, and `nature_focus`.
- **What must be preserved.** All of it. `F-134`'s sustainability-linked loan conditions, `F-10`'s variable-coupon mechanics, `F-114`'s concessional loan terms (~1% p.a., 25 years, 5-year grace — the pilot's only evidenced concessionality) and `F-128`'s Conservation Covenant all live here and nowhere else.
- **Deterministic migration.** No.
- **Human/evidence review.** Yes, per record, and it is the highest-yield field to review: it produces Leg-level structure that no other field carries.

## `flow`

- **Current semantic payload.** Free text, median 69 characters, describing where money comes from. It is the register's closest thing to a revenue model, compressed into one string per record. `F-37`: `Timber (Floor) + Removal Credits (Microsoft 8M bis 2043, Meta 1,3M bis 2038); Verra VM0047 Erstausgabe` — two revenue sources, two named counterparties, two contract horizons and a methodology in one value.
- **Proposed disposition.** **MODIFY** — decompose into `revenue_in` Legs with `revenue_source_class`, `nature_relationship`, `realisation` and counterparties.
- **What must be preserved.** Every distinct revenue relationship; the ordering and hierarchy language (`Floor`, `+`, `Co-Benefit`) which carries materiality signals; and the explicit negatives (`kein Markt-Cashflow`, `keiner im Marktsinn`).
- **Deterministic migration.** No. A single string routinely holds two to four relationships whose separation requires judgement, and the B4/B5/B8 classification of each is exactly the constitutional work.
- **Human/evidence review.** Yes, per record. In the pilot this field alone produced 13 of the 30 Legs.

## `payer_obligation`

- **Current semantic payload.** Free text, minimum 3 characters, median 63. Populated on 134/134 records — **including the 10 that explicitly state no Nature-bound obligation exists**, and including records where the value names a capital provider rather than a payer. It routinely holds several distinct relations at once (`F-114`: an offtake buyer and a concessional lender in one string).
- **Proposed disposition.** **MODIFY** — decompose into the payer block on `existence` Legs: `payer_state`, payer entity/class, `payment_object`, `payment_driver`, `payer_benefit`, `binding_instrument`.
- **What must be preserved.** The named counterparties; the explicit negatives, which are evidence and not emptiness; the distinction between a payer and a capital provider that the field currently collapses; and the qualifier language.
- **Deterministic migration.** **No, and emphatically not.** The field's 100 % completeness is a writing convention, not payer coverage. An automated migration would convert 134 populated strings into 134 payer records, of which the pilot suggests fewer than half are payers at all.
- **Human/evidence review.** Yes, per record. This is the field where a bad migration would do the most damage to the product's core claim.

## `capital`

- **Current semantic payload.** One value from `{institutional, blended, philanthropic, corporate, public, retail}` plus one out-of-vocabulary `n/a`. Conflates **provider class** (institutional, corporate, public, philanthropic, retail) with **capital structure** (`blended`, used on 54 of 134 records as a container for a combination recorded nowhere).
- **Proposed disposition.** **MODIFY** — split into (a) `capital_type` as a **list** per `capital_in` Leg, (b) provider class on the Entity, and (c) `blended` as a **derived** Object observation (more than one `return_expectation` across `capital_in` Legs).
- **What must be preserved.** The provider-class signal, which is real. Nothing else: `blended` as an assertion carries no recoverable content.
- **Deterministic migration.** No. The pilot's `F-04` is the demonstration: legacy `capital: blended`, three evidenced `capital_in` Legs, and **all three return expectations `unclear`** — so blendedness in the constitutional sense (E6) cannot be derived from the evidence the record contains. The legacy field asserts something the corpus does not support.
- **Human/evidence review.** Yes, per record, and for the 54 `blended` records it requires **new evidence**, not merely re-reading.

## `status`

- **Current semantic payload.** `verified` (116) / `needs_review` (18). The documented third value `stub` occurs **zero times** despite a hygiene rule attached to it in the file; the concept survives as the uppercase token `STUB` inside `note` on 5 records, 4 of which are `verified` or `needs_review`.
- **Proposed disposition.** **MODIFY** — re-represent as a research-workflow state, explicitly separated from evidence confidence and from lifecycle.
- **What must be preserved.** The workflow signal; the STUB-in-prose cases, which are records the register itself says should not be cited; and the audit fact that `stub` was documented and never used.
- **Deterministic migration.** Partially — `verified`/`needs_review` maps mechanically. The STUB cases do not, and mapping them wrongly would promote records the register explicitly withholds.
- **Human/evidence review.** Yes for the STUB cases and for the 10 records that are simultaneously `confidence: low` and `status: verified` — a combination the two fields cannot both be describing correctly.

## `scope`

- **Current semantic payload.** `core` (114) / `adjacent` (16) / `out` (4). An inclusion judgement that predates B2 and does not implement it.
- **Proposed disposition.** **MODIFY** — replaced functionally by the four-part B2 qualification block; retained as a legacy pointer.
- **What must be preserved.** The `out` records (4) as documented boundary cases under B10, and the `adjacent` judgement as a research signal about where the analyst thought the boundary ran.
- **Deterministic migration.** **No, and the mapping is not even approximately safe.** In the pilot, `scope: core` records include `F-134` and `F-04` (both `qualification: unresolved`) and `scope: adjacent` includes `F-118` (`does_not_qualify`) and `F-122` (`unresolved`). `scope` and B2 disagree in both directions.
- **Human/evidence review.** Yes, per record. This is the field behind open decision MD-02 (disposition of legacy records that do not pass B2).

## `market_role`

- **Current semantic payload.** `fund` (81) / `instrument` (29) / `operator` (23) / one free-text value. **Not documented** in the file's own schema table. Mixes Object class (fund, instrument) with the actor's role in the market (operator).
- **Proposed disposition.** **MODIFY** — the class component feeds `object_class`; the operator component is a role and, under D1, roles belong to relationships rather than permanently to Entities.
- **What must be preserved.** The `operator` signal, which usually marks records where the Object may be an operating company rather than a Vehicle — precisely the B1 problem the pilot hit on `F-97`.
- **Deterministic migration.** No. `fund` does not reliably mean Vehicle (`F-121` is a fund with no investors; `F-116` is a fund whose existence is unresolved), and `instrument` is used for `F-128`, which the `type` field describes as a habitat bank inside a unit trust.
- **Human/evidence review.** Yes, per record.

## `enabler_ref`

- **Current semantic payload.** Free text, 44 distinct values. `none` on 43 records; `VCM` on 29; 36 singletons. Mixes markets, legal regimes, standards, accounting standards and named counterparty contracts in one field. Only 2 of 134 records use the sibling enabler register key (`E-02`).
- **Proposed disposition.** **MODIFY** — re-represent as typed `nature_market_relationships` (market reference, canonical status, relationship type, affected Legs), with standards and legal instruments routed elsewhere.
- **What must be preserved.** Every named market, regime, standard and contract; and the parenthetical qualifiers that distinguish the four `none (…)` variants from bare `none`.
- **Deterministic migration.** No. The pilot found `enabler_ref: VCM` on `F-04`, a record with no carbon revenue, credit, offtake or methodology anywhere in it — a relationship asserted by the field and by nothing else. An automated migration would create a market dependency that the evidence does not support, on an unknown number of the 29 `VCM` records.
- **Human/evidence review.** Yes, per record, plus a reconciliation against the enabler register (which is outside this repository).

## `sources`

- **Current semantic payload.** A list of 1–5 free-text strings per record; 324 total; mean 2.4. Mixes external sources with research-process notes (39 strings are `Websearch-Validierung`/`Web-Verifikation` plus a date) and internal vault objects (45 strings are wikilinks, claims-register IDs or intake-note paths). **Record-level only** — nothing links a source to an observation.
- **Proposed disposition.** **MODIFY** — a canonical source register with stable source IDs, plus observation-level evidence pointers carrying `linkage`, `statement` and `confidence`.
- **What must be preserved.** Every source string; the distinction between an external source, a research-process note and an internal vault object; and, critically, **the fact that linkage is record-level**. The pilot's 151 evidence pointers resolve as `record_level_only` 123 times, `explicit` 25 times and `absent` 3 times. Migrating without recording that would manufacture provenance.
- **Deterministic migration.** Partially — strings can be lifted into a source register mechanically. **Observation-level linkage cannot be reconstructed at all**; it does not exist in the input.
- **Human/evidence review.** Yes. Re-establishing which source supports which observation requires re-reading the sources, not re-reading the record.

## `updated`

- **Current semantic payload.** One ISO date per record: the last time anything in the record changed. 2026-06 (55), 2026-07 (67), 2026-08 (12).
- **Proposed disposition.** **MODIFY** — split into per-observation verification dates and a record-level last-touched date.
- **What must be preserved.** The date, and the fact that it is record-level. In the pilot, `F-10` (`updated: 2026-06-10`) carries realisation states that are two and a half months stale, and nothing in the record says which of its facts were checked then.
- **Deterministic migration.** The scalar migrates trivially. Per-observation dates cannot be reconstructed.
- **Human/evidence review.** Yes, for anything time-sensitive — which under E12 includes every Payer claim.

## `note`

- **Current semantic payload.** Free text on 107/134 records, up to 2,287 characters. Carries the register's actual control vocabulary: `PROMOTION-TRIGGER` (11), `HÄRTEGRAD` (11), claims-register cross-references (22), Hank references (21), `ENRICHMENT` (6), `STUB` (5), `Existenz-Bar` (4), `ABGRENZUNG` (4), `KORREKTUR` (3), `CAUTIONARY` (1). None of these is a field.
- **Proposed disposition.** **MODIFY** — decompose into: analyst interpretation (evidence, `statement: analyst_interpretation`), promotion triggers (research-workflow), evidence-hardness judgements (`HÄRTEGRAD`/`Existenz-Bar` → evidence confidence), disambiguation statements (`ABGRENZUNG` → Object identity), correction history (→ change log), cross-references (→ relationship register).
- **What must be preserved.** All of it. The pilot drew constitutional reasoning from this field repeatedly: `F-97`'s B8 conclusion (`Passagier auf der Carbon-Tonne`), `F-118`'s structural blocker, `F-122`'s inclusion-decision reversal, `F-128`'s explicit refusal to promote the revenue projection.
- **Deterministic migration.** No.
- **Human/evidence review.** Yes, per record. Note that `HÄRTEGRAD` and `PROMOTION-TRIGGER` appear almost exclusively on recent intake (F-123 upward plus F-57/F-84), so the convention is younger than the corpus and unevenly applied — migration must not treat its absence as a judgement.

---

# DROP FROM CANONICAL MODEL

## `quadrant`

- **Current semantic payload.** The Anchor Matrix quadrant: `revenue_case` (91), `protect` (19), `unclear` (12), `underwritable` (11), `protection` (1, a spelling variant). The documented value `charge` occurs zero times, having been retagged to `underwritable` on 2026-06-25 for "matrix consistency".
- **Proposed disposition.** **DROP FROM CANONICAL MODEL.** Product Brief PB-10.c is explicit: the Anchor Matrix is the intellectual predecessor of the current operational model, not a parallel canonical taxonomy, and legacy `quadrant` must not independently govern classification.
- **What must be preserved.** The legacy value per record, frozen, for provenance and for the Framework layer. The `protect`/`protection` split and the retagging event should be preserved as data-quality history.
- **Deterministic migration.** Not applicable — the field is not migrated. **A derived recreation is not currently possible**: no derivation rule from canonical fields to quadrant exists, and the pilot suggests one would be hard to write, because `underwritable` is 11/11 collinear with `anchor: mandate` by an explicit retagging rule rather than by observation. Deriving quadrant from canonical data would in practice mean deriving it from `payment_driver: obligation`, which would re-import the matrix through the back door.
- **Human/evidence review.** Required only if Product decides to recreate the matrix as a derived view. That decision is open (audit register MD-13) and it needs a derivation rule that does not yet exist.

## `anchor`

- **Current semantic payload.** `contract` (64) / `voluntary` (30) / `none` (12) / `mandate` (12) / `sovereign` (12) / `standard` (4). Simultaneously a **demand-origin** claim, a **binding** claim and a **payer-type** claim.
- **Proposed disposition.** **DROP FROM CANONICAL MODEL.** Its three payloads are separated in the candidate model into `payment_driver` (E8), `binding_instrument` (E10) and payer class (E3) — and E10 states explicitly that the origin of demand and the instrument binding a specific payment are separate questions.
- **What must be preserved.** The legacy value, frozen. And the analytical intuition, which is sound: `anchor` was trying to say what keeps the payment in place, which is the product's core question. It was doing it in one field.
- **Deterministic migration.** **No, in either direction.** `anchor: mandate` on `F-128` maps to `payment_driver: obligation` + `binding_instrument: statutory_or_regulatory_rule`; `anchor: contract` on `F-121` maps to `payment_driver: discretionary` + `binding_instrument: contract`; `anchor: sovereign` on `F-114` maps to a payer class and leaves `payment_driver: unknown`. The mapping is many-to-many and lossy both ways.
- **Human/evidence review.** Yes, for every record where `anchor` is currently the only payer evidence — which, given `payer_obligation`'s median length of 63 characters, is a large share of the corpus.

## `mismatch`

- **Current semantic payload.** A prefix (`watch` 66, `no` 49, `yes` 8, boolean `false` 7 from unquoted `no`, `n/a` 4) plus a free-text justification of median 102 characters. The prefix answers a question internal to the Anchor Matrix: do corner, instrument and capital agree?
- **Proposed disposition.** **DROP the prefix FROM CANONICAL MODEL; MODIFY the justification.** The prefix is a matrix-internal consistency flag and has no meaning outside the matrix. The justification is the single richest source of analyst reasoning in the corpus and must survive as evidence with `statement: analyst_interpretation`.
- **What must be preserved.** Every justification string. The prefix, frozen, for provenance. The serialisation defect (7 records parsed as boolean) as a data-quality note.
- **Deterministic migration.** No. The justification text carries constitutional reasoning that has to be re-read against B2, C3 and E-series rules.
- **Human/evidence review.** Yes, per record. In the pilot, `mismatch` supplied the decisive evidence for `F-118`'s structural blocker and `F-134`'s and `F-122`'s classification problems.

## `confidence`

- **Current semantic payload.** `high` (65) / `medium` (55) / `low` (14), documented as a source-strength scale. A **record-level scalar**.
- **Proposed disposition.** **DROP FROM CANONICAL MODEL** as a record-level field. Confidence is a property of an observation, not of a record.
- **What must be preserved.** The legacy value, frozen, as an input to the human review that will set observation-level confidence — but only as an input.
- **Deterministic migration.** **No, and copying it down to observations would be actively wrong.** `F-114` is `confidence: high` on a single aggregator link reached via a newsletter; `F-134` is `confidence: high` on five independent sources including an EIF press release. Propagating one scalar to every observation in both records would assert the same evidential strength for both. The corpus also contains 10 records that are simultaneously `low` and `verified`.
- **Human/evidence review.** Yes, per observation — which is a much larger job than per record.

## `nature_thesis`

- **Current semantic payload.** `bio_onground` (42) / `mixed` (29) / `carbon_removal` (29) / `timber_agri_yield` (26) / `label_screen` (8). **Not documented** in the file's schema table. A Product-era analytical grouping that conflates Nature focus (what the Object does in Nature) with revenue source (what it is paid for).
- **Proposed disposition.** **DROP FROM CANONICAL MODEL.** Its two payloads separate into `nature_focus` (evidence-level, Object) and `revenue_source_class` (Leg-level).
- **What must be preserved.** The legacy value, frozen. `label_screen` in particular is a useful research marker for the records where the Nature claim is a screen rather than an economic relationship.
- **Deterministic migration.** No. `F-37` is `nature_thesis: timber_agri_yield` while its own `flow` field records two named carbon offtakes; the pilot derives `revenue_sources: [land_resource_production_revenue, carbon_payment]` — i.e. the legacy value asserts single-source economics for a record the register itself documents as mixed. And `mixed` (29 records) is exactly the value the candidate model recommends abolishing, because it is unfalsifiable and hides how many sources exist.
- **Human/evidence review.** Yes, per record.

## `board_a`

- **Current semantic payload.** Boolean, present on 2 records (`F-30`, `F-36`), value `false`, with an identical inline comment: a logged edge case deliberately kept off the product board. Undocumented in the schema table.
- **Proposed disposition.** **DROP FROM CANONICAL MODEL.** It is a publication/editorial flag, not a research fact.
- **What must be preserved.** The two decisions and their date, as publication history.
- **Deterministic migration.** Trivial if wanted; not wanted in the canonical model.
- **Human/evidence review.** No.

---

# Cross-cutting consequences

## 1. There is no automated migration

Two fields of 22 migrate deterministically, and both are identifiers. Every field carrying economic, evidentiary or classificatory content requires human review, and three of them (`capital`, `payer_obligation`, `sources`) require **new evidence** rather than merely re-reading the existing record. Any migration plan that budgets for a transformation script is budgeting for the wrong thing.

## 2. Four fields need new evidence, not just review

| Field | Why re-reading the record is not enough |
|---|---|
| `capital` | Concessionality (E6) is evidenced in the pilot exactly once, from loan terms. For the 54 `blended` records, return expectation must be established from sources. |
| `payer_obligation` | 100 % formal completeness with 10 explicit negatives and an unknown number of capital providers recorded as payers. Payer state must be re-established, not re-parsed. |
| `sources` | Observation-level linkage does not exist in the input and cannot be reconstructed from it. |
| `enabler_ref` | `VCM` on 29 records, at least one of which has no carbon economics at all. Each market relationship must be typed against evidence. |

## 3. Three fields carry more information than their names suggest

`instrument`, `flow` and `note` produced most of the pilot's Leg structure, conditionality, binding instruments and constitutional reasoning. They are also the three fields most likely to be treated as "prose to be summarised" in a migration. They are the opposite: they are the corpus's real data model, written in German prose.

## 4. The Anchor Matrix cluster drops together

`quadrant`, `anchor`, `mismatch`-prefix and `nature_thesis` are four views of one predecessor taxonomy. They must drop together or not at all: keeping any one of them as a canonical field re-establishes the matrix as a parallel classification system, which PB-10.c forbids. Freezing all four and recreating them as derived views is coherent — but **no derivation rule exists today**, and writing one is a Product decision (audit register MD-13), not an implementation detail.

## 5. F8's amount ontology needs extension before `size` can be migrated

Three amount kinds in the pilot have no valid `economic_type`: an expected deployment scale, a revenue projection, and a contracted volume with no price. Migrating `size` before this is settled would force each of them into a type it does not belong to, and each of those types is one the Constitution says must never be treated as interchangeable.
