# Legacy database inputs

This directory preserves pre-canonical datasets as immutable migration inputs and history.

- Import only an exact source file approved for migration.
- Preserve imported file contents byte for byte. Do not normalize, re-encode, clean up, or migrate files in place.
- Perform migration work through reviewed staging and migration processes.
- Store approved canonical migrated YAML in `database/source/`.
- Generate product-facing datasets reproducibly in `database/generated/` from canonical data.

Legacy is evidence of where the database came from. Canonical is what the project currently stands behind. Generated is what the product consumes.
