# E-23/F-119 Pre-Start Reader Controls

```text
STATUS: PASS — PRE-START CONTROLS ESTABLISHED; FR/SR/BR NOT STARTED
```

**Date:** 2026-09-01

**Scope:** exactly `E-23` and `F-119`

**Authority ref:** `governance/product-decision-id-integration-p19-p23-2026-09-01` at verified remote HEAD `fdecf98c42aa20bd7dcb7fcaad429addc0f795b8`

**Active baseline:** `database/migrations/V1_PRODUCTION_BASELINE_FREEZE_P19_P23.md`

**Controls:** P-10 / QA v1.3; P-21 Blind Reader isolation; P-22 non-reader integration ownership; P-23 provenance

## 1. Authority verification and scope stop

Before these artefacts were constructed:

- local branch was the authorised governance branch and local `HEAD` was `fdecf98c42aa20bd7dcb7fcaad429addc0f795b8`;
- the advertised remote branch HEAD was independently checked and matched that SHA exactly;
- the active freeze names Methodological Constitution v1.6, Minimum V1 Model internal v1.2, base Coding Manual internal v1.2, Economic Reconstruction Addendum v1.6, QA Protocol v1.3, and unique Product Decisions P-01 through P-23;
- the former P-19 technical branch and former mechanisms-first-class branch were treated as historical lineage only and were not used as reader authority;
- the active freeze records 23/23 unique Product Decision IDs, 37/37 governed regression tests passing, zero canonical Batch-1/2 gate violations, unchanged canonical bytes, and unchanged P-19/P-20/P-21/P-22/P-23 substance under the authorised identity correction.

This record prepares controls only. It does not authorise or perform FR, SR, BR, reconciliation, adjudication,
integration, G3, canonicalisation, promotion, publication, or a batch designation.

## 2. Product HQ boundary notes — operator-only, prohibited from reader bases

The following current Product HQ boundaries are preserved here solely as Workstream 12 coordination constraints:

- `E-23`: common NSW BOS Mechanism; `QUALIFIES`; B2.4 `not_applicable`; BCF separate from the Stewardship Payments Fund / Total Fund Deposit.
- `F-119`: bounded 2016 EIB; 19.56%; Tier 2; zero contingent payment in either direction; Payer stops at DC Water; no ratepayer look-through.

This section is record-level adjudication/current-expected-answer material. This file is therefore **prohibited** for
FR, SR and BR before their independent work is complete. None of these boundaries appears in the source-access
manifest or in the permitted BR basis design below.

## 3. Named role slots and separation

No governance artefact supplies actual session or person assignments for this set. The following governed identifiers
reserve the roles without inventing people. Each requires a later clean-session or person assignment and an eligibility
attestation before use.

| Role | Governed identifier | Current assignment state | Eligibility and separation condition |
|---|---|---|---|
| First reader / coder | `FR-E23F119-01` | identifier reserved; session not assigned or started | fresh reader session; no prior encoding, Product record-level boundary, SR/BR output, reconciliation, adjudication, or integration exposure for this set |
| Independent second reader | `SR-E23F119-01` | identifier reserved; session not assigned or started | session separate from FR and all shared context; completes its independent assessment before any FR exposure; receives the identical evidence floor |
| Blind reader for selected sample | `BR-F119-01` | identifier reserved; session not assigned or started | fresh clean session satisfying every P-21 precondition in §5; no project-memory injection; no FR/SR/reconciliation/adjudication/integration/current-answer exposure |
| Integration owner | `IO-E23F119-01` | identifier reserved; session/person not assigned; role inactive | non-reader under P-22; cannot have served as FR, SR, BR or human adjudicator; remains pre-BR-comparison until the new adjudicated encoding is immutably complete |
| Human adjudicator | `HA-E23F119-01` | identifier reserved; person not assigned; role inactive | human person assigned later; used only for material FR/SR disagreements; cannot also occupy FR, SR, BR or integration-owner role for this set |

No person or session may occupy more than one of these five slots. The session preparing this control record has seen
Product HQ's record-level boundary notes and is permanently ineligible for FR, SR or BR; it has not been assigned to
any integration or adjudication role.

## 4. Blind sample selection and full eligibility record

**Selected before coding:** `F-119`, exactly one record from the two-record set.

### Candidate-level governed test

| Mandatory sampling criterion | `E-23` | `F-119` |
|---|---|---|
| In the authorised two-record set | pass | pass |
| Selected before any FR/SR/BR coding | pass | pass |
| No mandatory non-evidence input discloses current disposition | **fail** — the frozen Minimum V1 Model explicitly states the governed disposition | pass — no permitted non-evidence input states a current OSTROM disposition |
| No mandatory non-evidence input discloses Leg count | pass on inspected inputs | pass on inspected inputs |
| No mandatory non-evidence input discloses record verdict/B2 judgement values | **fail** — the frozen Minimum V1 Model explicitly states B2.4 and the governed qualification path outcome | pass — no permitted non-evidence input states B2 values or a record verdict |
| No mandatory non-evidence input discloses current key figures | pass on inspected inputs | pass — current Product HQ key figures are held out; original evidence is read independently as evidence, not supplied as an answer |
| No record-level adjudication is included in the BR basis | fail if the operator-only control record were included; it is prohibited | pass — this control record and all Product HQ correspondence are prohibited |
| No prior OSTROM encoding is included | pass only if legacy/current outputs are held out | pass — legacy record, research return, staging, canonical, and migration outputs are all held out |
| Clean session can be supplied a self-contained single ref with only permitted material | not pursued after mandatory-input failure | pass by the construction design in §5; not yet constructed or delivered |

`E-23` is ineligible under the standing P-21/P-11 test. It is not sampled. `F-119` is the only eligible candidate
under the clean basis defined here and is therefore selected without reference to desired representativeness or coding
outcome.

### F-119 check against every permitted non-evidence input

| Permitted input | Eligibility result before sampling confirmation |
|---|---|
| `governance/01_PRODUCT_BRIEF_v1.3_FINAL.md` | no `F-119` current disposition, Leg count, verdict, key figure, or judgement value |
| `governance/PRODUCT_DECISIONS.md` | names the joined set only; no `F-119` current disposition, Leg count, verdict, key figure, or judgement value |
| `governance/PRODUCT_DECISION_ID_SUPERSESSION_P19_P23.md` | authority/identity metadata only; no `F-119` answer |
| `methodology/02_METHODOLOGICAL_CONSTITUTION_v1.6.md` | general rules only; no `F-119` occurrence or answer |
| `methodology/V1_CODING_MANUAL_ECONOMIC_RECONSTRUCTION_ADDENDUM_v1.6.md` | general rules only; no `F-119` occurrence or answer |
| `database/schema/MINIMUM_V1_MODEL_v1.0.md` | no `F-119` occurrence or answer |
| `database/schema/V1_CODING_MANUAL_v1.0.md` | no `F-119` occurrence or answer |
| `database/migrations/V1_MIGRATION_QA_PROTOCOL.md` | general QA rules only; no `F-119` answer |
| `database/migrations/V1_MIGRATION_PLAN.md` | no `F-119` answer |
| `database/migrations/V1_PRODUCTION_BASELINE_FREEZE_P19_P23.md` | names the joined set and authority boundary only; no `F-119` answer |
| `database/migrations/E23_F119_PRESTART_SOURCE_ACCESS_MANIFEST.md` — F-119 section only | access routes, dates, types, statuses and limitations only; no interpretation or answer |
| original `F-119` sources reached through the four manifest records | permitted evidence to be opened and interpreted independently; not a prior encoding or supplied research conclusion |
| `database/schema/v1_migration_gate.py` | validator only; no `F-119` record content |

The immutable legacy `F-119` entry is **not** a permitted BR input for this run. It carries interpretive lineage and
figures that are unnecessary to locate the registered original sources. Holding it out is stricter than treating it as
permitted lineage and ensures the selected sample satisfies the standing disclosure test. FR and SR remain governed by
their own permitted-input rules; this BR-only holdout does not alter their evidence floor.

## 5. P-21 isolation and self-contained single-ref basis design

The clean BR basis is designed but deliberately **not created or delivered during pre-start**. The current repository
ref contains historical staging, research, canonical and governance material and therefore cannot itself be handed to
BR. At authorised BR launch, Database & Schema must export the exhaustive allowlist below from authority SHA
`fdecf98c42aa20bd7dcb7fcaad429addc0f795b8`, add the committed access-only manifest from this pre-start branch, place
frozen copies of the four original `F-119` sources in the listed evidence paths, and create one new root commit whose
tree contains only those items. The delivery bundle must advertise that one commit/ref and no other ref or prerequisite.

### Exhaustive permitted paths and refs

Nothing not listed here is permitted.

- `governance/01_PRODUCT_BRIEF_v1.3_FINAL.md`
- `governance/PRODUCT_DECISIONS.md`
- `governance/PRODUCT_DECISION_ID_SUPERSESSION_P19_P23.md`
- `methodology/02_METHODOLOGICAL_CONSTITUTION_v1.6.md`
- `methodology/V1_CODING_MANUAL_ECONOMIC_RECONSTRUCTION_ADDENDUM_v1.6.md`
- `database/schema/MINIMUM_V1_MODEL_v1.0.md`
- `database/schema/V1_CODING_MANUAL_v1.0.md`
- `database/schema/v1_migration_gate.py`
- `database/migrations/V1_MIGRATION_QA_PROTOCOL.md`
- `database/migrations/V1_MIGRATION_PLAN.md`
- `database/migrations/V1_PRODUCTION_BASELINE_FREEZE_P19_P23.md`
- `database/migrations/E23_F119_PRESTART_SOURCE_ACCESS_MANIFEST.md` — header/common rules and `F-119` section only in the exported BR copy; the E-23 section is omitted
- `original_sources/F119/DC_Water_Environmental_Impact_Bond_A_First_of_its_Kind_April_2017.pdf` — frozen bytes retrieved from the manifest's EPA PDF route
- `original_sources/F119/DC_Water_272nd_Board_Meeting_2021-02-04.pdf` — frozen bytes retrieved from the manifest's Board-package route
- `original_sources/F119/DC_Water_EIB_Results_Fact_Sheet_2021.pdf` — frozen bytes retrieved from the manifest's fact-sheet route
- `original_sources/F119/ACCESS_PROVENANCE.md` — retrieval timestamp, exact four manifest URLs, redirects, checksums and `found_via`; access facts only, no interpretation
- the four exact `F-119` URLs in the source-access manifest, solely to retry or verify the frozen originals
- the BR's own new output paths after the session begins: `database/staging/e23_f119_br_f119.yaml` and `database/migrations/E23_F119_BR_F119_LOG.md`

The EPA overview webpage is preserved through its exact URL and the provenance record rather than represented as a
fourth local evidence file. If a stable byte-preserving capture is technically available at launch, its exact path and
checksum must be added to the allowlist **before** the single ref is sealed; otherwise the live route remains the
declared limitation. The allowlist may not be amended after BR sees the basis without resealing a new clean ref and
re-running eligibility.

### Exhaustive prohibited list

- this control file, `database/migrations/E23_F119_PRESTART_READER_CONTROLS.md`, because §2 carries current record-level boundaries;
- every Product HQ message, return, adjudication, briefing, transcript, cached conversation or handoff that carries an `E-23` or `F-119` conclusion;
- all project memory and every automatically injected project-memory index;
- all `E-23` source material, legacy material, research, notes, encodings and outputs;
- `database/legacy/nature_funds_register.yaml.md`, including the `F-119` entry;
- `research/NEXT_RESEARCH_COHORT_CANDIDATE_EVALUATIONS_v1.md` and every other Team 03/research return, dossier, audit, recommendation or source-registration queue;
- every FR or SR output, note, log, reasoning, qualification result, judgement value or source-recovery log for this set;
- every reconciliation, disagreement register, human-adjudication packet/outcome, migration reconciliation, integration/K-3 artefact, cross-reader comparison or G3 artefact for this set;
- all prior pilot encodings and selection material, including `database/staging/v1_pilot_reencoded.yaml` and `database/staging/v1_pilot_selection.md`;
- all existing `database/staging/**`, `database/source/**`, `database/audits/**`, and generated/canonical payloads;
- all Batch-3 artefacts and any statement derived from the Batch-3 adjudication gate;
- the former P-19 technical branch, the former mechanisms-first-class branch, and every branch/ref other than the sealed BR basis ref;
- git logs, diffs, status output, reflogs, sibling refs, bundles, archives or worktrees that expose any prohibited path/ref;
- any delivery archive, branch set or filesystem containing both an allowed item and any prohibited item;
- every path, ref, source, prompt, memory item or artefact not expressly listed in the permitted list above.

### No-mixed-ref and clean-session start gate

Before BR starts, the launcher must record all of the following in writing:

1. the delivered tree is a self-contained root commit with no prerequisite commit and only the exhaustive allowlist;
2. a tree audit finds no unlisted path and the delivery bundle advertises exactly one ref;
3. the new BR environment has no repository remotes, sibling refs, prior checkout, shared worktree, chat transcript, or project files outside the delivered tree;
4. project memory is disabled before the first turn, including automatic memory-index injection;
5. `BR-F119-01` confirms before reading that it has seen no FR/SR output, reconciliation, adjudication, integration, current Product HQ boundary, migration reconciliation, prior encoding, or prohibited project memory;
6. the exact authority SHA, basis-ref SHA, manifest byte checksum, source-file checksums and role identifier are recorded;
7. no FR, SR, integration owner, human adjudicator, or this pre-start authoring session is reused as BR;
8. BR is instructed to stop on any exposure rather than attempting to ignore or cure it.

No clean basis, BR handoff prompt, BR output, or BR log has been created in this pre-start task.

## 6. P-22 non-reader integration-owner control

`IO-E23F119-01` is an unoccupied governed role slot. It is eligible only when a later assigned session/person attests
that it did not participate as `FR-E23F119-01`, `SR-E23F119-01`, `BR-F119-01` or `HA-E23F119-01` and has not seen BR
output or comparison material.

Information access is phase-gated:

| Phase | Integration-owner access |
|---|---|
| Pre-read and independent reads | authority, this pre-start control and access status only; no participation in FR/SR/BR and no use of reader context |
| Post-SR, before reconciliation/adjudication completion | no construction; may not select either read as the record of encoding |
| Post-reconciliation + post-accepted-adjudication + pre-BR-comparison | may receive the two immutable reads, reconciliation, accepted human-adjudication outcomes and governing rules; may construct a new adjudicated encoding without new research or silent resolution |
| During K-3 construction | BR output, BR log and any comparison remain prohibited; exposure makes the owner ineligible to construct the sampled record |
| After the adjudicated encoding is complete and immutably committed | BR material may be released only for the separately authorised comparison stage; the committed encoding may not be changed in response to BR |

The slot has not participated as a reader or human adjudicator because no session/person has been assigned and no
reader session exists. Eligibility must be re-attested when the slot is filled; the identifier alone is not evidence
that an eventual assignee is clean.

## 7. Pre-start completion confirmations

- Source-access manifest established for exactly `E-23` and `F-119`; identical FR/SR evidence floor defined.
- Ten named official source routes checked: all ten opened; no paywall; no named primary route missing.
- No missing or inaccessible route has been converted into negative evidence.
- Exactly one BR sample selected before coding: `F-119`.
- FR, SR, BR, integration-owner and human-adjudicator roles are named and separated; actual assignments remain pending.
- No reader session has started and no reader artefact has been opened or created for this set.
- No encoding, staging payload, reconciliation, adjudication, integration, canonicalisation, promotion or publication was performed.
- This set is not called Batch 4; Batch 3 remains `ADJUDICATION GATE / NOT PROMOTED` and was not touched.
