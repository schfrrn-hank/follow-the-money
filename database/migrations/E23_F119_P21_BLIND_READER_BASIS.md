# F-119 P-21 Blind-Reader Basis Seal

```text
STATUS: SEALED AND DELIVERED
SAMPLE: F-119 ONLY
E-23: BLIND-INELIGIBLE — NOT INCLUDED
```

**Date:** 2026-09-01

**Governance authority:** `fdecf98c42aa20bd7dcb7fcaad429addc0f795b8`

**K-3 frozen before delivery:** `debfa97a3a303decf0c5fe24fb938a047df71cff`

**Isolated root commit:** `b6c560e484791ae5c8f72e139c0924e2d3c74b70`

**Isolated branch:** `blind/f119-p21-basis-2026-09-01`

**Blind Reader:** `BR-F119-01` in a no-history session

## Isolation result

The BR basis is a new local Git repository with one root commit and no connection to the operational repository. Its sealed tree contains exactly the 16 permitted files specified by the pre-start control:

- 11 governance, methodology, model, manual, QA, plan, baseline, and validator files copied byte-identically from the integrated authority state;
- one F-119-only access-neutral manifest export;
- three frozen official PDF sources; and
- one access-provenance record.

It contains no E-23 material, legacy F-119 record, research return, FR/SR file, reconciliation, Product HQ adjudication, K-3 file, canonical record, batch artefact, or prior encoding. The Blind Reader was instructed to inspect no other path, repository, ref, or conversation.

## Frozen evidence copies

| File | Bytes | SHA-256 |
|---|---:|---|
| `DC_Water_Environmental_Impact_Bond_A_First_of_its_Kind_April_2017.pdf` | 212651 | `603afd4eff1a13bccef6d327972e78c07607c01467510459839b7c0c98bd72c2` |
| `DC_Water_272nd_Board_Meeting_2021-02-04.pdf` | 7014564 | `b2a60d5b10821ced653d203fe970b52651946c4ea6cf215505765aba9f192050` |
| `DC_Water_EIB_Results_Fact_Sheet_2021.pdf` | 203142 | `b70e549cbef39114f8b6ea7cb246400d1fa8dcc307c95f4d24be9e7183ee5431` |

All four official access routes returned HTTP 200 at seal time; the three PDF effective URLs were unchanged. The mutable EPA overview remains a declared live route rather than a local byte-stable capture.

Post-seal technical inspection with `pdfinfo` succeeded for all three frozen files. They are readable, unencrypted PDF documents of 5, 115 and 4 pages respectively, with no suspect-file flag reported. `qpdf` was not installed in the operating environment; its absence was recorded and was not represented as a successful check.

## Information barrier

The integration owner completed and committed K-3 before launching the Blind Reader and had seen no BR material. The Blind Reader received no prior output or expected result. Comparison may begin only after the Blind Reader has independently committed its output.

This seal is process/provenance evidence only. It does not authorise or perform canonicalisation, promotion, publication, or Batch 4. Batch 3 remains `ADJUDICATION GATE / NOT PROMOTED`.
