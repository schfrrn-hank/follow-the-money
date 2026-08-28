# Batch 1 — canonical V1 promotion

**Date:** 2026-08-28

**Status:** Product HQ-approved promotion completed; no new adjudication or research

**Canonical dataset:** `database/source/batch_01_adjudicated.yaml`

**Source staging dataset:** `database/staging/batch_01_adjudicated.yaml`

**Source staging construction commit:** `11479340243b2a49ab0c03e403552e6d40238655`

**G3 governance commit:** `41d4b917258d74d81bd1c04ab94599745dc3d1a6`

**Product HQ authority:** `PH-G3 — Batch-1 Promotion APPROVED`, received 2026-08-28

## Promotion boundary

This promotion is a lifecycle state transition from approved staging data to the canonical V1 data
layer. It performs no additional research or adjudication, resolves no empirical unknown, and changes
no Methodology, schema, validator rule or substantive record content.

The canonical payload is substantively identical to the approved staging payload. The only differences
are the following promotion-state metadata:

- the first comment identifies the file as the canonical V1 adjudicated encoding;
- the status comment records canonical promotion after Product HQ accepted G3 PASS;
- `batch.information_state` records the post-G3 canonical state; and
- `batch.promotion_status` records canonical V1 status, the approval date and G3 PASS.

All Objects, rejected candidates, Entities, Legs, evidence pointers, qualification states, unresolved
states, amounts, quantities, lifecycle states and derived representations are byte-for-byte unchanged
within their YAML nodes. In particular, the F-118 rejected-candidate disposition, F-03 A/B/C/D
provenance separation, P-13 Leg-level semantics, P-16 Vehicle logic and P-17 return-attribution
semantics are unchanged.

## Required verification

The promoted canonical dataset must pass the approved V1 migration gate with zero violations and the
consolidated governed validator suite with all 16 P-16 and all 11 P-17 tests passing. A comparison that
normalises only the four promotion-state metadata differences listed above must show substantive
identity with the source staging dataset.

No n=10 Economic Reconstruction Product Test is authorised or begun by this promotion.
