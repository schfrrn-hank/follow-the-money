# Legacy database inputs

This directory preserves pre-canonical datasets as immutable migration inputs and history.

- Import only an exact source file approved for migration.
- Preserve imported file contents byte for byte. Do not normalize, re-encode, clean up, or migrate files in place.
- Perform migration work through reviewed staging and migration processes.
- Store approved canonical migrated YAML in `database/source/`.
- Generate product-facing datasets reproducibly in `database/generated/` from canonical data.

Legacy is evidence of where the database came from. Canonical is what the project currently stands behind. Generated is what the product consumes.

## Approved legacy inputs

| File | Records | Approved by | Profile |
|---|---|---|---|
| `nature_funds_register.yaml.md` | 134 (`F-01`…`F-136`; `F-19` deleted, `F-64` moved to the enabler register) | V1 migration scope | `database/audits/v1_legacy_profile.md`, `database/audits/v1_legacy_field_disposition.md` |
| `enabler_markets_register.yaml.md` | 23 (`E-01`…`E-23`) | **P-08** (2026-08-26) | `database/audits/v1_enabler_register_import.md` |

Both are immutable and non-governing: their fields carry no canonical weight and are preserved as lineage only. Import of the enabler register is **candidacy, not qualification** — a record enters the Object population only where canonical B1/B2 are satisfied on evidence (Coding Manual CM-03b, CM-03c).

**There is no machine join between the two files.** `enabler_ref` in the funds register cites a register ID in 2 of 134 records; the remaining values are free text. Any relationship between a structure and a regime is a human evidence judgement made per record.
