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
| FU-03 | No controlled value means *"adjudication pending"* — an open item cannot be represented on a record | Database & Schema | no — but it forces records with open items out of an encoding entirely | 2026-08-27 |
| FU-04 | Add an explicit Cross-Reader Consistency Review responsibility before final promotion / G3 for future calibration batches | Database & Schema | Batch 2 gate-design follow-up; no QA-protocol redesign in Batch 1 | 2026-08-28 |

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


---

## FU-03 — The schema cannot represent an open adjudication item

**State:** B2 condition states are `met` / `not_met` / `unresolved`. `ATTRIBUTION_STATES` offers
`attributable_to_specific_engine`, `attributable_to_multiple_engines_allocation_undisclosed`,
`supported_by_general_vehicle_economics`, `not_applicable` and `unresolved`. **Neither vocabulary has a value
meaning "a human adjudicator has been asked and has not yet answered."**

**Why it matters:** `unresolved` already means something specific and load-bearing — *the evidence does not
establish this* — and on both Batch-1 records where an adjudication is open, `unresolved` is also one of the
two contested answers. Writing it to mean "pending" would therefore decide the very question that is pending,
and would additionally collapse a governance state into an evidence state, which is the distinction P-09 and
P-11 exist to protect.

**Observed consequence, not hypothetical.** Under P-13 §4 an element under an open item is not written, so a
record whose open item sits in one of these fields cannot be written at all. In the Batch-1 adjudicated
encoding this holds `F-10` (K-2) and `F-73` (K-1) out of the file entirely — two of ten records excluded not
because their evidence is thin but because the schema has no way to say "one field is with the adjudicator".
Recorded in `BATCH_01_K3_CONSTRUCTION.md` §5.

**Explicitly not patched in flight.** Adding a state to a frozen controlled vocabulary is a change to frozen
v1.0 under change control, and QA §6 rule 1 forbids resolving it inside the encoding task. The workaround —
holding the record out with the reason and owner recorded — is honest and is what P-13 §4 requires; it is not
a fix.

**Done when:** an open governance item is representable on the record it attaches to, distinguishably from an
evidence gap, without asserting either contested value; the gate accepts it and refuses to derive a verdict
from it; and a record carrying one cannot be promoted. Whether that is a per-field state, a record-level
flag, or something else is a design question for Database & Schema with Methodology consulted, because it
touches what a qualification state means.

**Related:** FU-02 (a coding requirement with no machine backstop) and the R12 gap noted under it. All three
are the same family: the gate's silence is not agreement.

---

## FU-04 — Cross-Reader Consistency Review for future calibration batches

**Authority:** P-14.6.

**Requirement:** before final promotion / G3, future calibration batches require an explicit responsibility
for reviewing reader-specific conventions and cross-record coding drift that per-record reconciliation may not
reveal. Batch 2 is the first implementation follow-up.

**Scope boundary:** this registration does not redesign the QA protocol, change Batch-1 encodings, or authorise
G3. The later implementation must name the responsible role, inputs, recorded output and blocking effect before
Batch 2 begins.

**Done when:** the Batch-2 QA setup assigns the responsibility explicitly and records a reproducible review of
systematic cross-reader conventions and cross-record drift before final promotion / G3.
