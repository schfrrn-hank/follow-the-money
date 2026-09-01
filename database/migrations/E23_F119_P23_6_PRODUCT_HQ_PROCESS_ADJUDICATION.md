# E-23/F-119 — Product HQ P-23.6 Process Adjudication

```text
BLOCKER: BLK-F119-P236-BR-DIVERGENCE-001
RAW CROSS-READER COMPARISON: FAIL
GOVERNED DIVERGENCE RESOLUTION: PASS
G3: AUTHORISED
BLIND READER: VALID, IMMUTABLE, NOT RERUN
```

**Date:** 2026-09-01

**Governance authority:** `fdecf98c42aa20bd7dcb7fcaad429addc0f795b8`

**Operative Team 01-corrected K-3:** `59ab3429c3188c84786c9b2d7f85310563fcb524`

**Immutable Blind Reader:** `f63057f10d8428c45c15e71d5d4a997b47627b6e`

**Operative comparison:** `database/migrations/E23_F119_P23_6_TEAM01_CORRECTED_RERUN.md`

## 1. Governing distinction

Product HQ distinguishes cross-reader convergence from successful governed resolution of cross-reader divergence. P-23.6 is satisfied for progression when a valid blind read exposes material differences and the existing governed process resolves them completely, even though the immutable Blind Reader output remains different.

For this joined set:

- raw cross-reader comparison remains `FAIL`;
- governed divergence resolution is `PASS`;
- no retrospective identity or manufactured convergence is asserted.

## 2. Permanent divergence record

| Divergence | Immutable BR | Operative K-3 | Governing resolution | Import rule |
|---|---|---|---|---|
| Revenue-support upstream boundary | `DC Water system customers / ratepayers` | upstream identity `unknown`; support attribution stops at DC Water | Binding Product HQ boundary prohibits customer/ratepayer look-through absent relationship-level evidence. Team 01 confirms K-3 contains no unsupported Payer or cross-boundary import. | **Do not import the BR customer/ratepayer endpoint.** |
| Realised result completeness | as-expected band and USD0 both directions; exact result and tier omitted | 19.56% runoff reduction; Tier 2; USD0 contingent transfer in both directions | Accepted official result facts are preserved in K-3; the BR omission is a factual-completeness error, not contrary evidence. | **Do not remove or generalise 19.56% or Tier 2 to match BR.** |
| Capital-in return expectation | `unresolved` | `market` | Team 01 applies the governed evidence threshold to the documented 3.43% fixed coupon, semiannual mechanics, private placement and five-year mandatory tender. `market` describes evidenced return expectation, not an independent price benchmark. | **Do not import BR `unresolved`.** |

## 3. Corrective lineage

- Team 01 disposition: `database/migrations/E23_F119_QA5_TEAM01_CORRECTIVE_DISPOSITION.md` at `0092a5ed829abbadda1ec6bbf8f17f295d893f29`;
- operative K-3 and renewed comparison: `59ab3429c3188c84786c9b2d7f85310563fcb524`;
- mandatory gate: 2 Objects, 5 Entities, 12 Legs, 61 evidence pointers, 0 violations;
- full governed regression: 37/37 PASS;
- P-19 compatibility and Product Decision integration/uniqueness: PASS;
- canonical Batch 1/2 bytes and validator output: unchanged.

## 4. G3 authority and limits

Product HQ authorises the joined E-23/F-119 set to proceed to G3 using the operative Team 01-corrected K-3 and this complete divergence record. G3 must treat the three BR differences as adjudicated QA findings, not unresolved semantic questions.

Any new material issue discovered at G3 returns to Product HQ. G3 does not authorise canonical promotion or publication. No Batch 4 authority is granted. Batch 3 remains `ADJUDICATION GATE / NOT PROMOTED`.
