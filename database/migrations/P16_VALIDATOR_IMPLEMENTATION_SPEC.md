# P-16 validator implementation specification

**Status:** implementation-ready specification only. `database/schema/v1_migration_gate.py` is unchanged.

**Normative basis:** Constitution v1.5; Economic Reconstruction Addendum v1.4; P-16 / PH-K1 at
`a1df044ec1eb82d3db3035cddd063b8df885ecc9`. P-13 and P-14 remain independent and cumulative.

## 1. Required R12 evaluation order

For every Object with `object_class: vehicle`:

1. Read the four B2 states and the recorded derived qualification as today.
2. Resolve **only** `qualification.b2_3_nature_object_as_such.qualification_support`.
3. Partition the resolved support into:
   - Legs whose own `nature_relationship` is `existence`; and
   - the Object's `designated_allocation`, only if it passes the existing structural, P-14 antecedent and
     P-07/R19/R20 boundary checks.
4. Treat that partition as the complete set of eligible P-16 qualifying paths. Never fall back to B2.2
   support. Never use list order or the first non-empty B2 support list.
5. If B2.4 is not `met`, do not force it to `not_met`; preserve an authored `unresolved` state. Existing
   state/derivation rules continue to apply.
6. If B2.4 is `met`, run the four distinct checks below in order and report every applicable violation rather
   than returning after the first failure.

## 2. Distinct validator failures

Use separate stable rule/error identifiers (names illustrative; exact numbering may follow repository
convention without changing semantics):

| Error | Trigger for a Vehicle with `b2_4: met` | Required message content |
|---|---|---|
| `R12_MISSING_QUALIFYING_PATH` | no eligible B2.3-establishing Leg or valid designated allocation resolves | say that B2.4 cannot be met without a B2.3-establishing path; do not mention B2.2 as fallback |
| `R12_MISSING_VEHICLE_ENTITY` | `vehicle_entity` is null, empty or unresolved | say the strict Vehicle test cannot be skipped when the own entity is missing |
| `R12_ENTITY_MATCH_FAILED` | an entity exists but does not match the Object-side entity on any eligible path | identify the entity and eligible support refs checked |
| `R12_DIRECTIONAL_EVIDENCE_MISSING` | entity/path checks pass but the B2.4 evidence block does not separately evidence receiving, organising or intermediation | say endpoint/party match is insufficient and human-supported directional evidence is required |

The first three are mechanically checkable. Directionality must not be derived from `from_entity` or
`to_entity`. With no new canonical field, the implementation may only check that the existing B2.4
`basis` is non-empty, its `evidence` list is non-empty, and each evidence pointer is structurally valid; the
gate must describe this as **directional evidence present for adjudication**, never as machine proof that the
role is true. A stronger automated semantic check would require an authorised canonical representation and is
outside this change.

## 3. Entity match semantics

- For an eligible Leg, match `vehicle_entity` to the evidenced Object-side endpoint appropriate to the
  adjudicated B2.4 claim. Matching either endpoint establishes party identity only; it never establishes
  directionality.
- Do not accept an operating entity, manager, sponsor, issuer or nearby entity in place of `vehicle_entity`
  unless that same entity is authored as the established `vehicle_entity` under the applicable adjudication.
- Do not silently skip when the entity is null or when eligible paths contain no Legs.
- A B2.2-only relationship is never eligible, even if its endpoint matches perfectly.

## 4. Designated allocations under P-14/P-16

A designated allocation is eligible only when:

1. the allocation resolves from B2.3 `qualification_support`;
2. all existing S7/R19/R20 requirements pass;
3. the P-14 antecedent is represented in existing content: identifiable capital base, defined qualifying
   uses, evidenced assignment/earmark/binding restriction, and traceable capital-to-use boundary; and
4. the B2.4 basis/evidence separately establishes the Vehicle entity through which the allocation is received,
   organised or intermediated.

The allocation remains an attribute, not a Leg. Do not manufacture endpoints or a Payer. Entity match for an
allocation is evaluated from the existing allocation/object evidence and `vehicle_entity`; if the evidence
does not establish that match, emit `R12_ENTITY_MATCH_FAILED` or preserve `unresolved` rather than inventing a
relationship.

## 5. P-13 compatibility

Leg eligibility remains downstream of P-13: an eligible Leg must independently carry
`nature_relationship: existence` and its existing R13 independent-evidence basis. B2.3 does not relabel a
`terms`, `none` or `unclear` Leg. P-16 must not alter Payer consequences. A valid P-14 allocation is the only
non-Leg path.

## 6. Expected Batch-1 outcomes after adjudication

| Record | Expected P-16 validator outcome |
|---|---|
| F-03 D | no R12 error because B2.4 is `unresolved`; B2.3 path remains absent and qualification unresolved |
| F-10 | P-16 pass on F-10-L4/L5; K-2 remains outside R12 and keeps the record parked |
| F-37 | no R12 error because B2.4 is `unresolved`; null entity remains visible |
| F-73 after adjudication | no R12 error because B2.4 is `unresolved`; a regression fixture with old `b2_4: met` must emit missing-entity and, where applicable, missing-directional-evidence errors |
| F-108 | no R12 error because B2.4 is `unresolved`; no qualifying path |
| F-114 | no R12 error because B2.4 is `unresolved`; Object/path remain unresolved |
| F-118 | R12 not applicable; rejected candidate |
| F-121 | P-16 pass on F-121-L1: EN-WWF-FRANCE match plus separate receiving/organising evidence |
| F-128 | P-16 pass on valid F-128-ALLOC-1/F-128-L1 paths: EN-TPUT match plus separate organising/receiving evidence |
| F-134 | no R12 error because B2.4 is `unresolved`; no valid P-14 allocation or qualifying path |

## 7. Required tests

1. Vehicle, B2.4 met, null `vehicle_entity`: fail `R12_MISSING_VEHICLE_ENTITY` (F-73 regression).
2. Vehicle, B2.4 met, empty/unresolvable B2.3 support but valid B2.2 support: fail
   `R12_MISSING_QUALIFYING_PATH`; prove removal of B2.2-first precedence.
3. Vehicle entity matches only a B2.2 Leg: fail entity/path requirements.
4. Vehicle entity does not match any eligible B2.3 Leg: fail `R12_ENTITY_MATCH_FAILED`.
5. Endpoint match with empty B2.4 evidence: fail `R12_DIRECTIONAL_EVIDENCE_MISSING`.
6. Endpoint match with evidence showing party status only: fixture remains a human-adjudication failure; the
   validator must not describe the endpoint as proof of directionality.
7. Multiple B2.3 supports where only a later item matches: pass; list order must not affect result.
8. B2.3 `existence` Leg with independent evidence, entity match and separate directional evidence: pass (F-121).
9. P-13 `terms`, `none` or `unclear` Leg cited by B2.3 without an eligible existence Leg: retain R11 failure
   and also fail missing qualifying path when B2.4 is met.
10. Valid P-14/P-07 allocation with entity linkage and separate directional evidence: pass (F-128).
11. Allocation missing any P-14 antecedent or with unresolved R19 boundary: fail allocation rule and treat it
    as ineligible for R12.
12. Allocation path with no established Vehicle entity: fail missing entity; never create synthetic endpoints.
13. Mechanism candidate: retain the existing Vehicle-only exemption.
14. B2.4 unresolved with null entity or absent path: no R12 failure; preserve unresolved (F-03/F-37/F-73).
15. Derived qualification regression: the adjudicated F-73 vector produces `unresolved`, not `qualifies`.
16. Run all existing gate fixtures unchanged to demonstrate P-13, P-07/R19/R20 and non-R12 behaviour have no
    regression.

## 8. Implementation boundary

Modify the validator and tests in a later authorised change only. Do not change the frozen schema or introduce
a directional-role field in this implementation. If Product HQ later requires semantic machine validation of
receiving/organising/intermediation rather than structural evidence presence, that is a separate model/change-
control decision.
