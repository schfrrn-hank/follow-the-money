# Batch 1 — post-`F-03` governance and provenance register

```
STATUS: GOVERNED; P-16 AND P-17 APPLIED; G3 BLOCKED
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
| P-14.9 | Historical open state; subsequently closed operationally under P-17 (see `BATCH_01_P17_OPERATIONAL_ADJUDICATION.md`) |
| P-14.10 | V1 architecture remains frozen; full re-review found no empirical redesign case |

## 2. `F-03` provenance states

| State | Governed meaning | Repository location / identity | Status |
|---|---|---|---|
| **A** | governed PRE-BR clean encoding; the K-3 `F-03` encoding; contains no BR findings | Historically created outside Git at `/Users/rs/CLEAN_F03_PRE_BR_BUNDLE/F03_ADJUDICATED_ENCODING_CLEAN.yaml`, MD5 `bffc0a157413b82eda722886ad569fb9`; unchanged archival copy at `database/migrations/archive/f03/pre_br/F03_ADJUDICATED_ENCODING_CLEAN.yaml`, archival-registration commit `7b6ae9fef70401434107e6964e6e5740cf9d32ab` | **immutable; governed; byte-verified and archived without modification** |
| **B** | independent Blind Reader encoding | branch `migration/batch-01-br-f03`, commit `42052c166cee0be110060dc9febfd679beb862c0`; `database/staging/batch_01_br_f03.yaml`; execution log `database/migrations/BATCH_01_BR_LOG.md` | **immutable historical artefact; present** |
| **C** | BR comparison / reproducibility findings | Performed by a non-BR integration party on 2026-08-28. Repository refs, external/project files and the Product-HQ project attachments were searched. The contemporaneous return survives in Product-HQ conversation history and the later full re-review references it, but no original durable comparison payload was located. The similarly named attached gate return predates and explicitly stops before comparison, so it is not C | **historical payload unavailable as a durable artefact; not reconstructed** |
| **D** | post-review canonical adjudication state under P-16; staging, not promoted | `database/staging/batch_01_f03_post_review_canonical_d.yaml` | **created 2026-08-28; qualification unresolved** |

The integration artefact at `7560383:database/staging/batch_01_adjudicated.yaml` is not A, C or D: it holds
`F-03` out because that integration session had seen B. P-14.2 supersedes the earlier open designation question
for A, but does not authorise reconstructing A from B or writing a new `F-03` encoding in this registration commit.

### 2.1 State-A archival registration

The historical creation and the later repository archive are deliberately separate:

```yaml
encoding:
  historical_origin: external_clean_worker_output
  historical_path: /Users/rs/CLEAN_F03_PRE_BR_BUNDLE/F03_ADJUDICATED_ENCODING_CLEAN.yaml
  archived_repository_path: database/migrations/archive/f03/pre_br/F03_ADJUDICATED_ENCODING_CLEAN.yaml
  archival_commit: 7b6ae9fef70401434107e6964e6e5740cf9d32ab
  md5: bffc0a157413b82eda722886ad569fb9
  content_modified: false
construction_log:
  historical_origin: external_clean_worker_output
  historical_path: /Users/rs/CLEAN_F03_PRE_BR_BUNDLE/F03_CLEAN_CONSTRUCTION_LOG.md
  archived_repository_path: database/migrations/archive/f03/pre_br/F03_CLEAN_CONSTRUCTION_LOG.md
  archival_commit: 7b6ae9fef70401434107e6964e6e5740cf9d32ab
  md5: 99ad0ac056a36db897aec6961700e0e0
  content_modified: false
```

The YAML's full MD5 matches the contemporaneously reported `bffc0a15…` prefix. Byte comparison (`cmp`) of
both external files against their archived copies passed. Commit `7b6ae9f` is an **ARCHIVAL REGISTRATION**
commit only; it is not and must never be cited as either artefact's historical creation commit.

## 3. G3 blocker state

G3 is **not authorised** and was not run. P-14.3 forbids the previously contemplated reduced-set route.
P-16 / PH-K1 has since been applied operationally through
`database/migrations/BATCH_01_P16_OPERATIONAL_ADJUDICATION.md`. K-1 is therefore closed: `F-73` is
`b2_4: unresolved` with derived qualification `unresolved`. K-2 was subsequently closed under P-17. State D now exists in staging,
but its existence is not promotion and does not remove the remaining G3 blockers.
The remaining blocking state after P-16 operational application is:

- K-2 is operationally closed under P-17; F-10 remains unpromoted pending the clean full Batch-1 construction, consolidated validator implementation and G3;
- `F-114` still requires a completed second read after P-15 application;
- the intended full Batch-1 adjudicated encoding must be constructed from the now-authoritative decisions;
- the consolidated P-16 + P-17 validator specification must be implemented and its regression suite passed;
- the remaining cross-record/G3 items recorded in the K-3 construction log must be closed;
- state D exists in staging but has not been promoted or passed G3.

The missing durable C payload is a closed historical provenance fact, not an instruction to reconstruct C and
not a validator-implementation blocker. The completed QA §5 full re-review closes the re-review action; it does
not close the remaining gates and is not G3.

## 4. Remaining provenance gap

State A is now durably archived with historical origin and later archival registration kept distinct. State C is
stopped: no original durable comparison payload was located, and none was reconstructed from the contemporaneous
return, the later full re-review or any later `F-03` state. Its findings survive only through those references.
Product HQ retains the decision whether to authorise a new record explicitly labelled retrospective.

B remains untouched at `42052c166cee0be110060dc9febfd679beb862c0`. D was not created. No substantive
Batch-1 encoding, methodology, QA protocol, validator or schema was modified.
