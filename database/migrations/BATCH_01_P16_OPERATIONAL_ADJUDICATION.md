# Batch 1 — P-16 / PH-K1 operational adjudication

**Status:** authoritative Batch-1 operational adjudication; G3 not run; no promotion

**Authority:** Methodological Constitution v1.5; Economic Reconstruction Coding Manual Addendum v1.4;
P-16 — Strict R12 / B2.4 Vehicle test; methodology integration commit
`a1df044ec1eb82d3db3035cddd063b8df885ecc9`.

**Evidence boundary:** existing Batch-1 evidence and artefacts only. No source was reopened and no new research
was performed. PRE-BR F-03 state A and independent BR state B are immutable. Historical C was not reconstructed.

## 1. Operational rule registered

For a Vehicle, `b2_4: met` requires both of the following on the relationship or valid designated-allocation
path that establishes B2.3:

1. the Vehicle's established `vehicle_entity` matches the evidenced Object-side entity in that path; and
2. separate evidence establishes that the Object receives, organises or intermediates that path.

The requirements are cumulative. Entity identification, endpoint status, B2.3, a `qualification_support`
reference, or directional participation alone cannot substitute for either requirement. A relationship that
supports B2.2 but does not establish B2.3 is outside the R12 test. `b2_4: met` with `vehicle_entity: null` is
not a coherent final Vehicle state. P-13 remains an independent Leg-level test. A designated allocation must
first be valid under P-14 and the existing P-07 boundary requirements.

## 2. All ten records

| Record | Classification | P-16 result and one-line reason |
|---|---|---|
| F-03 | unresolved / parked | Entity is established, but B2.3 identifies no qualifying relationship or valid allocation path; B2.4 remains unresolved in new state D. |
| F-10 | unresolved / parked | P-16 itself remains met on B2.3 paths F-10-L4/L5 with IBRD match plus separately evidenced organising/receiving role; the record remains held out solely on K-2. |
| F-37 | unchanged | Current unresolved B2.4 is P-16-correct: `vehicle_entity` is unestablished and the offtakes name the manager, while endpoint status would not prove the Object's directional role. |
| F-73 | changed | Previous `met` relied on structure-level organising language while `vehicle_entity` was null; under P-16 B2.4 and derived qualification become unresolved. |
| F-108 | unresolved / parked | B2.2 and B2.3 are already unresolved, so no B2.3-establishing path exists on which P-16 can operate. |
| F-114 | unresolved / parked | Object identity and the payment/contract relationship remain unresolved and the second read is incomplete; there is no qualifying path for P-16. |
| F-118 | unchanged | Rejected candidate, not a Vehicle Object; R12/B2.4 does not apply. |
| F-121 | unchanged | F-121-L1 establishes B2.3, matches EN-WWF-FRANCE, and separately evidences WWF France receiving contributions and organising onward allocation. |
| F-128 | unchanged | The valid designated-allocation path and F-128-L1 match EN-TPUT, with separate evidence that the Trust holds/organises the allocation and receives prospective unit revenue. |
| F-134 | unresolved / parked | P-14 does not convert the thematic mandate into a valid allocation; B2.3 has no qualifying path and `vehicle_entity` remains unestablished. |

## 3. Material before → after

### F-73

| Element | Before (FR-1 / pre-P-16 open K-1 state) | After P-16 |
|---|---|---|
| `vehicle_entity` | `null` | `null` — existing evidence does not establish the Object's own entity |
| B2.3 path | F-73-L3 (`nature_relationship: existence`) | unchanged |
| entity match | not evaluated because the validator skipped null | unresolved / not established |
| directional participation | structure-level organising assertion using F-73-L3 and B2.2-only F-73-L5 | unresolved; Gabon is the source endpoint on F-73-L3, and party/source status is not separate proof that the Object receives, organises or intermediates that path |
| `b2_4_receiving_side.state` | `met` | `unresolved` |
| B2.4 support | `[F-73-L3, F-73-L5]` | `[]`; F-73-L5 cannot support R12 because it does not establish B2.3 |
| derived qualification | `qualifies` | `unresolved` (`met / met / met / unresolved`) |

This closes K-1 operationally without deciding K-2. It does not infer that Gabon is the Vehicle's own entity.

## 4. F-03 provenance state D

State D is created at `database/staging/batch_01_f03_post_review_canonical_d.yaml`. It is derived from immutable
A, the post-review governance record, the authoritative v1.5/v1.4/P-16 basis and existing Batch-1 evidence.
B is identified as provenance but is not merged into D. C is not reconstructed. D records explicitly that:

- F-03's entity is established;
- no B2.3-establishing relationship or valid designated allocation is established;
- the EIB capital-in relationship is only B2.2 support and cannot supply R12;
- entity match and directional participation therefore cannot be completed; and
- B2.4 and the derived qualification remain `unresolved`.

D is a post-review canonical adjudication state in staging. It is not promoted and has not passed G3.

## 5. Model feasibility

No record demonstrates an implementation impossibility in the existing V1 model. The existing fields can
represent the result: `vehicle_entity`, B2.3/B2.4 states, `qualification_support`, Leg endpoints,
`nature_relationship`, `basis`, evidence pointers and `designated_allocation`. Directional participation is a
judgement evidenced in the existing B2.4 basis/evidence block; no new canonical field is authorised. The
validator can enforce structural preconditions and path/entity consistency, but cannot infer directionality
from endpoints or prose.

## 6. Operational encoding disposition

F-73's authoritative P-16 result is the before/after adjudication above. The pre-existing partial combined
encoding is not silently rewritten into a complete ten-record batch: it remains a historical partial K-3
construction and still holds F-73 out. Validator implementation and the later clean construction of the full
intended Batch-1 encoding must consume this adjudication. F-03 is represented separately as provenance state D
to protect A/B immutability.

## 7. Scope confirmations

- no new research;
- no modification of F-03 A or B and no reconstruction of C;
- no Methodology, frozen-schema or validator-code modification;
- no K-2 decision; and
- no G3 run or promotion.
