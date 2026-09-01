# Product Decision ID Supersession and Collision Resolution — P-19 through P-23

**Status:** OPERATIVE GOVERNANCE IDENTITY METADATA

**Date:** 2026-09-01

**Authority:** Product HQ decision `BLK-P19-DECISION-ID-COLLISION-001 / PRE-EXISTING P-12–P-14 COLLISIONS`

## 1. Governing identity rule

Where two substantively different Product Decisions shared one ID, the earlier/original decision retains the historical ID and the later decision receives a new unique ID. This correction changes identity and cross-reference metadata only. It does not re-adjudicate or alter either decision's substance.

## 2. Current unique identities

| Current ID | Decision | Former duplicate identity | Treatment |
|---|---|---|---|
| P-12 | Economic Reconstruction operationalisation | P-12 | retained |
| P-13 | Leg-level Nature Relationship classification | P-13 | retained |
| P-14 | Designated-allocation antecedent test | P-14 | retained |
| P-19 | Positive B2.4 Mechanism inapplicability and class/path-specific R1 | P-19 | retained |
| P-20 | Mechanisms as first-class OSTROM records | P-19 on the historical divergent branch | reassigned |
| P-21 | Batch-1 `F-03` blind re-encode stands; prospective Blind Reader isolation requirements | later duplicate P-12 | reassigned |
| P-22 | K-3: the Batch-1 record of encoding is a new adjudicated encoding by a non-reader integration owner | later duplicate P-13 | reassigned |
| P-23 | Post-`F-03` Batch-1 governance and provenance | later duplicate P-14 | reassigned |

The operative Product Decision register is `governance/PRODUCT_DECISIONS.md`. Its canonical order is P-01 through P-20 followed by the corrected later identities P-21, P-22 and P-23.

## 3. Historical artefact interpretation

Immutable historical batch, migration, adjudication and provenance artefacts are not silently rewritten. When one of those artefacts refers to the later duplicate decision, interpret the historical label through this mapping:

- historical later P-12, including Blind Reader isolation and the `F-03` retrospective ruling → current P-21;
- historical later P-13, including K-3 non-reader integration-owner encoding → current P-22;
- historical later P-14, including post-`F-03` governance, source-access rules and Cross-Reader Consistency Review → current P-23;
- historical mechanisms-first-class P-19 on `governance/mechanisms-first-class-records-2026-09-01` → current P-20.

References to Economic Reconstruction operationalisation P-12, Leg-level Nature Relationship P-13, Designated-allocation P-14 and B2.4 Mechanism-inapplicability P-19 retain their original meaning.

This metadata is the governed correction layer needed to interpret preserved historical bytes. It must not be used to alter the substantive content of any decision.

## 4. Operative authority boundary

The integrated remote-durable governance HEAD containing this file, the corrected register and its regenerated baseline is the sole reader authority for the E-23/F-119 process. The predecessor P-19 technical branch and the divergent mechanisms-first-class branch remain immutable historical lineage only; neither is an operative reader authority after integrated-baseline activation.
