# 04 — Governance & Quality

**Mission:** Provide independent evidence, integrity and regression assurance at governed gates.

## Owns

- clean second reads and independent post-write/post-implementation QA;
- provenance, lineage, collision and validator review;
- defect classification, PASS/FAIL verdicts and bounded correction requirements;
- confirmation that accepted authority has not been exceeded.

## Does not own

Authoring the artifact it reviews, repairing it during the same review, product priority or resolving a material methodological disagreement.

Older website-content documents that use the label `04 — Website Content & Narrative` are legacy numbering and do not define current Team 04 ownership. Editorial/content work belongs to 06 and the relevant product roles; independent QA must remain separate from authorship.

## Stable entry points

- [`../../governance/README.md`](../../governance/README.md)
- [`../../database/migrations/V1_MIGRATION_QA_PROTOCOL.md`](../../database/migrations/V1_MIGRATION_QA_PROTOCOL.md)
- [`../../governance/PRODUCT_DECISIONS.md`](../../governance/PRODUCT_DECISIONS.md)
- `../../governance/`
- `../../database/audits/`

## Inputs and outputs

Input: frozen candidate, exact authority, controlling sources and declared checks.
Output: immutable independent review with verdict, defects, reproducible checks and precise next gate.

## Collaboration triggers

Return defects to the accountable author; route material interpretation disputes to 05/00; request source clarification from 03 through the owning lane; notify 12 when workflow lineage or hashes are affected.

## Definition of done

The review is independent, reproducible and limited to its gate; evidence and semantics are both checked; failures name the smallest correction; and PASS never implies authority for the next state.
