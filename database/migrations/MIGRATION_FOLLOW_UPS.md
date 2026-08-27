# Migration Follow-Ups

```
STATUS: LIVING
```

**Purpose:** items that are real, are not pre-start blockers, and would otherwise be absorbed into whichever task is open when they are noticed. Each is carried explicitly so it neither expands a gated task nor quietly disappears.

**Not for:** methodological questions (they escalate under QA protocol §6), architectural contradictions (Product HQ + Methodology), or evidence gaps (they are `unresolved` on the record, which is the normal case).

| ID | Item | Owner | Blocking | Raised |
|---|---|---|---|---|
| FU-01 | Run the migration gate in CI | Database & Schema | no — explicitly not a Batch-1 blocker (Product HQ, 2026-08-26) | 2026-08-26 |
| FU-02 | Enforce Payer-block **presence** on payer-eligible relationships | Database & Schema | no — recorded for later follow-up by Product HQ, 2026-08-27 (P-11 §1) | 2026-08-27 |

---

## FU-01 — Migration gate in CI

**State:** `database/schema/v1_migration_gate.py` is a mandatory gate under P-06 and is run manually per batch. It does not run automatically on changes to files under `database/staging/`.

**Why it matters:** QA protocol §8.3 makes bypassing, disabling or partially running the gate a halt condition. Manually run, a bypass is *possible and invisible*; in CI it is *visible*. The control exists either way; CI is what makes the halt condition detectable rather than self-reported.

**Why it is not a blocker:** Batch 1 is ten records run by named readers under a protocol that requires the gate output per batch. The exposure is a discipline failure at scale, which is a Batch-2-and-beyond risk.

**Done when:** every change to a staging file triggers the gate; a non-zero exit fails the check; the run and its exit code are visible in the commit history rather than reported by the person who ran it.

---

## FU-02 — The gate does not enforce Payer-block presence

**State:** `v1_migration_gate.py` enforces Payer-block *absence* rules only — R3 checks that a `none` relationship
carries no block and that a `terms` relationship has `payer_state: not_applicable`. **Nothing enforces that a
payer-eligible relationship carries a Payer block at all.**

**Why it matters:** P-11 §1 distinction 6 makes an explicit Payer state mandatory on every payer-eligible
relationship, precisely so that an absent block cannot ambiguously mean either "unknown" or "not investigated".
"Who pays for Nature" is a headline product claim, and it is currently a coding requirement with no machine backstop.
In Batch 1 the gap was not hypothetical: twelve payer-eligible Legs in a G1-clean staging file carried no block, and
the two independent reads supported opposite public answers to "who pays" across the batch without a single gate
violation between them.

**Related:** FU-01 — a rule that exists but is not run automatically and a rule that is not implemented fail in the
same direction. Recorded under CM-97 by the Batch-1 reconciliation (`CMG-2`) as a Coding Manual / gate gap.

**Explicitly not patched in flight.** Product HQ recorded it for later Database & Schema follow-up (2026-08-27) rather
than expanding the adjudication task, and QA §6 rule 1 forbids a reader resolving an escalation in flight.

**Done when:** the gate reports a violation where a relationship is eligible to carry a Payer under CM-70/R3 and no
Payer block is present; the permitted states (identified, class-identified, unknown/unresolved, not-applicable) are
each accepted with a basis; and the check is exercised by a fixture that would have failed on the Batch-1 case above.

**A second enforcement gap of the same shape, recorded here so it is not lost:** R12 requires the Object's own entity
to be a party to a qualification-supporting relationship, and the gate does not fire where `vehicle_entity` is absent
— so `b2_4: met` can be recorded on an Object with no established entity. Whether that is closed by a gate rule
depends on the answer to K-1 in `BATCH_01_ADJUDICATION_OUTCOME.md` §7, so it is noted rather than opened as its own
follow-up.
