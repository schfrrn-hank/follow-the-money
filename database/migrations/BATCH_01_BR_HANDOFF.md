# Batch 1 — Blind Re-Encode (BR) handoff

```
STATUS: HANDOFF — prepared, NOT executed
```

**Record under blind re-encode:** `F-03`
**Authority:** `V1_MIGRATION_QA_PROTOCOL.md` v1.2 §5 and §9; Product Decision **P-11** §3; P-10 clause 6
**Prepared by:** Database & Schema, 2026-08-27, in a session that is **not eligible** to execute this BR
**Prepared for:** a fresh session with a clean information state, holding no prior Batch-1 context

---

## 0. Why this document exists

The Batch-1 blind re-encode was originally sampled on a different record. That record's disposition and Leg count are
stated verbatim in the frozen Minimum V1 Model — a document the blind re-encoder is **required** to read. The sample
was withdrawn under P-11 because a blind run on it would have measured nothing while producing an artefact that looked
like it had.

`F-03` replaces it. `F-03` is one of three Batch-1 records that the pilot never encoded and that no mandatory input
encodes. That eligibility was re-checked against every allowed input listed in §3 before this handoff was written; the
check is recorded in §7.

**The blind re-encode requirement is not weakened.** It remains mandatory, genuinely blind, and a **batch-level**
condition: no Batch-1 record is promoted to `database/source/` until it is met.

---

## 1. The role, in one paragraph

You are **BR**. You produce a full, independent encoding of `F-03` against the frozen model and Coding Manual, working
from the original sources, having seen no prior encoding of this record and no reconciliation or adjudication of it.
You are not reviewing anyone's work; there is nothing for you to check. You will not be told what anyone else
concluded, and you must not go looking. Your encoding is then compared to the batch's, by someone else, after you have
committed it.

**Do not author a verdict.** Assess `B2.1 → B2.2 → B2.3 → B2.4` in order, each with its own basis, and let the
qualification be derived. An evidence gap is the expected outcome, not a problem to solve: `unresolved` with a stated
basis is a correct answer, and a claim is never completed by inference.

---

## 2. Clean starting commit

| | |
|---|---|
| **Repository** | `schfrrn-hank/follow-the-money` |
| **Branch** | `migration/batch-01-br-basis` |
| **Commit** | the **tip of that branch**. A commit cannot name its own hash, so the exact SHA is supplied with this handoff by Product HQ and is also recorded in the Batch-1 adjudication outcome record. Verify before starting: `git rev-parse migration/batch-01-br-basis` must match the SHA you were given |
| **Cut from** | the approved Batch-1 pre-start gate `6cd8592` |

This branch was cut from the pre-start gate deliberately. The first-read, second-read, reconciliation and adjudication
artefacts are on **sibling branches that are not reachable from this branch's history**, so a `git log` or a file
listing on this commit cannot expose them. That property is the point of the branch, and it is lost the moment
somebody checks out a different branch in the same working copy.

Recommended: work from an export of the allowed paths only, not from a full clone.

```bash
git archive --format=tar --prefix=br-f03/ <commit> \
  governance/01_PRODUCT_BRIEF_v1.3_FINAL.md \
  methodology/02_METHODOLOGICAL_CONSTITUTION_v1.2_FINAL.md \
  governance/PRODUCT_DECISIONS.md \
  database/schema/MINIMUM_V1_MODEL_v1.0.md \
  database/schema/V1_CODING_MANUAL_v1.0.md \
  database/schema/v1_migration_gate.py \
  database/legacy/nature_funds_register.yaml.md \
  database/migrations/V1_MIGRATION_QA_PROTOCOL.md \
  database/migrations/V1_MIGRATION_PLAN.md \
  database/migrations/BATCH_01_SOURCE_ACCESS_MANIFEST.md \
  database/migrations/BATCH_01_BR_HANDOFF.md \
  | tar -x -C <workdir>
```

---

## 3. Allowed inputs — exhaustive

Nothing outside this list is an input. "Not listed" means prohibited, not "use judgement".

| Path | What it is |
|---|---|
| `governance/01_PRODUCT_BRIEF_v1.3_FINAL.md` | canonical Product Brief |
| `methodology/02_METHODOLOGICAL_CONSTITUTION_v1.2_FINAL.md` | canonical Methodological Constitution |
| `governance/PRODUCT_DECISIONS.md` | approved product decisions **P-01…P-11**. Rules only — it carries no record's assessment, by design (P-11 scope note) |
| `database/schema/MINIMUM_V1_MODEL_v1.0.md` | frozen model, **v1.1** |
| `database/schema/V1_CODING_MANUAL_v1.0.md` | frozen Coding Manual, **v1.1** |
| `database/schema/v1_migration_gate.py` | the mandatory G1 gate — you run it on your own output |
| `database/legacy/nature_funds_register.yaml.md` | the immutable legacy record. Read the `F-03` entry in full. It is the **input being tested**, never a source and never evidence |
| `database/migrations/V1_MIGRATION_QA_PROTOCOL.md` | this protocol, **v1.2** — §2, §3, §6, §9, §10 in particular |
| `database/migrations/V1_MIGRATION_PLAN.md` | migration plan (Phase 1 scope and batch membership) |
| `database/migrations/BATCH_01_SOURCE_ACCESS_MANIFEST.md` | approved source access, **v1.1**, §3 entry for `F-03`. Access only — it states where evidence is said to live, never what it means |
| `database/migrations/BATCH_01_BR_HANDOFF.md` | this document |
| the original sources | reached per the manifest; see §4 |

**One note on the model and manual.** Both carry worked examples drawn from the pilot. None of them is `F-03`. Whether
those worked tables are normative for new encodings or merely descriptive of the pilot is an open Product HQ /
Methodology question — if a worked case appears to decide something for you, record that you noticed it rather than
treating it as settled.

---

## 4. Source-access instructions

1. Open `BATCH_01_SOURCE_ACCESS_MANIFEST.md` §3, entry `F-03`. It lists the legacy citations verbatim, the source
   type, the access route, the declared status and the access limitations recorded in planning.
2. **Accessibility there is declared, not verified.** No source was opened when the manifest was written. Expect to
   find that a named artefact does not exist, is not reachable, or does not contain what the citation implies.
3. Recover each source yourself. Record, per source line: what you attempted, what you reached, and the retrieval
   date. Where the citation names a publisher rather than an artefact, locating the artefact is your work and its
   cost is measured.
4. **An unrecoverable source is recorded as unrecoverable**, with what was attempted. It is never substituted by
   inference, and never by the legacy record's own claim.
5. You may use sources the manifest does not list if you reach them honestly from the record's own evidence trail.
   Record how you found them. You may **not** use a prior encoding, anyone's notes, or any document from §5 as a
   route to a source.
6. Where a self-published page is the source, prefer an archive snapshot as the stable citation and record both.

**Source recovery time is measured separately** from encoding time (QA §11). Log it.

---

## 5. Prohibited inputs — hard

Exposure to any of these voids the BR. A void BR is **redone by a clean session, not repaired** (QA §8.6 treatment).
You cannot cure exposure by being told to ignore it, and you must stop and report rather than continue.

- `database/staging/batch_01_fr1.yaml`, `database/migrations/BATCH_01_FR1_LOG.md` — first read
- `database/staging/batch_01_sr1.yaml` — second read
- `database/migrations/BATCH_01_RECONCILIATION.md`, `database/migrations/batch_01_reconciliation_register.yaml` — reconciliation
- `database/migrations/BATCH_01_ADJUDICATION_PACKET.md` — the adjudication packet
- `database/migrations/BATCH_01_ADJUDICATION_OUTCOME.md`, `database/migrations/batch_01_adjudication_register.yaml` — adjudication outcomes and record-level dispositions
- the branches `migration/batch-01-fr1`, `migration/batch-01-sr1`, `migration/batch-01-reconciliation`, `migration/batch-01-adjudication` — do not check out, diff, log or fetch them
- `database/staging/v1_pilot_reencoded.yaml`, `database/staging/v1_pilot_selection.md` — prior pilot encodings, out of bounds for FR, SR and BR alike
- `database/audits/` — pilot audit and diff material
- **any Product HQ correspondence, briefing note, return document, session transcript, delivered git bundle or project-memory file that carries a Batch-1 encoding, disagreement, adjudication or disposition.** In the project vault this includes the Batch-1 return and reconciliation documents and any memory file flagged as containing coding results. If your session is offered project memory for this project, **do not open the Batch-1 topic files.**

**Before you begin, state in writing which of the above you have or have not been exposed to.** If any answer is
"yes", you are not BR for this record and the correct action is to say so and stop.

---

## 6. What you produce

1. `database/staging/batch_01_br_f03.yaml` — a full encoding of `F-03` in the same shape the frozen model requires,
   with `qualification` **derived**, every `met` condition naming its support, and every `existence` relationship
   carrying an `independent_evidence_basis`.
2. `database/migrations/BATCH_01_BR_LOG.md` — containing:
   - the information-barrier confirmation from §5, per item;
   - the session identity, so a later reader can reconstruct which reads were independent;
   - the source-recovery log from §4, per source line;
   - your assessment of each of the fourteen §3 judgement areas, signed **per area**, not per record;
   - every escalation raised, under its §6 class, and every gap recorded under CM-97 — **not resolved in flight**;
   - Research Economics per QA §11: source-recovery minutes, encoding minutes, G1-correction minutes, total. No
     monetary rate.
3. A clean G1 run on your own file:

```bash
python3 database/schema/v1_migration_gate.py database/staging/batch_01_br_f03.yaml
```

Exit 0 is the only passing result. The gate is a floor: its output may only ever be described as *"0 violations of
implemented validation rules"*.

Commit on a dedicated branch `migration/batch-01-br-f03`, cut from the commit in §2. Report the branch and commit.
**Do not compare your encoding to anything.** The comparison is not yours and doing it ends the blindness of the
result you just produced.

---

## 7. Eligibility check performed before this handoff was issued

Every allowed input in §3 was searched for any disclosure of `F-03`'s encoding, verdict, Leg count, figures or
judgement values:

| Input | Result |
|---|---|
| `MINIMUM_V1_MODEL_v1.0.md` (v1.1) | no occurrence of `F-03`; no worked case |
| `V1_CODING_MANUAL_v1.0.md` (v1.1) | no occurrence of `F-03`; no worked case |
| `governance/PRODUCT_DECISIONS.md` (P-01…P-11) | `F-03` named **only** as a member of the Batch-1 scope list and as the blind re-encode sample. P-11 states rules only and names no record's assessment |
| `V1_MIGRATION_PLAN.md` | `F-03` named as a batch member and as one of three records the pilot never encoded. No encoding content |
| `V1_MIGRATION_QA_PROTOCOL.md` (v1.2) | `F-03` named as a batch member and as the blind re-encode sample. No encoding content |
| `BATCH_01_SOURCE_ACCESS_MANIFEST.md` (v1.1) | two legacy citations, source types, routes, declared statuses, access limitations. Access only; no interpretation |
| `database/legacy/nature_funds_register.yaml.md` | the legacy `F-03` entry, in full — the immutable input under test, as intended |
| `v1_migration_gate.py` | no record content |

**One residual limitation, stated rather than hidden.** P-11 §1 registers general data distinctions that were settled
during Batch-1 adjudication, and one of them concerns how conflicting published figures and stated targets are
recorded. It is a **rule**, it names no record, and it largely restates CM-79 and CM-81, which were already frozen.
But it was settled with Batch-1 evidence in view, and `F-03` was among the records in view. BR runs against a rule set
that is to that extent downstream of an adjudication touching this record. This is disclosed to Product HQ, who may
elect to withhold P-11 §1 from BR's inputs and have BR code against the `6cd8592` rule state instead; absent that
election, P-11 stands as an input, because a re-encode against a rule state the batch no longer uses would be
uninterpretable.

---

## 8. The prompt for the fresh BR session

Copy from here to the end. Nothing else from this repository, this document included beyond this block, should be
pasted into that session by hand.

```text
You are BR — the blind re-encoder — for record F-03 of Batch 1 of the Follow the Money V1 migration.

Before anything else: confirm your information state. Answer each explicitly, in writing.
Have you seen, in this session or any session whose context you carry: the Batch-1 first read (FR-1), the
Batch-1 second read (SR-1), the FR/SR reconciliation, the Batch-1 adjudication packet or any adjudication
outcome, any prior pilot encoding, or any Product HQ correspondence, return document, bundle or project-memory
file about Batch-1 encodings or dispositions? If the answer to any of these is yes, you are not eligible to be
BR for this record: say so and stop. Do not continue on the basis that you will ignore what you have read.

Repository: schfrrn-hank/follow-the-money
Branch: migration/batch-01-br-basis
Commit: <BR_BASIS_COMMIT — supplied with this handoff; must equal the tip of migration/batch-01-br-basis>

Read database/migrations/BATCH_01_BR_HANDOFF.md first and follow it exactly. Its §3 list of allowed inputs is
exhaustive and its §5 list of prohibited inputs is hard. Do not check out, diff, log or fetch any other branch
of this repository. Do not open any Batch-1 project-memory topic file.

Your task is a full, independent encoding of F-03 against the frozen Minimum V1 Model v1.1 and V1 Coding Manual
v1.1, from the original sources, recovered by you via the approved source-access manifest.

- Assess B2.1, B2.2, B2.3, B2.4 in order, each with its own basis. Derive the qualification; never author it.
- unresolved with a stated basis is a correct answer. Never complete a claim by inference, and never substitute
  the legacy record's claim for evidence.
- Record what you attempted for every source line, including what you could not reach.
- Sign each of the fourteen mandatory G2 judgement areas in QA protocol §3 individually.
- Raise escalations under QA §6 classes; record Coding Manual gaps under CM-97. Resolve nothing in flight.
- Log Research Economics per QA §11: source-recovery minutes, encoding minutes, G1-correction minutes, total.
  No monetary rate, no extrapolation.

Produce database/staging/batch_01_br_f03.yaml and database/migrations/BATCH_01_BR_LOG.md, run
python3 database/schema/v1_migration_gate.py database/staging/batch_01_br_f03.yaml until it exits 0, and commit
on branch migration/batch-01-br-f03 cut from the commit above. Report the branch and commit.

Do not compare your encoding to anyone else's, do not ask for anyone else's, and do not describe your result as
verification of anything. Comparison happens elsewhere, after you have committed.
```
