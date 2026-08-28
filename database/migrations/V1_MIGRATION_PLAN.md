# V1 Migration Plan

```
STATUS: PLAN — v1.0
```

**Version:** v1.0, 2026-08-26
**Authority:** Product Decision **P-06** — migration may not begin until the freeze commit and the QA protocol are complete. Both are complete at this commit.
**Scope:** `nature_funds_register` (134 records) and `enabler_markets_register` (23 records) → `database/staging/` → `database/source/`
**Governed by:** `MINIMUM_V1_MODEL_v1.0.md` · `V1_CODING_MANUAL_v1.0.md` · `V1_MIGRATION_QA_PROTOCOL.md`

This plan is written backwards, from the thing that has to be true at the end.

---

# Part A — Working backwards

## A0. The end state

A public V1 Explorer in which a person can look up a Nature Finance structure and see what is actually known about it: where its capital comes from, what it finances, what generates its return or revenue, who pays, and — where the answer is not known — that the answer is not known, stated as such.

Everything below is what that sentence requires.

## A1. What the Explorer needs from the data

| The Explorer must… | Which requires… |
|---|---|
| render `unresolved` as **`Not established`** with the missing element exposed (P-09) | the state stored, never nulled, with its basis (CM-86b) |
| surface P-05 entity-only outcomes as discoverable non-Objects (P-09) | `rejected_candidates` reaching generated data with disposition and rejection rule (CM-86a) |
| answer *what generates the return?* (P-03) | the three-part model: `support_type`, `revenue_source`, `investor_return` + `attribution` |
| never present a grant as earned revenue | `support_type` typed on every economic support entry (CM-43) |
| never present a structure as currently available when it is closed (P-02) | five independent lifecycle dimensions, none collapsed |
| never overstate what is known | evidence linkage and confidence honest at pointer level |
| never present an allocation as evidence of a vehicle's size (P-07) | `allocation_boundary` on every designated allocation |

**None of this is a display layer problem.** Every row is a property the data must carry before the Explorer is built. That is why migration precedes Explorer implementation and not the other way round.

## A2. What generated data needs from canonical data

`database/generated/` is produced reproducibly from `database/source/`. Generation must preserve the four distinct absence states (`none`, `unknown`, `not_applicable`, `unresolved`) rather than normalising them to null — the single most likely place for the whole evidence discipline to be silently destroyed one step before the user sees it.

Generation is **not** in migration scope. It is the next workstream, and it has its own gate.

## A3. What canonical data needs from staging

Promotion from `database/staging/` to `database/source/` requires all three QA gates and the §7 statement of what the batch supports. Nothing is promoted individually; promotion is per batch.

## A4. What staging needs from the legacy input

This is the part that is routinely underestimated, so it is stated flatly:

> **Only 2 of 22 legacy fields migrate deterministically, and both are identifiers. There is no automated migration of this corpus.**

(`v1_legacy_field_disposition.md`: KEEP 2 · MODIFY 14 · DROP 6. Four fields — `capital`, `payer_obligation`, `sources`, `enabler_ref` — require new evidence that the legacy record does not contain.)

Every record is a source re-read. The legacy register is a starting point for research, not a dataset to be transformed. Any plan, estimate or tooling decision that assumes otherwise is wrong at the root.

---

# Part B — Forwards: the sequence

## Phase 0 — Freeze (complete at this commit)

| Item | State |
|---|---|
| Minimum V1 Model frozen as v1.0 | done |
| Coding Manual frozen as v1.0 | done |
| Validator promoted to mandatory gate, exit codes, arbitrary input file | done |
| B7 allocation scope decided (P-07) and applied to `F-128` | done |
| `enabler_markets_register` imported as second immutable legacy input (P-08) | done |
| Migration QA protocol | done |
| Display direction recorded (P-09) | done |

**Migration is unblocked.**

## Phase 1 — Migration readiness (before record 1)

**Complete at commit of the Batch-1 pre-start patch.** Phase 1 is aligned here to Product Decision **P-10** and the Product HQ pre-start decision of 2026-08-26. Documentation alignment only: the frozen model, the Coding Manual and the methodology are unchanged.

1. **Batching.** **Batch 1 is approved at n=10, mixed**: `F-03`, `F-10`, `F-37`, `F-73`, `F-108`, `F-114`, `F-118`, `F-121`, `F-128`, `F-134`. The earlier 12–15 recommendation stands as guidance for later batches; for Batch 1 the approved size governs. Mixed rather than themed remains the rule — a themed batch produces a reader who has learned one pattern and applies it to the next batch; mixing keeps the Coding Manual in use rather than in memory.
2. **Name the readers.** Per batch: **FR** (first reader / coder), **SR** (independent second reader, separate session, information-separated), **BR** (blind re-encoder; **Batch 1: `F-118`**) and a **human adjudicator** for material FR/SR disagreement. No one holds two reading roles on the same record; FR and SR may not be the same model session or share a context. **Batch-1 adjudicator: René Schäfer (Product HQ).** Prior pilot encodings of Batch-1 records are out of bounds for all three readers (QA protocol §1).
3. **Batch 1 as calibration.** The first batch runs FR → G1 → SR → reconciliation → adjudication where material → BR on `F-118` → G3, complete, **before** Batch 2 is even requested, and its divergences are reviewed as a group. Expect the largest disagreement here and treat it as information. Batch 1 is **also an Economics Calibration** (QA protocol §11): observed times, disagreement rates and adjudication rate are reported to Product HQ, which authorises, re-scopes or halts before Batch 2.
4. **Source-access route: fixed for Batch 1.** 78% of pilot evidence pointers could not name a source below record level. `BATCH_01_SOURCE_ACCESS_MANIFEST.md` records, per record, the legacy citations, source types, access routes, declared accessibility, fallback routes and known limitations — access only, no interpretation — and is issued identically to FR, SR and BR. Where a source cannot be reached, the reader records that fact and the element follows the `unresolved` and parking rules. That answer is now deliberate rather than discovered at record 40.
5. **Run the gate in CI** on every change to a staging file, so a bypass is visible rather than possible. **Not a Batch-1 blocker** (Product HQ, 2026-08-26); carried as `MIGRATION_FOLLOW_UPS.md` **FU-01**.

## Phase 2 — Funds register migration (134 records)

Order matters less than most people expect, because the QA cost is per record and roughly flat. Two things do argue for an order:

- **Start with the pilot records.** They are already encoded against the frozen model and their re-migration is a cheap check that the frozen documents are usable by someone who did not write them. Batch 1 carries seven of them (`F-10`, `F-37`, `F-108`, `F-114`, `F-118`, `F-121`, `F-128`) alongside three records never encoded (`F-03`, `F-73`, `F-134`). The test only works if the readers have **not** seen the pilot encoding — hence the out-of-bounds rule in QA protocol §1. If a fresh reader working only from the frozen documents cannot reproduce a pilot encoding, the manual is the problem, and it is better to find that out at record 12 than record 100.
- **Take the 23 `market_role: operator` records as one identified cohort**, not scattered through batches. P-05 will remove some of them from the Object population and the count is a required migration finding with its own denominator (QA protocol §7). Scattering them makes the finding harder to state honestly.

Otherwise: mixed batches, in register order.

Expected outputs beyond the records themselves — each recorded when it first occurs, per CM-47:

- the first evidenced **ecosystem-service payment** (the real test of the CM-68/69 separator, which the pilot never exercised);
- the first **`non_return_public_funding`** support relationship, and first use of the two unexercised deployment classes;
- the first **`operating`** Object — a realised qualifying payment, of which the pilot found zero;
- resolution or otherwise of `F-116`, `F-82#fund-i` and `F-108` once their own agreements are re-read.

## Phase 3 — Enabler register (23 records)

Runs **after** the funds register, not in parallel, for two reasons: the Mechanism qualification path has been exercised exactly once (`F-07`, unresolved), and the funds migration will produce the market-relationship evidence that makes the enabler assessments tractable.

Three constraints from P-08 and the import audit:

1. **Candidacy is not qualification** (CM-03b). Each record is assessed against canonical B1/B2. B1's rule-system requirement — repeatability, a rule set, governance — is not weakened to produce a positive result.
2. **There is no machine join.** `enabler_ref` cites a register ID in **2 of 134** funds records; 22 of 23 enabler IDs are never cited. Every relationship between a structure and a regime is a human evidence judgement.
3. **No enum from this register maps mechanically.** `maturity`, `manufactures` and `market` all carry values the register's own schema does not define — `maturity` on 10 of 23 records.

Expected outcome is honestly unknown. It may be zero qualifying Mechanisms. That is a finding, not a failure, and it is reported as one.

## Phase 4 — Promotion and the corpus statement

Per batch, then once for the whole corpus:

- the §7 statement of what the corpus supports and does not;
- the evidence-state distribution across the whole corpus, with its denominator;
- the P-05 operator finding, stated once with its own denominator;
- the named unresolved items, aggregated — this is a product asset, not an embarrassment.

**Only at this point does a corpus-level qualified-structure count exist.** It does not exist now, cannot be inferred from the pilot, and may not be published before Phase 4 completes.

---

# Part C — Dependencies, risks and open decisions

## Dependencies

| This… | …blocks |
|---|---|
| Phase 1 reviewer assignment | all coding |
| Source-access route (Phase 1.4) | the achievable evidence quality of the entire corpus |
| Phase 2 completion | Phase 3, the corpus statement, and any public count |
| Corpus statement | Explorer content and any Research & Analysis claim over the corpus |
| Generated-data layer (separate workstream) | Explorer implementation |

## The three real risks

1. **Confident-looking overstatement.** The pilot's 47 evidence-confidence violations were produced by the person who wrote the rule being violated. At 134 records, coded faster, the same pressure is stronger. Mitigation is §4 of the QA protocol and the 1-in-10 blind re-encode; the residual risk is real and should be assumed rather than hoped away.
2. **In-flight model drift.** A coder meets an uncovered case at record 60 and extends the manual by writing a plausible value. Mitigation: escalation classes, parking, versioned change control. The tell is a vocabulary value appearing without a first-use record.
3. **Evidence scarcity below record level.** If sources cannot be reached, the honest corpus is a corpus of `unresolved`, and P-09 was decided precisely so that such a corpus is publishable rather than embarrassing. The risk is not that the data is thin — it is that thin data gets filled in.

## Open decisions, and who owns them

| Question | Owner | Blocking? |
|---|---|---|
| Is `ecosystem_service_payment` genuinely distinct from `biodiversity_payment`? Defined, coded, never empirically tested. | Database & Schema, at first occurrence | no |
| Does a dedicated Nature **mandate** constitute a B7 allocation where the evidence does not establish what is financed? (`F-134`) | Methodology | no — code `unresolved` and park |
| Is `F-114`'s programme a Mechanism, or are the qualifying Objects the winning suppliers? | Methodology | no |
| Events / history architecture beyond `time_basis` | backlog | no |
| Entity deduplication, aliasing, entity-level history | backlog | no — but it gets more expensive per record migrated |
| Blended-finance analytical protocol, if that analysis is ever wanted | Methodology / Analysis | no — there is deliberately no `blended` field |

## Not in scope for migration

Generated-data layer · Explorer implementation and copy · Anchor Matrix or any derived view · the Hank 2×2 (P-04: not a launch dependency) · aggregation and denominator protocols · public vocabulary and labels.
