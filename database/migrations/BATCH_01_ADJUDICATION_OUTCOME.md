# Batch 1 — adjudication outcome and post-adjudication disposition

```
STATUS: ADJUDICATION RECORD — non-canonical. No record promoted. No batch authorised.
        CONTAINS RECORD-LEVEL DISPOSITIONS — a prohibited input for the blind re-encoder (QA §9).
```

**Role:** Database & Schema, adjudication-application session (not FR, not SR, not BR, not the adjudicator)
**Date:** 2026-08-27
**Branch:** `migration/batch-01-adjudication`, cut from the pushed reconciliation state `6d56d33`, with the BR-basis branch merged in
**Authority:** Product HQ decisions of 2026-08-27 (six human adjudications, the CM-09/R11 disposition and the blind-re-encode replacement), registered as **P-11**; `V1_MIGRATION_QA_PROTOCOL.md` v1.2 §1, §3, §5, §6, §9, §11; P-10

**What this document is not.** It is not verification, not an audit and not a second reading. Human adjudication
settles which of two readings the *evidence* supports; it does not establish that either reading is correct, and
neither adjudication nor reader agreement may be described as verification, audit or human review (QA §8.7). No record
is promoted here and no claim is made beyond the ten records of this batch.

---

## 0. Repository state verified before anything was applied

All four supplied commits were verified to exist and to carry the stated content before any decision was applied.

| Stage | Branch | Commit | Verified |
|---|---|---|---|
| Pre-start gate | `data/v1-minimum-model` | `6cd8592` | yes |
| FR-1 | `migration/batch-01-fr1` | `212c80d` | yes — `BATCH_01_FR1_LOG.md`, `batch_01_fr1.yaml` |
| SR-1 | `migration/batch-01-sr1` | `9d8ea51` | yes — `batch_01_sr1.yaml` |
| Reconciliation | `migration/batch-01-reconciliation` | `6d56d33` | yes — reconciliation record, disagreement register, adjudication packet |

**A structural finding, recorded because it becomes a gate before G3.** The three read branches and the reconciliation
branch are **siblings**, each cut directly from `6cd8592`. No branch contains FR-1, SR-1 and the reconciliation
together. G1 is specified to run on the whole batch file and G3 is a cross-record review of a completed batch; neither
can be executed over a tree that holds only one of the two encodings. An integration branch is required before G3, and
producing it is not a documentation task — see §6, gate G3-6.

---

## 1. The six human adjudications, and how each was applied

Each decision is recorded with the reading that was **not** adopted, as QA §1 requires: *a decision that leaves no
trace of the alternative is not adjudication.*

### A-1 — Manager ≠ fund entity (register `MD-1`, packet DECISION 1) — **OPTION B**

**Decided:** a manager entity is not substituted for the entity of a financial structure unless the evidence
establishes that relationship. Where the structure is identifiable but its vehicle/entity cannot be established, the
entity relationship is preserved as **unresolved**. Managing a structure does not make the manager the contractual or
payment recipient.

**Reading adopted:** FR-1's. **Reading not adopted:** SR-1's — that "BTG Pactual TIG" in the offtake announcements
identifies the fund itself, making it the Object's own entity and the direct counterparty on both offtake Legs.

**Applied:**

- **`F-37`** — decisive. `vehicle_entity` stays unestablished; `b2_4` **unresolved**; SR-1's `EN-BTG-TIG` is not
  adopted. The B2 vector is `met / met / met / unresolved`, and the derived verdict is **unresolved** (R1: `qualifies`
  requires all four `met`). The Microsoft and Meta **Payer** identifications are *not* disturbed: A-1 governs who the
  Object's own entity is on the receiving side, not who pays. FR-1's Leg endpoints on the recipient side stay unknown.
- **`F-134`** — applied to the extent the packet describes: SR-1's routing of both Legs to `EN-SIENNA-IM` and its
  `vehicle_entity: EN-SIENNA-IM` are **not adopted**; the endpoints stay unknown, per FR-1. The record nevertheless
  **remains parked** (§3) and no verdict is derived from this.
- **`F-73`** — applied, and it interacts with A-4. See §2, which is the one point this session could not close.

### A-2 — Linked instruments: Nature payment ≠ investor return (register `MD-2`, packet DECISION 2)

**`F-121`: OPTION A.** The payment supporting biodiversity projects/organisations is the Nature-related payment
relationship. The investor-facing coupon or return is a separate investor-facing relationship and is not substituted
for it merely because the two are linked.

**`F-10`: OPTION C.** Where the evidence supports both the Nature-related economic/payment relationship and the
investor-facing linked return, **both are modelled, as separate relationships**. A complex linked instrument is not
forced into a single canonical "Nature payment".

**Reading not adopted (both records):** SR-1's — that the investor-facing linked coupon carries the Nature
Relationship and the disbursement to the project developer is a downstream movement of someone else's payment with no
Payer.

**Applied:**

- **`F-121`** — the corporate *mécénat* contribution is the Nature payment (`revenue_in` / `existence`), not
  `capital_in` / `unclear`. Everything downstream of that single judgement follows FR-1: `b2_3` **met**, `b2_4`
  **met**, the Payer recorded (A-3), B2 vector `met / met / met / met`, derived verdict **qualifies**. Because the
  *mécénat* is a payment and not a contractual term, **R11 never engages on this record** and A-7 is moot for it.
- **`F-10`** — both relationships are modelled and neither is collapsed into the other: the outbound payment for the
  Nature outcome **and** the investor-facing linked coupon. The CRU receipt is a revenue relationship of the Object.
  B2 vector `met / met / met / met` on both reads; derived verdict **qualifies**.
- **One item on `F-10` is not settled by OPTION C** — the investor-return **attribution state** on the variable
  coupon (`attributable_to_specific_engine` / `instrument_mechanics` in FR-1 against `unresolved` /
  `not_established` in SR-1). OPTION C decides *how many relationships are modelled*, not what the attribution state
  of one of them is. Investor-return attribution is P-10 material category 7 and QA §3 area 10, and CM-52 records it
  as the pilot's worst failure mode — all three v2 attributions were downgraded in the v3 re-audit. **Left open and
  escalated** (§7, K-2). `F-10` therefore does not leave G2 in this session.

### A-3 — Payer state is mandatory on payer-eligible relationships (register `MD-3`, packet DECISION 3) — **OPTION A**

**Decided:** every payer-eligible relationship carries an **explicit Payer state**. This does not require an
identified Payer — identified, class-identified, unknown/unresolved and not-applicable are all valid outcomes as the
frozen model and manual permit. Absence of a Payer block must not ambiguously mean either "not investigated" or
"unknown". **Unknown is a valid research result. A Payer is never invented to satisfy this requirement.**

**Reading adopted:** FR-1's recording discipline — 23 of 23 eligible Legs carry a reasoned block. **Reading not
adopted:** SR-1's — a block only where the model forces one, 4 of 16, no identified Nature Payer anywhere.

**Applied to `F-10`, `F-37`, `F-73`, `F-121`, `F-128`.** The decision is about *recording*, not about whether any
particular identification is correct: it settles that the state must be explicit and honest. FR-1's six named or
class-identified Nature Payers stand as recorded values; the identifications on `F-10` and `F-121` were additionally
conditioned on A-2 (both resolved in FR-1's direction) and `F-73`'s on A-4 (resolved in FR-1's direction).
`F-128`'s `payer_benefit: unknown` stands — it is the discipline the rule asks for, not a gap.

**Consequence that must not be lost.** **SR-1's encoding does not satisfy A-3**: twelve payer-eligible Legs in a
G1-clean file carry no block. This is not a defect to be repaired retroactively in SR-1's file — a reader's output is
not edited after the fact — but it means SR-1's file cannot serve as the batch's encoding of record without rework.
See §7, K-3.

**Enforcement gap, recorded and not closed.** The gate enforces Payer-block *absence* rules (R3) and nothing enforces
*presence* on an eligible Leg. Carried as `MIGRATION_FOLLOW_UPS.md` **FU-02** for Database & Schema, per Product HQ's
instruction to record it for later follow-up. Not patched in flight; not a blocker for this batch.

### A-4 — Financial object ≠ legal entity (register `MD-4`, packet DECISION 4) — **OPTION A**

**Decided:** an identifiable financial structure may qualify as an Object even where it is not itself a separate legal
entity. For the Gabon debt conversion: the structure may be treated as the Object where the structure itself is
sufficiently evidenced and identifiable; Gabon may remain the issuer; an unidentified or unevidenced separate
vehicle/SPV **remains unresolved**. Financial Object and Legal Entity are not required to be the same thing, and a
vehicle is not invented merely because a structure exists.

**Reading adopted:** FR-1's on B2.1. **Reading not adopted:** SR-1's — that without an identified issuing structure
separate from the sovereign, B2.1 stays unresolved and the record does not enter the Object population.

**Applied to `F-73`:** `b2_1` **met**, `object_class: vehicle`. The unnamed issuing vehicle is recorded as an
unresolved item under CM-07, not treated as defeating identifiability and not filled in. Recorded alongside: SR-1 did
not recover the Bank of America release where the structuring detail lives, so this disagreement was partly a
source-access difference and not only a difference of reading.

### A-5 — Operating-company capital ≠ fund capital (register `MD-5`, packet DECISION 5) — **OPTION A**

**Decided:** the £25m is not attributed to RE(Darwin) unless evidence establishes that it is capital committed to that
financial structure. Evidence of an investment or shareholding in Rebalance Earth as an operating company or manager
does not establish a capital commitment to the structure it manages.

**Reading adopted:** FR-1's — zero Legs on this record, with the ambiguity recorded as a named unresolved item.
**Reading not adopted:** SR-1's £25m `capital_in` Leg from `EN-WY-PENSION` to `EN-REBALANCE-EARTH`.

**Applied to `F-108`:** the £25m is **not** recorded as capital into the Object. B2 vector unchanged on both reads —
`met / unresolved / unresolved / unresolved`, derived verdict **unresolved** — so the adjudication changes nothing in
the verdict and everything in what the record shows: a named structure with an honest empty middle rather than a
£25m cornerstone commitment the evidence does not establish.

**Not disposed of by A-5, and not adjudicated:** SR-1's beneficiary `revenue_in` Leg, rated
`record_level_only` / `analyst_interpretation` / `low` while SR-1 states elsewhere that no contract evidences it. That
is an evidence-linkage and confidence question, already routed to **G3** by the reconciliation §3.6 rather than to the
adjudicator, and it stays there.

### A-6 — Conflicting figures stay unresolved; targets stay targets (register `MD-6`, packet DECISION 6) — **OPTION A**

**Decided:** where authoritative sources report conflicting figures and the conflict cannot be resolved by the
approved evidence rules, the canonical amount remains **null/unresolved** and the conflicting evidence is preserved.
One figure is never silently selected. A prospective, target, ambition or future-fundraising amount is never promoted
into contracted, raised or deployed capital; where the schema supports it, it may remain represented in its actual
semantic state.

**Reading adopted:** FR-1's on both records. **Reading not adopted:** SR-1's — EUR 6,000,000 recorded for `F-03` with
the tension in a note, and EUR 40,000,000 recorded for `F-121` as contracted capital.

**Applied:**

- **`F-03`** — the facility size stays **null/unresolved**. Both EIB-published figures are preserved in the basis as
  conflicting evidence and the reconciliation stays a named unresolved item (CM-81). Neither figure is selected and
  the conflict remains visible as a conflict. B2 vector unchanged and identical on both reads —
  `met / met / unresolved / unresolved`, derived verdict **unresolved**.
- **`F-121`** — the ten-year fundraising target is **not** contracted capital (CM-79 already forbids a projection
  carrying a realised or committed type). The amount reported as actually collected in 2023 stands as the realised
  figure. The target may be represented in its own semantic state where the schema supports that, and nowhere else.

---

## 2. The one point this session could not close: `F-73`'s B2.4

**This is a genuine interaction between two of Product HQ's own decisions, not a reopening of either.** It is stated
rather than resolved, because resolving it would be a silent adjudication of the kind the assignment forbids.

- **A-4 settles B2.1**: the structure is the Object, Gabon remains the issuer, an unidentified separate vehicle/SPV
  remains unresolved.
- **A-1 settles the entity rule**: where the structure is identifiable but the relevant vehicle/entity cannot be
  established, **the entity relationship is preserved as unresolved**.
- **FR-1 coded `b2_4: met` with `vehicle_entity` empty**, recording that R12 does not exercise because the vehicle
  entity is null, and assessing B2.4 on the *organising* limb instead. R12 requires the Object's **own entity** to be
  a party to a qualification-supporting relationship, and the gate does not fire where the entity is absent — the same
  shape of enforcement gap as FU-02.

Two readings are available and the decisions as issued support each:

| Reading | B2.4 | Derived verdict | Rests on |
|---|---|---|---|
| **(i)** The Object's entity is unresolved (no vehicle established; Gabon is the issuer, not the Object's own entity), so R12 cannot be satisfied | `unresolved` | **unresolved** | A-1's "preserve the entity relationship as unresolved" + A-4's "an unidentified vehicle/SPV remains unresolved" |
| **(ii)** Gabon, being an evidenced issuer and not a *manager* standing in, is the Object's own entity for R12; A-1 bars manager substitution and Gabon is not a manager | `met` | **qualifies** | A-4's "Gabon may remain the issuer" + A-1's scope being limited to manager substitution |

**Why it matters and why it cannot be waved through.** Under (i) `F-73` reaches `met / met / met / unresolved` and the
derived verdict is **unresolved**; under (ii) it reaches four `met` and **qualifies**. The adjudication packet's
DECISION 4 consequence line anticipated "F-73 qualifies", but it was written holding FR-1's `b2_4: met` constant —
before A-1 was decided. **`F-73`'s verdict is therefore withheld in this session** and the record does not leave G2.
Escalated as **K-1** (§7). Under either reading, `b2_1`, `b2_2` and `b2_3` are settled: `met / met / met`.

**A-7 does not bear on this.** FR-1 carries the Nature payment on `F-73` as a `revenue_in` / `existence` Leg, so R11
is satisfied on the adopted reading and never engages.

---

## 3. CM-09 / R11 — resolution and the versioned action taken

**Decision applied: OPTION B.** The operative R11 threshold remains controlling for Batch 1. A `contractual_term` by
itself does **not** satisfy an existence / realised-allocation qualification requirement. A `contractual_term`
nevertheless remains **first-class evidence** of design, obligation, terms or binding where the canonical model
permits it, and is recorded rather than discarded. The distinction preserved is:

> contractual obligation / design **≠** evidenced existence / payment / allocation.

**Effect on the two affected records.** SR-1's `contractual_term`-only route to B2.3 fails on both `F-73` and `F-121`,
as SR-1 itself recorded when it deferred to the enforced gate — which QA §6 rule 1 required of it and which was
correct. On both records the adopted reading is FR-1's `existence` route (A-2 for `F-121`, A-4 for `F-73`), so R11
does not engage on either record's adopted encoding. **Resolving R11 promoted nothing by itself**, exactly as the
reconciliation predicted.

**The versioned action taken — the minimum that records and harmonises without rewriting history.**

The inconsistency sits inside the frozen documentation, not in the gate: R11's operative clause admits `existence` or
a designated allocation; R11's own rider, CM-09 and CM-28 each promise a third, contractual-term path that no rule
defines and no support form carries. `v1_migration_gate.py` implements the operative clause exactly and is **not** in
error.

The harmonisation was made through the documents' **own change-control mechanism**, which requires superseded text to
be *marked superseded, not deleted*:

| File | Action | Version |
|---|---|---|
| `database/schema/MINIMUM_V1_MODEL_v1.0.md` | R11's rider struck in place and marked **SUPERSEDED**, dated and attributed; a `v1.1` entry added under Change control stating what is superseded, the evidence, what is preserved, and why this is a clause-3 revision and not a clause-2 methodological change | v1.0 → **v1.1** |
| `database/schema/V1_CODING_MANUAL_v1.0.md` | the contractual-term limb struck in place and marked **SUPERSEDED** in **CM-09** and **CM-28** only | v1.0 → **v1.1** |
| `governance/PRODUCT_DECISIONS.md` | **P-11 §2** registers the disposition; P-10 clause 6 marked superseded as to the BR sample only | living |
| `database/schema/v1_migration_gate.py` | **unmodified** — it already implemented the operative clause | — |

**Why this does not disturb the frozen Batch-1 audit trail.** Nothing that qualified under v1.0 qualifies differently
under v1.1: the gate behaviour is byte-identical and no encoding changes state. Batch 1 was coded against v1.0 at
`6cd8592`, and that remains true and verifiable — the v1.1 text lives on a branch cut from that same gate commit, and
the FR-1, SR-1 and reconciliation commits are untouched. The file names retain `_v1.0` so that every existing
reference resolves; the version is carried in the document header.

**Still required, and deliberately not done here.** Whether a contractual-term qualification path should be *opened*
is a different question from withdrawing the promise of one. Opening it would alter qualification, would need an
evidentiary standard for a `terms` Leg (R13's circularity guard attaches to `existence` relationships only and would
not cover it), and is a **clause-2 methodological change for Methodology**. It is not made here and is not implied by
OPTION B.

---

## 4. Blind re-encode — replacement recorded, BR **not** executed

**`F-118` is withdrawn as the Batch-1 blind reproduction test.** Its expected outcome — the
`rejected_no_entity_retained` disposition and the zero Leg count — is disclosed verbatim by
`MINIMUM_V1_MODEL_v1.0.md` Part 13, a mandatory BR input. A run on it cannot satisfy the blind condition.

**Replacement BR record: `F-03`.** Registered in **P-11 §3**, and carried into `V1_MIGRATION_QA_PROTOCOL.md` v1.2 §5
and §9, with P-10 clause 6's sample marked superseded rather than rewritten. The blind re-encode requirement itself is
**unweakened**: mandatory, genuinely blind, and a **batch-level** condition of promotion.

**A standing eligibility test was added** (QA v1.2 §5, P-11 §3): before any future sample is confirmed, the candidate
is checked against every document the blind re-encoder is required to read, and a record whose outcome a mandatory
input discloses is ineligible.

**BR was NOT executed in this session, and this session is not eligible to execute it.** It holds FR-1, SR-1, the
reconciliation, the adjudication packet and Product HQ's `F-03` adjudication. The handoff is prepared in
`BATCH_01_BR_HANDOFF.md` on the `migration/batch-01-br-basis` branch, which was cut from `6cd8592` precisely so that
the read, reconciliation and adjudication artefacts are **unreachable from its history**. The eligibility check of
every allowed BR input against any disclosure of `F-03` is recorded in that document's §7, together with one residual
limitation that Product HQ may elect to remove.

---

## 5. Post-adjudication disposition, all ten records

Verdicts are **derived** (R1: `qualifies` requires all four B2 conditions `met`; `unresolved` otherwise, absent a
`not_met`). No record is promoted; G2 exit is not promotion.

| Record | B2 vector after adjudication | Derived verdict | G2 status | Blocked by |
|---|---|---|---|---|
| `F-03` | `met / met / unresolved / unresolved` | **unresolved** | **leaves G2** | batch BR condition — and it is now itself the BR record |
| `F-10` | `met / met / met / met` | **qualifies** | **stays in G2** | K-2: investor-return attribution state on the variable coupon, not settled by A-2 OPTION C |
| `F-37` | `met / met / met / unresolved` | **unresolved** | **leaves G2** | batch BR condition; `aggregation_boundary` carried to G3 |
| `F-73` | `met / met / met / ` **open** | **withheld** | **stays in G2** | K-1: B2.4 under the A-1 × A-4 interaction (§2) |
| `F-108` | `met / unresolved / unresolved / unresolved` | **unresolved** | **leaves G2** | batch BR condition; evidence-confidence item and parked-flag inconsistency carried to G3 |
| `F-114` | `unresolved / — / — / unresolved` | **unresolved** | **parked** | Methodology, CM-02/CM-69 — unchanged (§6); plus an incomplete second read |
| `F-118` | rejected candidate, `rejected_no_entity_retained`, zero Legs | **rejected** | **leaves G2** | batch BR condition. No longer the BR record |
| `F-121` | `met / met / met / met` | **qualifies** | **leaves G2** | batch BR condition |
| `F-128` | `met / met / met / met` | **qualifies** | **leaves G2** | batch BR condition |
| `F-134` | `met / met / unresolved / unresolved` | **unresolved** | **parked** | Methodology, CM-28a — unchanged (§6) |

**Summary against the ten-record denominator.** Six records leave G2 (`F-03`, `F-37`, `F-108`, `F-118`, `F-121`,
`F-128`); two stay in G2 on a newly identified open point (`F-10`, `F-73`); two remain parked on pre-existing
Methodology questions (`F-114`, `F-134`). **No record proceeds to G3, and none is promoted**: the blind re-encode is a
batch condition and is unmet. No corpus-level, prevalence or extrapolated claim is made or implied from these ten
records.

**Two cross-record items go to G3 rather than being decided here.**

1. **`F-121` carries a sponsor entity as the Object's own entity** while A-1 now bars the analogous manager
   substitution on `F-37`. The readers did not disagree on `F-121`, so it is not an adjudication item — but whether
   the two records are consistent under A-1 is exactly a G3 cross-record consistency question, and it is carried
   there.
2. Everything the reconciliation already carried forward: the evidence linkage and confidence distribution, the
   `F-37` `aggregation_boundary` split (which must be settled before any figure from this batch is aggregated under
   F11), the `F-108` parked-flag inconsistency, vocabulary first use, and the §7 statement of what the batch supports.

---

## 6. `F-114` and `F-134` — still parked, and this session did not touch the questions

**Both remain parked on their existing Methodology questions.** None of the six adjudications, the CM-09/R11
disposition or the BR replacement bears on either question, and neither question is resolved, narrowed or
pre-answered here.

- **`F-114`** — parked on **CM-02 / CM-69**: whether ProFloresta+ is a Mechanism, whether the winning suppliers are
  the Objects, or whether there is no Object. Both readers hold `b2_1` unresolved. The `MD-7` disagreement (does an
  auction award, with contracts in the future tense, evidence a payment relationship under B2.2?) **stays deferred**:
  QA §1's standing instruction is that a scarce human decision is not spent on a record that cannot proceed either
  way. **Additional finding carried forward:** SR-1 declared two of three revenue Legs "not fully drafted in this SR-1
  pass", so `F-114` has not had a complete second read. If Methodology unparks it, the record needs a completed G2
  before it can move, not only an adjudication of `MD-7`.
- **`F-134`** — parked on **CM-28a**: whether a dedicated Nature mandate constitutes a B7 allocation where the
  evidence does not establish what is financed. `MD-8` (does the fund have an evidenced credit-service revenue
  relationship when no borrower, loan or deployment is evidenced?) **stays deferred** on the same reasoning. A-1 has
  been applied to the record's Leg endpoints and to SR-1's `vehicle_entity` (§1), and A-5's principle bears on it, but
  neither unparks it and no verdict is derived.

**Unchanged and still open**, recorded so it is not lost behind the adjudications: the frozen Coding Manual's CM-39
concessionality example on `F-114` (~1% p.a.) is contradicted by both independent 2026 reads of the live source
(~2%). Flagged by the reconciliation, not repaired, and not addressed by any decision in this round.

---

## 7. Product HQ decisions still required

| # | Decision required | Why it cannot be taken here | Blocks |
|---|---|---|---|
| **K-1** | **`F-73` B2.4.** Is the Object's entity unresolved (reading (i)), or is Gabon the Object's own entity for R12 (reading (ii))? | It is an interaction between A-1 and A-4 that the issued decisions support both ways; deciding it would be a silent adjudication and would move a verdict between `unresolved` and `qualifies` | `F-73` leaving G2 |
| **K-2** | **`F-10` investor-return attribution state** on the variable coupon: `attributable_to_specific_engine` / `instrument_mechanics`, or `unresolved` / `not_established`? | A-2 OPTION C decides how many relationships are modelled, not the attribution state of one of them. P-10 material category 7; CM-52 records this field as the pilot's worst failure | `F-10` leaving G2 |
| **K-3** | **Which encoding becomes the batch's record of encoding**, and how the adjudication outcomes are applied to it | FR-1's and SR-1's files are two independent reads, not drafts; neither is edited retroactively. SR-1's file additionally does not satisfy A-3. Producing a reconciled batch encoding is a coding act that needs an authorised owner and information state | G3, and promotion |
| **K-4** | **Human-adjudication time for the Batch-1 Economics Calibration** | QA §11 requires adjudication *time* alongside adjudication *events*. Events are recorded (§8); time was not reported to this session and cannot be estimated without inventing it | completeness of the Batch-1 Economics Calibration, and any Batch-2 authorisation that rests on it |
| **K-5** | **P-11 §1 as a BR input, or not.** The general distinctions were settled with Batch-1 evidence in view, including `F-03`'s | Withholding or including a rule from BR's inputs is a protocol decision, not a schema one. Stated in `BATCH_01_BR_HANDOFF.md` §7 | nothing — BR proceeds either way, but the choice should be made before it starts |
| **K-6** | **CM-39** (`F-114` concessionality, ~1% against both reads' ~2%) — correct the frozen manual under change control, or record it as an open contradiction? | A frozen-document correction is Product HQ's under change control; the reconciliation flagged and did not repair it | nothing now; it is a known defect in a mandatory reader input |
| **K-7** | **Are the frozen model's worked-case tables normative for new encodings or descriptive of the pilot?** | Undecided in the frozen documents; it changes how `F-10`, `F-37` and `F-114` are read | G3's drift and consistency findings |

**Not a Product HQ decision, but a Methodology one, and still outstanding:** CM-02/CM-69 (`F-114`) and CM-28a
(`F-134`).

---

## 8. Research Economics — adjudication portion (QA §11)

Recorded separately from FR time, SR time, source recovery, G1 correction, BR and G3, as §11 requires. **Human
adjudication events are recorded separately from the material-disagreement count**, per the P-10 addendum: Batch 1
exists partly to measure how much human adjudication the protocol actually demands, and merging the two would destroy
that measurement.

### Human adjudication

| Measure | Observed |
|---|---|
| **Human adjudication events** | **6** — the six grouped decisions A-1…A-6 |
| Records reached by those six events | **8** (`F-03`, `F-10`, `F-37`, `F-73`, `F-108`, `F-121`, `F-128`, and `F-134` to the extent A-1 describes) |
| Material disagreements resolved by adjudication | **6 of 8**; 2 remain deferred behind Methodology parks |
| Material disagreements **created** by adjudication | **1** — `F-73` B2.4 (K-1), an interaction between two decisions rather than between two readers |
| Human adjudication **time** | **not reported to this session.** Required by §11; see K-4. Not estimated |
| Batch-level Product HQ decisions, **not** adjudication events | **2** — the CM-09/R11 disposition and the blind-re-encode replacement. Logged apart because they settle governance, not a reader disagreement |
| Adjudication events per record, this batch | 6 events across 10 records. **Batch-1 denominator only** — no rate, no projection, no Batch-2 inference |

### This session (Database & Schema, adjudication application)

| Measure | Observed |
|---|---|
| Elapsed | 06:56Z–07:12Z, **~16 minutes** |
| — repository state verification, reading the four commits and three reconciliation artefacts | ~5 min |
| — applying the six adjudications and deriving the per-record disposition | ~4 min |
| — CM-09/R11 versioned harmonisation across model, manual and register | ~3 min |
| — BR eligibility check across all allowed inputs, and the BR handoff | ~4 min |
| **Source recovery** | **0 minutes.** No source was opened. Opening one would have made this session a further reader |
| G1 correction | 0 — no staging file was modified |
| **BR** | **0 — not started, and this session is ineligible** |
| **G3** | **0 — not started** |

**Three constraints on reading any of this, carried unchanged from the reconciliation.**

1. **Model-session elapsed time is not a human reviewer run rate.** Nothing here is commensurable with the protocol's
   75–105 human-hour estimate and it must not be reported against it.
2. **The adjudication cost scaled with the number of *grouped decisions*, not with the number of records** — six
   decisions covered eight records, and the two parked records cost nothing because they could not proceed either way.
   Whether that grouping ratio holds is unknown from one batch.
3. **The human-adjudication half of the measurement is incomplete** while K-4 is open. Any statement about what
   adjudication costs is unsupported until it is closed.

**No Batch-2 recommendation is made and no Batch-2 work is authorised.**

---

## 9. Gates that must occur before BR, and before G3

**Before BR:**

| # | Gate |
|---|---|
| BR-1 | The BR-basis branch is pushed and its exact commit SHA supplied with the handoff (`git rev-parse migration/batch-01-br-basis`) |
| BR-2 | K-5 decided: P-11 §1 included in, or withheld from, BR's inputs |
| BR-3 | A fresh session with a genuinely clean information state confirms, in writing and per item, that it has seen none of the prohibited inputs in `BATCH_01_BR_HANDOFF.md` §5 |

**Before G3:**

| # | Gate |
|---|---|
| G3-1 | The `F-03` blind re-encode is **completed** by an eligible session, and its output G1-clean |
| G3-2 | The BR result is compared to the batch encoding **by someone who is not BR** — the comparison is a separate act and doing it inside the BR session destroys the blindness of the result |
| G3-3 | K-1 (`F-73` B2.4) and K-2 (`F-10` attribution) decided, so that no record leaves G2 with an open `adjudicate` item |
| G3-4 | Methodology answers CM-02/CM-69 and CM-28a, **or** Product HQ decides explicitly that G3 runs on eight records with two parked and states that in the batch's §7 claim statement |
| G3-5 | If `F-114` unparks: a **completed** second read, since two of its three revenue Legs were never drafted in SR-1 |
| G3-6 | **An integration branch exists that carries FR-1, SR-1, the reconciliation and this adjudication together**, with the gate re-run over it. No branch does today (§0); G1 is specified to run over the whole batch file and G3 is a cross-record review, and neither is executable over a tree holding one encoding |
| G3-7 | K-3 decided: which encoding is the batch's record of encoding, and adjudication outcomes applied to it — including A-3's Payer states on every eligible Leg |

---

## 10. Constraints observed

- **No canonical record was modified.** Nothing in `database/source/` was touched; it remains empty of Batch-1
  records. No legacy input was modified — both registers are byte-identical to `6cd8592`.
- **No reader output was modified.** `batch_01_fr1.yaml`, `BATCH_01_FR1_LOG.md` and `batch_01_sr1.yaml` are untouched
  on their own branches and are untouched in this branch's tree. Adjudication outcomes are recorded *about* the reads,
  never written *into* them.
- **`v1_migration_gate.py` is unmodified**, and no gate was bypassed, disabled or partially run. No staging file was
  changed, so no re-gate was required; the reconciliation's record of 0 violations on each of the two staging files
  stands unaltered.
- **BR was not executed**, and this session recorded its own ineligibility rather than proceeding.
- **Batch 2 was not started.** No record outside the approved ten was opened, read or coded.
- **No corpus-level count, prevalence estimate or 134-record extrapolation** appears anywhere in this document. Every
  count states the ten-record batch as its denominator.
- **No Product, Methodology or evidence question was silently resolved beyond the decisions supplied.** Seven remain
  open and are named in §7; two Methodology questions remain parked; where two supplied decisions interacted, the
  interaction was escalated rather than settled (§2).
- **Neither adjudication nor reader agreement is described as verification, audit or human review** anywhere in this
  document, and the reconciliation's finding stands: part of the FR/SR agreement in this batch is explained by shared
  disclosure in mandatory documents, not by reproducibility.
- **No frontend or schema redesign** was undertaken. The data distinctions Product HQ required to remain
  representable are registered in P-11 §1; where the frozen schema could not carry one without a methodological or
  architectural change, the point was escalated rather than invented around — see FU-02 (Payer-block presence) and
  §2's R12 enforcement observation.
