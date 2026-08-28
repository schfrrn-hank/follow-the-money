# Batch 1 — integration branch and the G1 run over the integrated state

Gate reference: `BATCH_01_ADJUDICATION_OUTCOME.md` §9, gate **G3-6** — *"An integration branch exists that
carries FR-1, SR-1, the reconciliation and this adjudication together, with the gate re-run over it."*

Date: 2026-08-27. Owner role: Database & Schema (integration and gate execution). This session is **not** BR
for `F-03` and holds the reconciliation and adjudication artefacts, which is the information state G3-2
requires of whoever performs the BR comparison.

---

## 0. What this branch is

`migration/batch-01-integration`, cut from `migration/batch-01-adjudication` (`9fe36a7`) and merged with:

| Branch | Commit | Brings |
|---|---|---|
| `migration/batch-01-fr1` | `212c80d` | `database/staging/batch_01_fr1.yaml`, `BATCH_01_FR1_LOG.md` |
| `migration/batch-01-sr1` | `9d8ea51` | `database/staging/batch_01_sr1.yaml` |

`9fe36a7` already carried the reconciliation (`6d56d33`) and the BR basis (`e8cc4ec`), so the resulting tree is
the first one in the repository that holds **FR-1, SR-1, the reconciliation and the adjudication together**.

## 1. What this branch is NOT

- **It is not a merged or reconciled encoding.** Both reader files are present side by side, unaltered. No
  third file was produced. **K-3 is not decided here** and nothing on this branch decides it. Producing the
  batch's record of encoding remains a coding act awaiting an authorised owner (adjudication outcome §7, K-3;
  gate G3-7).
- **It does not carry the blind re-encode.** `database/staging/batch_01_br_f03.yaml` and
  `BATCH_01_BR_LOG.md` stay on `migration/batch-01-br-f03` (`42052c1`) and are deliberately not merged here.
  The BR comparison (G3-2) has not been run and its authorisation is open — see the Product HQ return of
  2026-08-27 on the BR validity question.
- **It promotes nothing.** `database/source/` is untouched and holds no Batch-1 record.

## 2. Reader outputs verified unmodified

Checked by object hash against the reader branches after the merges:

```
database/staging/batch_01_fr1.yaml        IDENTICAL to migration/batch-01-fr1
database/migrations/BATCH_01_FR1_LOG.md   IDENTICAL to migration/batch-01-fr1
database/staging/batch_01_sr1.yaml        IDENTICAL to migration/batch-01-sr1
```

Governance, model, manual, QA protocol and the adjudication artefacts resolve to the adjudication side
(`9fe36a7`) — verified identical for `V1_MIGRATION_QA_PROTOCOL.md` (v1.2), `BATCH_01_ADJUDICATION_OUTCOME.md`
and `governance/PRODUCT_DECISIONS.md`. The reader branches carry the pre-`e8cc4ec` state of those files and
did not modify them, so the merges took the newer side with no conflict and no content decision.

`database/legacy/` is byte-identical to pre-start `6cd8592`. Both registers remain immutable (QA §8.4).

## 3. G1 over the integrated state

`database/schema/v1_migration_gate.py` is object `620cb19` on **every** Batch-1 branch — pre-start, FR-1, SR-1,
adjudication, BR and this branch. The gate was not modified, bypassed, disabled or partially run (QA §8.3).

```
python3 database/schema/v1_migration_gate.py database/staging/batch_01_fr1.yaml
  objects: 9   rejected/entity-only: 1   entities: 26   legs: 31   evidence pointers: 97
  0 violations of implemented validation rules.   exit 0

python3 database/schema/v1_migration_gate.py database/staging/batch_01_sr1.yaml
  objects: 9   rejected/entity-only: 1   entities: 36   legs: 23   evidence pointers: 27
  0 violations of implemented validation rules.   exit 0
```

For completeness, re-run on the BR branch and reproducing the BR session's own result:

```
python3 database/schema/v1_migration_gate.py database/staging/batch_01_br_f03.yaml
  objects: 1   rejected/entity-only: 0   entities: 5   legs: 7   evidence pointers: 5
  0 violations of implemented validation rules.   exit 0
```

**G1: PASS** over the integrated Batch-1 state, stated in the only permitted phrasing (CM-93). This is a floor,
not a warrant: it is not evidence that the Coding Manual was followed and it is not a quality claim.

The evidence-pointer counts (97 against 27) are not a quality comparison between the reads. They are the
already-recorded consequence of PEF-2 in the reconciliation register — SR-1 did not attempt 12 of the 29
manifest source lines. Recorded here because it bears on any comparison that touches evidence attachment.

## 4. Gate status after this branch

| Gate | Status |
|---|---|
| G3-1 — BR completed and G1-clean | **done** (`42052c1`), re-verified above |
| G3-2 — BR compared to the batch encoding by someone who is not BR | **blocked** — BR validity undetermined; and K-3/G3-7 leaves "the batch encoding" undefined as an artefact |
| G3-3 — K-1 and K-2 decided | **open** |
| G3-4 — Methodology on CM-02/CM-69 and CM-28a, or an explicit Product HQ eight-record decision | **open** |
| G3-5 — completed second read for `F-114` if it unparks | **open**, conditional |
| G3-6 — integration branch, gate re-run over it | **closed by this branch** |
| G3-7 — K-3 decided and adjudication outcomes applied to the batch encoding | **open** |

G3 is therefore **not authorised to run**. No record is promoted; no corpus-level, prevalence or extrapolated
claim is made from these ten records.
