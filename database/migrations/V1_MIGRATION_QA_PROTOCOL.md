# V1 Migration QA Protocol

```
STATUS: MANDATORY — v1.3
```

**Version:** v1.3, 2026-08-27 (v1.2, 2026-08-27; v1.1, 2026-08-26)
**Authority:** Product Decision **P-06** (migration may not begin until this protocol is complete) and Product Decision **P-10** (migration review governance: independent second read and risk-based human adjudication)
**Governs:** every record migrated from `database/legacy/` into `database/staging/`, and every promotion from staging into `database/source/`
**Governed by:** Product Brief v1.3 FINAL → Methodological Constitution v1.6 → `governance/PRODUCT_DECISIONS.md` (P-01…P-23) → `MINIMUM_V1_MODEL_v1.0.md` (internal v1.2) → `V1_CODING_MANUAL_v1.0.md` (internal v1.2) → this protocol

**Current identity correction (P-21, P-22):** the decisions originally recorded under duplicate IDs P-12 and P-13 now carry the unique identities P-21 and P-22. This is a reference correction only. §9 still carries the same four prospective **Blind Reader isolation requirements** of P-21 §2 as preconditions verified before a BR session starts, and still records the K-3 **integration owner** of P-22 as a role defined, like the others, by information state. No QA rule or information barrier changes.

**What changed in v1.3 (now P-21, P-22):** §9 carries the four prospective **Blind Reader isolation requirements** of P-21 §2 as preconditions verified before a BR session starts, and records the K-3 **integration owner** of P-22 as a role defined, like the others, by information state. The BR information condition itself is **not weakened** — the allowed and prohibited lists are unchanged; what changes is that three of the four requirements become properties of the delivered artefact and of the session setup rather than obligations a reader could only discharge after the fact. Nothing else in this protocol changes: the fourteen §3 areas, the gates, the halt conditions and the escalation classes are unchanged.

**What changed in v1.2 (P-11):** the Batch-1 blind re-encode sample is **`F-03`** (§5, §9). The previously sampled record is withdrawn — its encoding outcome is stated in a mandatory blind-re-encoder input, so the blind condition is not satisfiable on it. §9 now states the BR information condition explicitly, in allowed/prohibited form, and §5 carries the standing eligibility test for every future sample. The blind re-encode requirement is **not** weakened: it remains mandatory, genuinely blind and a batch-level condition of promotion. Nothing else in this protocol changes — the fourteen §3 areas, the gates, the halt conditions and the escalation classes are unchanged.

**What changed in v1.1 (P-10):** G2 is performed by an **independent second reader** operating in a separate session under enforced information separation, rather than necessarily by a second human person. Roles are named explicitly (§9). Material FR/SR disagreement is adjudicated by a human (§1). Batch 1 additionally runs as an Economics Calibration (§11). **The fourteen mandatory G2 judgement areas in §3 are unchanged** — unchanged in number, in scope and in the requirement that each is signed individually. Nothing in v1.1 changes qualification rules, evidence states, Object architecture or permitted claims.

---

## 0. What this protocol is for

The pilot established that the model can represent the corpus. It established nothing about whether 134 records will be coded *well*. Those are different risks and they fail differently.

The pilot's own numbers say where the risk sits. **78% of evidence pointers could not name a source below record level.** A rule stated in the Coding Manual and not enforced was violated **47 times** in a 16-record pilot by a coder who had written the rule. Twelve of fifteen capital relationships left return expectation unresolved. The corpus does not contain the evidence that a confident encoding would require, and the failure mode at scale is not a crash — it is a plausible, complete-looking record that overstates what is known.

This protocol is built for that failure mode. Its bias is toward **refusing to record a claim**, not toward completing a field.

---

## 1. The three gates

Every record passes three gates in order. A record that fails a gate goes back; it does not proceed with a note.

| Gate | What it checks | Who | Blocking |
|---|---|---|---|
| **G1 — Machine gate** | the machine-checkable rules of the frozen model | `database/schema/v1_migration_gate.py` | yes, absolutely |
| **G2 — Independent second read** | the judgement areas, independently re-read against the sources | **SR**, in a separate session, information-separated from **FR** (§1, §9) | yes, on the areas in §3 |
| **G3 — Batch review** | cross-record consistency, drift, and the claims the batch supports | Database & Schema lead | yes, for promotion to `database/source/` |

### G1 — the machine gate

```
python3 database/schema/v1_migration_gate.py database/staging/<batch>.yaml
```

Exit 0 is the only passing result. A record with violations does not enter staging. The gate is run on the **whole batch file**, not per record, so cross-record checks (duplicate leg ids, entity resolution, cross-references) actually run.

**The gate is a floor, not a warrant.** Its output may only ever be described as *"0 violations of implemented validation rules"* (CM-93). It is not evidence that the Coding Manual was followed, and it is not a quality claim: a record can satisfy every rule here and be wrong about every piece of evidence it cites.

### G2 — the independent second read

**What G2 is for: independent interpretation of the evidence.** It is not an inspection of FR's work, and it is not a proofread. SR independently reopens and reads the underlying sources and reaches its own assessment of the §3 areas **before** any comparison with FR takes place. A review of the encoding against FR's own summary is not a second read and does not count. Where a source cannot be reached, SR records that fact rather than adopting FR's reading of it.

**Independence is achieved through information separation, not through instruction.** Under P-10:

- FR and SR **may not be the same model session**, and **may not share a context** — not the same conversation, not a continued session, not a session seeded with the first session's transcript, summary or output.
- SR **may receive**: canonical governance (Product Brief, Methodological Constitution, `PRODUCT_DECISIONS.md`); the frozen `MINIMUM_V1_MODEL_v1.0.md` and `V1_CODING_MANUAL_v1.0.md`; the immutable legacy record; the approved source-access manifest; the original sources.
- SR **may not receive, before completing its independent assessment**: FR's staging YAML; FR's notes; FR's reasoning; FR's qualification result; FR's judgement-field values.
- **Prior pilot encodings are out of bounds for FR, SR and BR alike.** `database/staging/v1_pilot_reencoded.yaml` and `database/staging/v1_pilot_selection.md` contain earlier encodings of records that also appear in the migration batches — seven of the ten Batch-1 records (`F-10`, `F-37`, `F-108`, `F-114`, `F-118`, `F-121`, `F-128`). They are prior readings, not evidence. A reader who opens one is no longer independent of it. The Batch-1 blind re-encode record `F-03` is **not** among them — that is why it is eligible (§5, P-11) — and a reader who opens a pilot encoding of any Batch-1 record has ended the independence of the read that follows it. This is also what makes the plan's reproduction test meaningful: the question is whether the frozen documents are usable by someone who has *not* seen the pilot encoding.
- The separation is recorded per record: which session produced FR, which produced SR, and confirmation that SR completed its assessment before exposure. An unrecorded separation is treated as a breached one (§8.6).

**Agreement is not verification.** Two independent readers with correlated priors can be confidently wrong in the same direction, and that is exactly this corpus's failure mode: the plausible, complete-looking record that overstates what is known. FR/SR agreement is permission to proceed to G3 and nothing more. It may never be described — internally or publicly — as verification, human review or audit.

**Reconciliation.** After SR's independent assessment is complete and recorded, the two encodings are compared per §3 area. Each area resolves to one of:

- `agreed` — both readers reached the same value and basis; proceed;
- `reconciled` — the difference is non-material (wording, granularity of a basis, an equivalent citation); the resolution and its reason are recorded;
- `adjudicate` — material disagreement; a human adjudicator decides before the record proceeds;
- `escalated` — the disagreement is not a disagreement about evidence but an uncovered case; §6 applies.

**Material disagreement — the adjudication list.** A disagreement is material, and goes to a human adjudicator, where it affects any of:

1. qualification (any B2 condition state, basis or the derived verdict);
2. Object boundary (D2 splits, merges, count);
3. Nature Relationship on any Leg;
4. Payer identity, `payer_state`, `payment_object`, `payment_driver`, `payer_benefit`;
5. economic support type or revenue source;
6. economic engines or the interpretation of a return;
7. investor-return attribution (`attribution.state`, `link_basis`);
8. evidence linkage or confidence, where the difference materially affects a public claim;
9. allocation boundary (P-07);
10. a new precedent, or first use of a controlled-vocabulary value;
11. Product interpretation (what the product may say or show);
12. Methodological interpretation (what the Constitution requires).

Anything outside this list is reconciled and recorded without adjudication. **Routine review, agreement, stylistic differences, wording of a basis and non-material coding questions are never routed to the adjudicator** — that is a standing Product HQ instruction, and it is the difference between a scarce human decision and a bottleneck. The adjudicator's decision, its basis and the losing reading are recorded on the record — a decision that leaves no trace of the alternative is not adjudication.

**Batch-1 adjudicator: René Schäfer (Product HQ)**, per the P-10 addendum. How much adjudication the protocol actually demands is unknown and is one of the quantities Batch 1 measures, so adjudication **events and time are logged separately** from the material-disagreement count (§11).

**A record does not leave G2 with an open `adjudicate` item.**

### G3 — batch review

Runs on a completed batch, after G1 and G2. Owned by the Database & Schema lead. Checks cross-record consistency, §5 (drift and methodology drift), vocabulary first use, §7 (what the batch supports and does not) and §8 (halt conditions), and classifies any escalation under §6.

**G3 is mandatory and independent of FR/SR agreement.** A batch in which every record reached `agreed` at G2 is not thereby promotable. Agreement is per record; the drift, consistency and claim questions are properties of the batch and no per-record read can answer them.

---

## 2. The rule that comes before all the others

> **`qualification` is never authored.**

The four B2 conditions are assessed independently, each with its own state, basis, `qualification_support` and evidence. The verdict is **derived** from the four states and nothing else. R1 enforces the arithmetic; the protocol enforces the order of work.

Operationally:

1. Assess B2.1, then B2.2, then B2.3, then B2.4, in that order, writing the basis for each **before** looking at the next.
2. Do not write the verdict at all. Let it derive.
3. If you find yourself reasoning *"this must qualify, so B2.2 must be met"*, stop. That is the failure R13 exists to catch, and it is invisible to the machine gate once the `independent_evidence_basis` is written.
4. An FR who knows the verdict they want before assessing the conditions hands the record to another FR. The same applies to SR: a second read that begins from an expected verdict is not an independent read.

The same discipline governs three other derivations, and none of them is ever typed by hand: `mixed_economics`, `qualifying_payment_state`, and any `no_financial_return` conclusion.

---

## 3. The fourteen mandatory G2 judgement areas

These are the fields where a wrong value produces a confident public claim. All fourteen are mandatory G2 areas — **SR assesses and signs each one individually**, not the record as a whole. The list below is unchanged by P-10; only who performs the second read, and under what information conditions, changed.

| # | Field / element | Why it is on this list |
|---|---|---|
| 1 | each **B2 condition** state and basis | produces the qualification verdict; the pilot changed two records on R2b alone |
| 2 | **`nature_relationship`** on every Leg | `existence` vs `terms` vs `none` vs `unclear` decides whether a payment is a Nature payment (B4/B5, C3) |
| 3 | **`independent_evidence_basis`** on every `existence` relationship | the only guard against circular qualification, and it is a sentence a coder can write to satisfy R13 without meaning it |
| 4 | **`support_type`** and **`revenue_source`** | a grant coded as earned revenue is a false economic claim (CM-43) |
| 5 | **`attribution.state`** and **`link_basis`** | the pilot's v2 coder produced three `attributable_to_specific_engine` values that all failed the v3 re-audit (CM-52) |
| 6 | **`payer_state`**, payer identity, `payment_object`, `payment_driver`, `payer_benefit` | "who pays" is a headline product claim; E2's stopping rule and CM-75's no-inference rule are both easy to breach |
| 7 | **`allocation_boundary`** on every designated allocation | P-07: decides whether a generalist vehicle enters the corpus at all |
| 8 | **`return_expectation`** where not `unresolved` | CM-39's forbidden inferences are the most natural inferences available |
| 9 | **evidence `linkage` and `confidence`** on every pointer | the 47-violation field; see §4 |
| 10 | **`deployment_class`** | decides whether a Payer may exist on the Leg (CM-40) |
| 11 | **negative findings** | a claim that something is *not* the case requires a protocol (CM-84), and source silence is never one |
| 12 | **`rejected_candidates`** dispositions and rejection rules | P-09 surfaces these publicly; the rule must support *"No distinct financing structure established."* and nothing stronger |
| 13 | **cross-level relationships under D4** | the v3 re-audit removed all of `F-116`'s; D4 is not generic look-through (CM-14) |
| 14 | **`object_boundary`** where a record splits or merges | D2 decides how many Objects exist and therefore every count |

Everything else — names, geographies, quantities, lifecycle dimensions, legacy lineage — is single-read (FR only) with batch sampling (§5).

---

## 4. The evidence-confidence audit

The single highest-yield check, because it is where the pilot actually failed.

**Per record, mechanically (G1 does this):** `record_level_only` caps confidence at `medium` (R8).

**Per record, by SR, from the sources rather than from FR's pointers:**

- Does the `source_ref` point at something that can be opened? If not, linkage is `absent`, whatever FR wrote.
- Does the cited source contain the specific fact, or only the record it came from? `explicit` linkage requires the former. This is the judgement the machine cannot make, and the pilot's 78% record-level-only share means the honest answer is usually `record_level_only`.
- Is `statement` right? `explicit_fact` means the source states it. If it was reasoned to, it is `analyst_interpretation` or `derived_classification`.
- Is `confidence: high` justified? It requires `explicit` linkage **and** a source that states the fact unambiguously. In the pilot, 8 of 176 pointers cleared that bar.

**Per batch (G3):** report the linkage and confidence distribution. A batch whose `explicit` share or `high` share departs sharply from the pilot's (16% explicit, 5% high) is investigated before promotion, in either direction — an unusually confident batch is the more likely error.

---

## 5. Sampling and drift

The independent second read covers **100% of the §3 areas on 100% of records**. That is not sampling; it is the protocol.

Sampling applies to the remaining fields and to drift:

| Check | Rate | Trigger |
|---|---|---|
| **BR — blind full re-encode**, in a further separate session, blind to FR output *and* to the FR/SR reconciliation *and* to any adjudication of the record | **1 in 10 records**, selected before the batch is coded — **Batch 1: `F-03`** (P-11; replaces the withdrawn original sample, see below) | a material divergence on any §3 area escalates the whole batch to full re-review |
| FR-vs-FR consistency on the same construct across records | each batch | two records assigning different `revenue_source` to the same economic fact |
| Vocabulary first use | every occurrence | a value reaching first use is reviewed and recorded (CM-47) — the pilot leaves `non_return_public_funding`, two deployment classes and several revenue sources unexercised |
| Legacy field leakage | every batch, via R7 | a legacy classification reappearing outside `legacy_snapshot` |
| `unresolved` share per field | every batch | a field whose unresolved share drops sharply is the signature of fields being filled for completeness (CM-95) |
| **FR/SR agreement rate** per §3 area | every batch | an agreement rate near 100% is investigated, not celebrated — under P-10 it is the expected signature of a leaked information barrier or of correlated readers, before it is evidence of quality |

**Drift is expected to be downward in honesty, not upward.** The pressure at record 90 is to code faster and more confidently than at record 10. The blind re-encode exists to make that visible.

**Sample eligibility — standing test, every batch (P-11).** Before a blind re-encode sample is confirmed, the candidate record is checked against **every document the blind re-encoder is required to read**. A record whose disposition, Leg count, verdict, key figures or judgement values are disclosed by a mandatory input is **not eligible**, and a run on such a record measures nothing while producing an artefact that looks like it measured something. Batch 1's original sample was withdrawn on exactly this test: the frozen Minimum V1 Model states its disposition and its Leg count outright. The replacement sample is `F-03`, which no mandatory input encodes.

**A record adjudicated at record level is likewise ineligible unless the adjudication is held out of BR's inputs.** General rules registered in `PRODUCT_DECISIONS.md` are rules and are given to BR; record-level dispositions live in `database/migrations/` and are not.

**BR is the only check that is blind to both readers.** Where FR and SR are model sessions, BR is the protocol's sole defence against correlated error, and its result is read as such: a BR divergence on a record that FR and SR agreed on is a finding about the *method*, not only about the record.

---

## 6. Escalation

Four escalation classes. They go to different people and they are not interchangeable.

| Class | Definition | Goes to | Effect on migration |
|---|---|---|---|
| **Architectural contradiction** | the frozen model cannot represent an evidenced economic fact without distorting it | **Product HQ + Methodology** | migration **halts** for the affected construct; see §8 |
| **Methodological decision** | the Constitution does not settle a question that changes qualification, boundaries or permitted claims | **Methodology** | the record is coded `unresolved` and parked; migration continues |
| **Coding Manual gap** | the manual does not cover a case, or two rules point different ways | **Database & Schema** | the record is parked; the gap is recorded (CM-97), **not** patched in flight |
| **Evidence gap** | the source does not establish the fact | nobody — this is the normal case | the element is `unresolved` with its basis; migration continues |

Four standing rules:

1. **No reader — FR, SR, BR or adjudicator — resolves an escalation in flight.** Frozen v1.0 changes through versioned change control only. A record parked pending a decision is better than a corpus quietly coded two different ways.
2. **An evidence gap is not an escalation.** It is the expected outcome, and treating it as a problem to be solved is how records get overstated. The pilot's 48 named unresolved items are the model working.
3. **The escalation is recorded on the record**, so that a later reader can see what was not decided and why.
4. **Adjudication is not escalation.** A human adjudicator settles which of two readings the *evidence* supports (§1). Where the disagreement is instead that the frozen model, the Constitution or the Coding Manual does not settle the case, it is an escalation of the class above and the adjudicator routes it there rather than deciding it. An adjudicator who finds themselves creating a rule is escalating.

---

## 7. What a completed batch is allowed to support

Before a batch is promoted to `database/source/`, G3 states in writing what it does and does not support. This is not ceremony: it is the point at which a count becomes publishable or does not.

**Permitted:** counts over the batch with the batch as an explicit denominator; the evidence-state distribution; named unresolved items; per-record findings with their bases.

**Not permitted, at any batch size short of the full corpus:**

- a qualified-structure count presented as a corpus or market figure;
- a proportion extrapolated from a batch to the corpus, or from the corpus to the Nature Finance market;
- any count derived from the pilot, which is a **deliberately adversarial selection** and represents nothing;
- a Mechanism count from `enabler_markets_register`, whose records are candidates only (P-08);
- an aggregation across `at_entry` and `at_delivery` boundaries (F11), or across projected and realised amounts (F8);
- a statement that the corpus is complete market coverage.

**Recorded once, deliberately, as its own migration finding with its own denominator:** how many of the 23 legacy `market_role: operator` records leave the Object population under P-05. This is the sixth pre-migration item from the v3 diff. It is a finding about the migrated corpus, never an extrapolation from the pilot's 3-of-4 operator result.

---

## 8. Halt conditions

Migration stops — not slows — on any of these. Stopping is cheap; a corpus coded two ways is not.

1. **An architectural contradiction is confirmed.** Coding of the affected construct halts pending Product HQ and Methodology. Under P-06 this does not authorise an in-flight model change and does not by itself authorise a further pilot.
2. **The blind re-encode diverges materially on a §3 area in two consecutive batches.** The coding is not reproducible, and more records will not fix it.
3. **The machine gate is bypassed, disabled or run with rules commented out.** Full stop, and every record staged since the last clean full-corpus run is re-gated.
4. **A legacy input is modified in place.** Both registers are immutable. Revert, re-import from source, and re-gate anything downstream.
5. **A published or product-facing artefact carries a claim from §7's not-permitted list.** Correct the claim before continuing to produce more of the data behind it.
6. **The G2 information barrier is breached.** SR saw FR's output, reasoning, qualification result or judgement values before completing its independent assessment; FR and SR ran in the same session or a shared context; or the separation was not recorded. The affected second reads are void — they are redone by a clean SR session, not repaired — and any record promoted on a breached read is pulled back from `database/source/`.
7. **FR/SR agreement is reported as verification, audit or human review** in any internal, product-facing or public artefact. Correct the description before continuing.

---

## 9. Roles

Under P-10 the reading roles are defined by **information state**, not by job title. What makes a role valid is what it has and has not seen.

| Role | Owns | Information condition |
|---|---|---|
| **FR — first reader / coder** | reads the original sources and produces the migration encoding: the values, the bases, the escalations raised. Never the verdict (§2). | works from canonical governance, the frozen model and manual, the immutable legacy record and the original sources |
| **SR — independent second reader** | the fourteen §3 areas, independently assessed against sources it reopened itself. Signs per area, not per record. | **separate session.** May receive: canonical governance; frozen model and manual; the immutable legacy record; the approved source-access manifest; the original sources. May **not** receive before completing its independent assessment: FR staging YAML, FR notes, FR reasoning, FR qualification result, FR judgement-field values |
| **BR — blind re-encoder** | a full independent re-encode under the §5 sampling rate. **Batch 1: `F-03`** (P-11). | **further separate session.** Blind to FR output *and* to the FR/SR reconciliation *and* to every adjudication of the sampled record — see the BR information condition below |
| **Integration owner** | the batch's **record of encoding**, produced under P-22 from the two reads, the reconciliation and the accepted adjudications | **non-reader**: not FR, SR or BR for any record it encodes. post-reconciliation + post-accepted-adjudication + **pre-blind-reader-comparison**; no BR output for a record it encodes; no new research |
| **Human adjudicator** | decides material FR/SR disagreements in the twelve categories in §1; records the decision, its basis and the rejected reading | sees both readings — by definition, and only after both are complete |
| **Database & Schema lead** | G3: cross-record consistency, methodology-drift detection, vocabulary first-use review, permitted and prohibited batch claims (§7), escalation classification (§6), batch promotion | sees the whole batch |
| **Methodology** | methodological decisions; changes to the Constitution | — |
| **Product HQ** | architectural contradictions; changes to frozen v1.0; permitted public claims; authorisation of the next batch | — |

**BR information condition, stated explicitly (P-11).** BR is a role defined by what it has *not* seen. A session
that has seen any prohibited item below is not eligible to act as BR for that record, whatever its instructions say,
and cannot become eligible by being told to ignore what it has read.

**BR may receive:** canonical governance (`governance/01_PRODUCT_BRIEF_v1.3_FINAL.md`,
`methodology/02_METHODOLOGICAL_CONSTITUTION_v1.2_FINAL.md`, `governance/PRODUCT_DECISIONS.md`); the frozen
`MINIMUM_V1_MODEL_v1.0.md` and `V1_CODING_MANUAL_v1.0.md` at their current versions; this protocol; the immutable
legacy record; the approved source-access manifest; `V1_MIGRATION_PLAN.md`; the original sources; and the migration
gate for its own G1 run.

**BR may not receive, at any point before its encoding is complete and committed:** FR's staging YAML, log, notes,
reasoning, qualification result or judgement values; SR's staging YAML or judgement values; the FR/SR reconciliation
record or disagreement register; the adjudication packet; any adjudication outcome or record-level disposition; any
prior pilot encoding (`database/staging/v1_pilot_reencoded.yaml`, `database/staging/v1_pilot_selection.md`); any
Product HQ correspondence about the sampled record; any project memory, chat history, briefing note or delivered
bundle carrying any of the above.

**Consequences.** Exposure to a prohibited item is treated as §8.6 is treated: the BR is void and is redone by a clean
session, not repaired. BR's own session identity and an explicit information-barrier confirmation are recorded with
its encoding.

**BR isolation preconditions (P-21 §2), verified before the session starts.** These are properties of the delivered
artefact and of the session setup. A reader cannot discharge them after the fact, and a reader cannot un-see an
injection that happens before its first turn.

| # | Precondition | Owner |
|---|---|---|
| 1 | the BR basis is delivered as a **self-contained, single-ref** artefact; a bundle whose prerequisite commits the reader does not hold is not a basis | Database & Schema |
| 2 | **no delivery artefact mixes permitted and prohibited refs** — the artefact handed to BR carries the basis ref and nothing else | Database & Schema |
| 3 | the session **starts without project-memory exposure**, including any automatically injected memory index; where the environment injects memory before the first turn, project memory is disabled for that session | whoever starts the BR session; recorded in the handoff start gate and confirmed by the reader in its barrier statement |
| 4 | the **permitted input basis is enumerated exhaustively by path** in the handoff alongside the prohibited list, and the sample's eligibility against every permitted input is recorded before sampling is confirmed (§5, P-11 §3) | Database & Schema |

**One retrospective ruling, recorded so it is not mistaken for a standing tolerance.** P-21 §1 rules that the Batch-1
`F-03` blind re-encode stands, on a finding that the involuntary exposure disclosed no encoding, disposition, Leg
count, key figure or judgement value for the sampled record. It is case-specific and it does not weaken this section.
The principle above is unchanged: a session that has seen a prohibited item does not become eligible by being told to
ignore what it has read.

**Integration owner (P-22) — the role that produces the batch's record of encoding.** A **non-reader**: not FR, not
SR, not BR for any record it encodes. Its information state is **post-reconciliation + post-accepted-adjudication +
pre-blind-reader-comparison**. It may receive the two independent reads, the reconciliation record, accepted
adjudication outcomes and the decisions in force. It may **not** receive any Blind Reader output for a record it
encodes — the same information-state test applied to this role — and it performs no new research. Where a material
disagreement is open, deferred or parked, it writes nothing for the affected element and holds the record out with the
reason and owner recorded. Neither reader's file is edited, and neither is canonical by default.

Hard constraints:

- **FR and SR may not be the same model session, and may not be the same shared-context conversation.** A "second read" produced by continuing the first session, or by a session given the first session's transcript, summary or output, is not a second read (§8.6).
- No one holds two reading roles on the same record. FR never second-reads its own record; BR is neither FR nor SR for that record.
- **A human is required for adjudication.** Where the twelve material categories are engaged, the decision is not delegated to a third model session.
- Where FR, SR or BR is a model session, the session identity is recorded per record, so that a later reader can reconstruct which reads were actually independent.

---

## 10. Per-record checklist

```
[ ] sources reached via the approved source-access manifest; unrecoverable sources recorded with what was attempted, never substituted by inference
[ ] no prior pilot encoding of this record opened by FR, SR or BR
[ ] legacy record read in full; lineage recorded; legacy fields in legacy_snapshot only
[ ] object boundary decided under D2; splits and merges recorded with basis
[ ] B2.1 → B2.2 → B2.3 → B2.4 assessed in order, each with a basis, before any verdict
[ ] qualification NOT authored — derived
[ ] every existence relationship carries an independent_evidence_basis that stands alone
[ ] every designated allocation carries the P-07 boundary test, including a negative result
[ ] every evidence pointer: linkage honest, statement honest, confidence earned
[ ] unresolved written explicitly, never left as a null (CM-86b, P-09)
[ ] negative findings carry a verification protocol, or they are not negative findings
[ ] escalations recorded on the record, not resolved in flight
[ ] G1 clean on the batch file
[ ] G2 signed per §3 area by an SR that reopened the sources itself
[ ] FR and SR sessions recorded; SR completed its assessment before any exposure to FR output
[ ] every §3 area resolved: agreed / reconciled / adjudicated — no open adjudicate item
[ ] material disagreements adjudicated by a human, with basis and rejected reading recorded
[ ] research-economics line recorded for the record (§11)
```

---

## 11. Research Economics instrumentation — Batch 1 as calibration

Under P-10, Batch 1 (`F-03`, `F-10`, `F-37`, `F-73`, `F-108`, `F-114`, `F-118`, `F-121`, `F-128`, `F-134`) runs as an **Economics Calibration** as well as a migration batch. The Product Brief §15 requires research time per Object to be measured before corpus size becomes a target; this is where that measurement starts, on real records under the real protocol.

**The earlier 75–105 hour figure for this batch is an estimate, not an accepted steady-state run rate.** It is not a target, not a budget and not a benchmark to beat. A batch that comes in fast because the protocol was thinned is a worse outcome than a batch that comes in slow.

**Recorded per record, as observed time:**

| Measure | Unit |
|---|---|
| FR encoding time | minutes |
| SR independent-assessment time | minutes |
| source-recovery time (locating, requesting, opening sources) | minutes |
| G1 correction time (fixing what the machine gate rejected) | minutes |
| FR/SR disagreement count | count |
| disagreement count **by mandatory G2 area** (§3, areas 1–14) | count per area |
| material disagreement count (the twelve §1 categories) | count |
| **adjudication events** — occasions the human adjudicator was actually invoked, logged separately from the count above | count |
| human-adjudication time | minutes |
| BR blind-re-encode time (where sampled) | minutes |
| G3 time attributable to the record | minutes |
| **total reviewer / research minutes per record** | minutes |
| record parked because evidence could not be recovered | yes / no, with what was unreachable |

**Recorded per batch:** the sums and the distribution of the above; the FR/SR disagreement rate, the material-disagreement rate and the adjudication rate — how often a human was actually needed, which is the question the adjudicator assignment was made to answer; the number of records parked for unrecoverable evidence; and the share of total time spent on source recovery rather than on encoding or reading — the pilot's 78% record-level-only share predicts that this is the dominant cost, and that prediction is what Batch 1 tests.

**Rules for the instrumentation:**

1. **No assumed monetary hourly rate is recorded or hard-coded anywhere in the protocol, the log or the reporting.** The output is observed time and observed disagreement, not cost. Rates are a Product HQ input at review time, not a migration artefact.
2. **Time is logged as it is spent**, per record, not reconstructed at the end of the batch. A reconstructed estimate is the same class of artefact as a filled-in field with no evidence behind it.
3. **The log records what happened, including the ugly cases** — the record that took four times the median, the source that could not be reached, the adjudication that reversed both readers.
4. **Batch 2 is not authorised by this protocol.** Product HQ reviews observed Batch-1 Research Economics and authorises, re-scopes or halts. Neither the batch's completion nor a comfortable run rate authorises the next batch.
5. Nothing in this section licenses a corpus-level extrapolation. Observed Batch-1 time is a fact about ten records selected for calibration, and per §7 it is reported with that denominator — including when it is used to plan.
