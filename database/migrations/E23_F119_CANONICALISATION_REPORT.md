# E-23/F-119 — Bounded Canonicalisation and Validation Report

```text
STATUS: CANONICALISATION COMPLETE — VALIDATION PASS
CANONICAL SET: canonical-set-e23-f119-2026-09-01-v1
NOT BATCH 4
PRODUCT PUBLICATION: NOT AUTHORISED / NOT PERFORMED
BATCH 3: ADJUDICATION GATE / NOT PROMOTED
```

**Date:** 2026-09-01

**Branch:** `canonical/e23-f119-bounded-2026-09-01`

**Canonicalisation commit:** `4d8c5554e8362f403191e0ed46073a1ae7f36cc8`

**Governance authority:** `fdecf98c42aa20bd7dcb7fcaad429addc0f795b8`

**Operative K-3:** `59ab3429c3188c84786c9b2d7f85310563fcb524`

**G3:** `a253cd53d9f8da2e948454637a28c1c1ae55b8c9`

## 1. Canonical result

Product HQ authorised canonicalisation of exactly E-23 and F-119 as one bounded operational set. The new neutral canonical source is:

`database/source/e23_f119_canonical.yaml`

Its governed set ID is `canonical-set-e23-f119-2026-09-01-v1`. It is explicitly not Batch 4 and does not append to or modify Batch 1, Batch 2 or Batch 3.

Canonical Object IDs remain independently:

- `E-23` — NSW Biodiversity Offsets Scheme;
- `F-119` — 2016 DC Water Environmental Impact Bond.

No governed ID conflict was found and no ID was renumbered.

## 2. Construction and payload identity

The canonical file was constructed only from `database/staging/e23_f119_k3.yaml` at the exact authorised commit. From the `sources:` key through the end of the file, the canonical payload is byte-identical to that operative K-3. Only the top-level staging status/reader wrapper was replaced with the canonical set identity, authority, QA lineage, publication boundary and permanent claim restrictions.

No Blind Reader value was used to modify the payload.

SHA-256:

- canonical source: `1512a51c20b15062931cfdb46d04617c35003b4b75a9cac612cc08563d4ed2d5`;
- operative local staging payload: `8f803af4fabcde60bc8657efac1ce2d3d06247893cfc2d3ec64bf7840fce936f` (different full-file hash because the top-level wrappers intentionally differ).

## 3. Migration gate and regression

```text
gate: database/source/e23_f119_canonical.yaml
objects: 2   rejected/entity-only: 0   entities: 5   legs: 12   evidence pointers: 61
0 violations of implemented validation rules.
```

- governed P-16/P-17/P-19 regression: 37/37 PASS;
- P-19 canonical compatibility: PASS;
- Product Decision uniqueness: PASS — P-01 through P-23 exactly once;
- Product Decision integration: PASS;
- canonicalisation-specific verifier: PASS.

## 4. ID, reference and endpoint integrity

- canonical Object IDs: 2/2 unique;
- canonical Leg IDs: 12/12 unique;
- no new Object, Leg or Entity ID collision against canonical Batch 1/2;
- all identified Entity endpoints resolve to the five-Entity registry;
- every Leg belongs to its recorded Object;
- every qualification-support reference resolves to a governed Leg or `F119-A1`;
- all economic-support and Investor Return references resolve;
- all 61 source pointers resolve to the joined source registry;
- no unexpected/prose-like mapping key, null-fragment corruption or legacy-field leakage is present.

The check is reproducible with:

`python3 database/migrations/verify_e23_f119_canonicalisation.py`

## 5. P-19 and hard-boundary verification

### E-23

PASS:

- `object_class: mechanism`;
- B2 vector `met / met / met / not_applicable`;
- derived `qualifies` under the positive Mechanism path;
- exactly three governed non-duplicative relationships;
- Biodiversity Conservation Fund remains separate from the Biodiversity Stewardship Payments Fund and Total Fund Deposit;
- no unsupported downstream realisation or cross-boundary site/agreement/fund import.

### F-119

PASS:

- bounded `vehicle` Object at the 2016 EIB;
- B2 vector `met / met / met / met`; derived `qualifies`;
- `F119-A1` is the sole B2.3 path and preserves the USD25m designated allocation;
- exactly nine governed relationship types;
- F119-L1/L2 remain `terms`, `conditionality: none`, `return_expectation: market`;
- no `existence` Nature-payment or procurement/self-Payer Leg;
- F119-L10 upstream identity remains `unknown`; support stops at DC Water;
- 19.56%, Tier 2 and USD0 in both directions remain explicit;
- USD3.3m remains one non-additive `guarantee_or_risk_exposure`, not a realised transfer;
- Investor Return uses only bounded `commercial_operating_revenue` support and no specific Nature-payment engine.

## 6. Permanent P-23.6 lineage

The canonical metadata permanently records:

- immutable BR commit `f63057f10d8428c45c15e71d5d4a997b47627b6e`;
- raw comparison `FAIL`;
- governed divergence resolution `PASS`;
- Product HQ process adjudication `95ef415252fc4b6565731cd0fca2c011061a45ff`;
- permanent QA record `database/migrations/E23_F119_P23_6_PRODUCT_HQ_PROCESS_ADJUDICATION.md`.

The verifier confirms that the BR customer/ratepayer endpoint, generalised performance result and `return_expectation: unresolved` did not enter the operative canonical fields. No BR/K-3 convergence claim is made.

## 7. Existing canonical corpus stability

Batch 1/2 are unchanged from the operative K-3 ref and retain their governed hashes:

- Batch 1: `63ba7af2e1616daad1054cff89b2885fbd6443d0cb932638582295ce9c6c75ed`;
- Batch 2: `5b4f9284dc51f11bcb454faa2775528a5fbecc047b351a674fb5ef4c25799922`.

Their validator outputs remain unchanged. The new dataset is a separate canonical source file and is not silently appended to either batch.

## 8. Claim and publication boundary

All permanent claim restrictions from the canonical-readiness package are reproduced in the canonical metadata. In particular, the two-record qualification result may not be extrapolated to the corpus or market; period/chain-boundary amounts may not be added; no ratepayer/customer or Nature-payment-to-investor-return claim is permitted.

This canonicalisation creates governed source records only. It does not authorise a public Mechanism product experience, publication, Batch 4 or any change to Batch 3.

## 9. Remote durability

The dedicated branch is to be pushed to canonical `origin` after this report is committed. The advertised remote HEAD is verified separately after push and returned to Product HQ as durability evidence. No promotion/publication action follows from the push.
