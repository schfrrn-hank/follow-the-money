# Batch 2 — G3 YAML serialization correction

**Date:** 2026-08-28

**Branch:** `correction/batch-02-g3-yaml-serialization-2026-08-28`

**Input G3 finding:** `review/batch-02-g3-consistency-2026-08-28` at
`aed7756781e57639fe9dc3c3c7b65169e6354621`

**Scope:** mechanical preservation of eleven already-governed qualification-basis scalar values in
`database/staging/batch_02_adjudicated.yaml`.

## Correction

Single quotes were added around exactly the eleven affected inline-flow `basis` values. This prevents
commas inside the intended sentences from being parsed as mapping separators. No intended sentence was
rewritten. The accidental null-valued mapping keys disappear because their text is now correctly part
of the scalar value.

Affected conditions:

- `F-02#fund`: B2.3
- `F-04#mslf2`: B2.3
- `F-05#gaia`: B2.3
- `F-08#strategy`: B2.1 and B2.3
- `F-09#restore-2021`: B2.3
- `F-09#restore-2023`: B2.3
- `F-11#wcb`: B2.2
- `F-12#amazon-reforestation-fund`: B2.2, B2.3 and B2.4

## Semantic-identity verification

For each condition, the pre-correction parsed `basis` plus its unexpected null-key sentence fragments,
in YAML insertion order and separated by the original commas, was reconstructed and compared with the
post-correction parsed scalar. All eleven comparisons were exact.

The qualification condition states and derived qualification verdicts were compared before and after
the correction for all eleven Objects. They are unchanged.

No Object, rejected/entity-only candidate, Entity, Leg, evidence pointer, lifecycle state, Nature
Relationship, Economic Source, Payer, Investor Return, attribution, designated allocation, B2-A1–B2-A7
outcome or unresolved state was changed.

## Boundary

No new research, adjudication, Methodology, schema, Product Decision, validator-semantic, canonical,
Batch-3 or Website/UX change was performed.

