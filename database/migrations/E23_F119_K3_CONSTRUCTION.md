# E-23/F-119 P-22 K-3 Construction

```text
STATUS: COMPLETE — VALIDATOR CLEAN — NOT CANONICAL
K-3 FILE: database/staging/e23_f119_k3.yaml
BLIND READER: NOT STARTED DURING CONSTRUCTION
```

**Date:** 2026-09-01

**Authority:** `fdecf98c42aa20bd7dcb7fcaad429addc0f795b8`

**Integration owner:** `IO-E23F119-01`

**Governed inputs:** FR `6d8fd354ec5b666017b344327b0506993b4b5c1b`; SR `bc27916fd7797364475932925e026b58e9fcfa68`; reconciliation and Product HQ Option A recorded in `E23_F119_RECONCILIATION.md` and `E23_F119_HUMAN_ADJUDICATION_OUTCOME.md`.

## Construction result

K-3 contains exactly two non-canonical records:

- E-23, the common NSW Biodiversity Offsets Scheme Mechanism, `qualifies`, with B2.4 `not_applicable` under P-19;
- F-119, the bounded 2016 DC Water Environmental Impact Bond Vehicle, `qualifies`.

The integration owner had no Blind Reader material during reconciliation or K-3 construction.

## F-119 adjudication implementation

- `F119-A1`, the P-14 designated allocation, is the sole B2.3 qualifying path.
- The USD25 million investor capital-in Legs remain `terms`, not `existence`.
- Rock Creek Project A remains the financed activity/performance reference and is not a second Object.
- The proposed DC Water self-Payer construction/procurement Leg is absent.
- The contingent return/risk relationships remain `terms` and `not_realised`.
- The realised result is 19.56% runoff reduction, Tier 2, with USD0 outcome payment and USD0 investor risk-share payment.
- USD3.3 million remains a non-additive contingent exposure.
- General repayment support stops at DC Water. The upstream source is unidentified; no utility-customer/ratepayer attribution is made.

## E-23 preservation

- the common NSW BOS Mechanism boundary is unchanged;
- qualification and B2.4 `not_applicable` are unchanged;
- the Biodiversity Conservation Fund remains distinct from the Biodiversity Stewardship Payments Fund and the Total Fund Deposit;
- no site, trade, agreement, fund balance, or project look-through is inferred.

## Validation

Mandatory whole-file gate:

```text
objects: 2
rejected/entity-only: 0
entities: 5
legs: 12
evidence pointers: 61
0 violations of implemented validation rules
```

Governed regression and compatibility checks:

- P-16/P-17/P-19 suite: 37/37 PASS;
- P-19 canonical compatibility: PASS;
- canonical Batch 1/2 byte comparison: unchanged;
- Product Decision integration: PASS;
- Product Decision ID uniqueness: 23/23 PASS.

Validator output is not evidence that judgement rules were followed; the human-adjudicated boundary implementation is recorded separately above.

## State boundary

This is P-22 K-3 only. It is not Batch 4, canonicalisation, promotion, or publication. Batch 3 remains `ADJUDICATION GATE / NOT PROMOTED`. The next permitted step is the P-21-compliant F-119 blind re-encode and comparison, followed by P-23.6 and G3 if no genuine stop condition arises.
