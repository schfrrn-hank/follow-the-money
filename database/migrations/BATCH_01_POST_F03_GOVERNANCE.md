# Batch 1 — post-`F-03` governance and provenance register

```
STATUS: GOVERNED; G3 BLOCKED
```

**Authority:** Product Decision P-14 (2026-08-28)

**Authoritative integration lineage inspected:** `9fe36a7` → `2fcae4a` → `7560383`

**Independent BR lineage inspected:** `e8cc4ec` → `42052c1`

**Scope:** governance and provenance only; no recoding, methodology change, validator change or G3 run

## 1. Decisions registered

| ID | Registration |
|---|---|
| P-14.1 | QA §5 full Batch-1 re-review triggered by material `F-03` divergence; re-review complete |
| P-14.2 | four immutable/separate provenance states; clean PRE-BR construction designated as governed K-3 `F-03` encoding; D absent |
| P-14.3 | no reduced-set G3 |
| P-14.4 | source manifest is floor, not ceiling; additional evidence requires provenance / `found_via` and reproducible handover where possible |
| P-14.5 | current archive fallback unavailable until technically reachable |
| P-14.6 | Cross-Reader Consistency Review required for future calibration batches; Batch-2 follow-up |
| P-14.7 | D1 routed to Methodology; FR convention is not a rule |
| P-14.8 | K-1 remains open jointly with R12 after Methodology clarification; `F-73` G1 pass is not evidence because R12 skipped the null `vehicle_entity` case |
| P-14.9 | K-2 remains open for Product HQ |
| P-14.10 | V1 architecture remains frozen; full re-review found no empirical redesign case |

## 2. `F-03` provenance states

| State | Governed meaning | Repository location / identity | Status |
|---|---|---|---|
| **A** | governed PRE-BR clean encoding; the K-3 `F-03` encoding; contains no BR findings | Product HQ designation registered here and in P-14.2. The authoritative refs available on 2026-08-28 contain no committed payload path or blob/commit identity for this historical construction | **immutable; governed; payload location requires Product HQ handoff** |
| **B** | independent Blind Reader encoding | branch `migration/batch-01-br-f03`, commit `42052c166cee0be110060dc9febfd679beb862c0`; `database/staging/batch_01_br_f03.yaml`; execution log `database/migrations/BATCH_01_BR_LOG.md` | **immutable historical artefact; present** |
| **C** | BR comparison / reproducibility findings | Product HQ confirms the comparison/full re-review occurred and is complete. The authoritative refs available on 2026-08-28 contain no committed comparison payload path or blob/commit identity | **immutable historical artefact; payload location requires Product HQ handoff** |
| **D** | later post-review canonical encoding | no file, blob or commit | **does not exist** |

The integration artefact at `7560383:database/staging/batch_01_adjudicated.yaml` is not A, C or D: it holds
`F-03` out because that integration session had seen B. P-14.2 supersedes the earlier open designation question
for A, but does not authorise reconstructing A from B or writing a new `F-03` encoding in this registration commit.

## 3. G3 blocker state

G3 is **not authorised** and was not run. P-14.3 forbids the previously contemplated reduced-set route.
The blocking state after this registration is:

- A and C require their existing immutable payload locations/hashes to be handed into repository provenance;
- K-1 remains open jointly with R12, after Methodology clarification;
- K-2 remains open for Product HQ;
- D1 is with Methodology and is not resolved by adopting FR-1's convention;
- the intended Batch-1 set is not yet reviewable, including the pre-existing parked/incomplete-record blockers
  recorded at `7560383`;
- no post-review canonical encoding (state D) exists.

The completed QA §5 full re-review closes the re-review action; it does not close these gates and is not G3.

## 4. Clarifications / handoff required

No substantive decision is requested. Product HQ needs only to supply the exact repository path plus commit/blob
identity for the already-existing immutable state-A payload and state-C comparison findings. They must be deposited
without alteration. Until then, this register records their governed status but cannot provide cryptographic
repository lineage for their contents.
