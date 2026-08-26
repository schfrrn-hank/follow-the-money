# Migration Follow-Ups

```
STATUS: LIVING
```

**Purpose:** items that are real, are not pre-start blockers, and would otherwise be absorbed into whichever task is open when they are noticed. Each is carried explicitly so it neither expands a gated task nor quietly disappears.

**Not for:** methodological questions (they escalate under QA protocol §6), architectural contradictions (Product HQ + Methodology), or evidence gaps (they are `unresolved` on the record, which is the normal case).

| ID | Item | Owner | Blocking | Raised |
|---|---|---|---|---|
| FU-01 | Run the migration gate in CI | Database & Schema | no — explicitly not a Batch-1 blocker (Product HQ, 2026-08-26) | 2026-08-26 |

---

## FU-01 — Migration gate in CI

**State:** `database/schema/v1_migration_gate.py` is a mandatory gate under P-06 and is run manually per batch. It does not run automatically on changes to files under `database/staging/`.

**Why it matters:** QA protocol §8.3 makes bypassing, disabling or partially running the gate a halt condition. Manually run, a bypass is *possible and invisible*; in CI it is *visible*. The control exists either way; CI is what makes the halt condition detectable rather than self-reported.

**Why it is not a blocker:** Batch 1 is ten records run by named readers under a protocol that requires the gate output per batch. The exposure is a discipline failure at scale, which is a Batch-2-and-beyond risk.

**Done when:** every change to a staging file triggers the gate; a non-zero exit fails the check; the run and its exit code are visible in the commit history rather than reported by the person who ran it.
