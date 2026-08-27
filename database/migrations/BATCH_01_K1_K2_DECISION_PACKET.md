# Batch 1 — decision packet: K-1 (`F-73` B2.4) and K-2 (`F-10` investor-return attribution)

**For:** Product HQ, as Batch-1 Human Adjudicator.
**Prepared by:** Database & Schema — integration owner, 2026-08-27. **Neither question is decided here.**
**Why it exists:** both are gate G3-3 items. Each blocks its record from leaving G2, and each blocks that
record from entering the Batch-1 adjudicated encoding, because the frozen schema has no value meaning
"adjudication pending" (FU-03).

Both packs follow the register's convention: both readings, the evidence each rests on, the governing rules,
why the rules do not yield a unique answer, the options, and the consequence of each. The reading not adopted
is preserved either way — a decision that leaves no trace of the alternative is not adjudication (QA §1).

---

# K-1 — `F-73` B2.4 under the A-1 × A-4 interaction

## A. The exact question

**When the Object is an identifiable financing structure that is not a separate legal entity, and the
sovereign issuer is the only entity the evidence names, is that issuer "the Object's own entity" for R12?**

This is a question about the **scope of two decisions Product HQ has already issued**, not a reopening of
either. A-4 settled that the structure may be the Object and that Gabon may remain the issuer. A-1 settled
that a *manager* is not substituted for the entity of a structure, and that where the entity cannot be
established the entity relationship is preserved as unresolved. Gabon is an issuer, not a manager. Whether
A-1's rule reaches it is what is open.

## B. FR-1's encoding

`vehicle_entity: null`, `operating_entity: null`, `object_class: vehicle`.
`b2_4: met`, on the **organising** limb, supported by `[F-73-L3, F-73-L5]`:

> "The Object sits on the organising side of the qualifying relationship. The conservation payments and the
> marine protection covenants exist because of, and as conditions of, this refinancing … Note for the second
> reader: the machine check R12 does not exercise on this record, because the issuing entity is not named in
> any recovered source and `vehicle_entity` is therefore null. The condition is assessed here on the
> organising limb of B2.4, not on the receiving limb."

Derived verdict on FR-1's file: **qualifies** (`met / met / met / met`).

## C. SR-1's encoding

`vehicle_entity: EN-GABON-GOVT`, `object_class: unresolved`, `b2_1: unresolved`.
`b2_4: unresolved`:

> "Cannot be positively assessed while `b2_1` … is unresolved — if the qualifying structure is an SPV this
> session did not confirm, the Object's own entity relative to that SPV cannot be tested; **if the qualifying
> structure is the sovereign refinancing itself, the Government of Gabon is directly a covenant party, which
> would support `b2_4`**, but that is contingent on resolving `b2_1` first."

Derived verdict on SR-1's file: **unresolved**.

**Note the shape of SR-1's position.** SR-1 held B2.4 unresolved *because* B2.1 was unresolved, and stated
expressly that if the structure itself is the Object, Gabon is a covenant party and B2.4 would be supported.
A-4 has since settled B2.1 in exactly that direction. SR-1's own conditional therefore points toward reading
(ii) below — while SR-1's *recorded value* is `unresolved`. Both facts are put in front of the adjudicator;
neither is weighed here.

## D. Reconciliation finding

`MD-4` (adjudicated as A-4) records the B2.1 dispute. `MD-1` (adjudicated as A-1) lists `F-73` among its
records and notes that "on `F-73` … FR-1 records that R12 does not exercise because `vehicle_entity` is null
and assesses B2.4 on the organising limb instead". The reconciliation also records that this was **partly a
source-access difference**: SR-1 did not recover the Bank of America release where the structuring detail
lives (Decision D).

## E. Accepted adjudications that bear on it

- **A-4 (OPTION A)** — `b2_1` **met**, `object_class: vehicle`; the structure is the Object; Gabon may remain
  the issuer; an unidentified separate vehicle/SPV remains unresolved under CM-07.
- **A-1 (OPTION B)** — a manager is not substituted for the entity of a structure; where the vehicle/entity
  cannot be established the entity relationship is preserved as **unresolved**.
- **A-3 (OPTION A)** — Payer states on `F-73` are recorded per FR-1; the Gabonese Republic stands as a named
  Nature Payer. A-3 governs who *pays*, not whose *entity* the Object has.
- **MD-CM09 / P-11 §2** — moot here: FR-1 carries the Nature payment as a `revenue_in` / `existence` Leg, so
  R11 is satisfied on the adopted reading and never engages.

`b2_1`, `b2_2` and `b2_3` are settled under either reading: **met / met / met**. Only B2.4 is open.

## F. Evidence relevant to the disagreement

- DFC press release (both readers): "the Government of Gabon is the borrower/bond issuer"; the political risk
  insurance "enabled a $500 million debt conversion for Gabon which is expected to generate $163 million in
  dedicated marine conservation funding over the next 15 years". Cited by FR-1 at `explicit` /
  `explicit_fact` / `high`.
- TNC newsroom (both readers): USD 5m/year for 15 years; endowment to ~USD 88m by 2038.
- Bank of America newsroom release (**FR-1 only**): sole initial purchaser, structuring agent and bookrunner;
  proceeds used to repurchase Gabonese Eurobonds and fund a DFC-insured Blue Loan.
- **No recovered source names an issuing SPV.** The legacy record's "Sovereign Blue Bond über SPV" claim is
  unconfirmed and is recorded as an unresolved item under CM-07.

## G. Governing rules

- **R12** (frozen model): "`b2_4` met requires the Object's own entity to be a party to a
  qualification-supporting relationship (Vehicles only; Mechanism candidates are exempt by construction)."
- **B2.4** admits a **receiving or organising** side — the gate's own rule summary states both limbs; R12's
  model text names only "a party to".
- **P-11 §1 distinction 1**: financial object ≠ legal entity; do not require the two to coincide, and do not
  invent a vehicle because a structure exists.
- **P-11 §1 distinction 2**: manager ≠ fund; where the entity cannot be established, preserve it as
  unresolved.
- **CM-07**: an unnamed entity is a recorded gap, not a defeat of identifiability.
- **R1**: the verdict is derived; `qualifies` requires all four conditions `met`.

## H. Why the existing rules do not yield a unique answer

Three reasons, and each is independent of the others.

1. **A-1's rule is stated in manager terms; Gabon is not a manager.** Read at its stated scope, A-1 does not
   reach an issuer. Read at the level of its principle — do not attribute a structure's entity relationship
   to a different legal person the evidence merely places nearby — it does.
2. **B2.4 has two limbs and R12 machine-checks only one.** FR-1 assessed the organising limb; R12's
   implementation tests only whether `vehicle_entity` appears on a supporting Leg, and it does not fire at all
   where `vehicle_entity` is null. So FR-1's `met` is gate-clean without R12 ever being applied to it. That
   is an enforcement gap of the same shape as FU-02, recorded in `MIGRATION_FOLLOW_UPS.md` and dependent on
   this decision.
3. **The adjudication packet's own consequence line said "F-73 qualifies", but it was written holding FR-1's
   `b2_4: met` constant, before A-1 was decided.** It therefore cannot be read as having settled the
   interaction.

## I. Option A — reading (i): entity unresolved

`vehicle_entity` stays null; **`b2_4: unresolved`**; B2 vector `met / met / met / unresolved`; derived verdict
**unresolved**. Basis: A-1's "preserve the entity relationship as unresolved" plus A-4's "an unidentified
vehicle/SPV remains unresolved". R12 is treated as requiring an established entity, so an unestablished one
cannot satisfy it on either limb.

## J. Option B — reading (ii): Gabon is the Object's own entity

`vehicle_entity: EN-GABON` (the entity the evidence names as issuer and covenant party); **`b2_4: met`**; B2
vector `met / met / met / met`; derived verdict **qualifies**. Basis: A-4's "Gabon may remain the issuer" plus
A-1's scope being limited to manager substitution. R12 is satisfied on the receiving/organising side by an
entity that is actually named in the evidence, so the machine check exercises rather than being skipped.

## K. Option C — reading (iii): the status quo encoding, made explicit

**`b2_4: met` on the organising limb with `vehicle_entity` null** — which is what FR-1's file actually
contains, and it is neither Option A nor Option B. It holds that B2.4's organising limb is satisfied by the
*structure*, independently of whether the structure has an established entity.

**This option should be chosen deliberately or not at all.** It endorses a `b2_4: met` on an Object with no
established entity, which is a statement about what qualification requires rather than about this record, and
it depends on R12 continuing not to fire where `vehicle_entity` is absent. If Product HQ takes it, the
question of whether R12 should require an established entity is a **qualification-semantics question for
Methodology**, and FU-02's second enforcement gap must be opened as its own follow-up rather than left noted.

## L. Consequences

| | Option A (i) | Option B (ii) | Option C (iii) |
|---|---|---|---|
| **`F-73`** | verdict unresolved; entity gap visible | verdict **qualifies**; Gabon recorded as the Object's entity | verdict **qualifies**; entity stays null |
| **G2** | leaves G2 | leaves G2 | leaves G2 |
| **Batch-1 adjudicated encoding** | `F-73` becomes encodable and enters the file | same | same |
| **BR / G3** | no effect on the `F-03` comparison; `F-73` joins G3's cross-record set | same, plus a consistency check against `F-37`, where A-1 kept the entity unestablished | same, plus a consistency check against `F-37` and an open R12 enforcement question |
| **Future records** | the strictest rule: no established entity, no B2.4 | issuers are distinguished from managers as a general rule — a rule that will recur on every sovereign and every single-issuer structure | B2.4's organising limb becomes available without an entity, which is the broadest of the three and the one most likely to move counts |

**Under all three options `F-73` leaves G2**, because all three settle B2.4. The difference is the verdict and
the rule that travels to the next record.

## M. Recommendation

**This is properly Product HQ's**, as a scope clarification of A-1 and A-4 — interpreting the reach of
decisions Product HQ itself issued is not a Methodology act, and options A and B both follow from existing
Product semantics without creating a new qualification rule.

**One exception, stated so it is not walked into:** Option C is *not* in that category. It decides what
B2.4's organising limb requires in the absence of an established entity, which is qualification semantics and
belongs to **Methodology** under the model's change-control clause 2. If Product HQ is drawn to Option C, the
correct move is to route it rather than adopt it.

No recommendation is made between A and B. Both follow from the issued decisions, the evidence is the same on
both, and the choice is a rule choice about issuers and managers that will govern records this batch has not
seen.

---

# K-2 — `F-10` investor-return attribution on the variable coupon

## A. The exact question

**Does the CRU revenue engine *support* the CRU-linked variable coupon for attribution purposes, or is the
coupon an IBRD general obligation that is merely *indexed* to CRU delivery?**

Equivalently, in the terms the recent framing uses: a Nature-linked payment exists, and an investor return
exists — does it follow that the Nature-linked payment *supports* the investor return? Under the methodology
actually in force it does not follow automatically; see §D.

## B. Competing encodings

Both readers agree on the **fixed** coupon: `supported_by_general_vehicle_economics` /
`instrument_mechanics`. Only the variable coupon is in dispute.

| | FR-1 | SR-1 |
|---|---|---|
| form | `outcome_linked_payment` | `coupon` |
| `attribution.state` | **`attributable_to_specific_engine`** | **`unresolved`** |
| `link_basis` | `instrument_mechanics` | `not_established` |
| `engines` | `[carbon_payment]` | — |
| confidence | medium | — |

FR-1's basis: "The instrument's own mechanics establish the link and admit no alternative source: the issuer's
case study states that CRU revenues flow to 'IBRD (through HSBC) which will be used to fund the bonds variable
coupon', and that 'if Mombak underperforms in CRU production, investors will earn a lower than expected (or
no) CRU-linked coupon'. This is the instrument-mechanics limb of CM-52 and R9, not the forbidden inference
from 'no other engine evidenced'. It establishes the source of the variable coupon only; it establishes
nothing about magnitude, and F7.7 forbids constructing one."

SR-1's basis: "The CRU-linked coupon's ultimate funding source (IBRD margin vs. another mechanism) is not
established in recovered evidence."

## C. Evidence

- World Bank transaction case study (**both readers**): USD 36m "expected to be disbursed to Mombak in 11
  scheduled installments, contingent on Mombak meeting agreed milestones"; "IBRD executed a forward flow
  agreement with HSBC"; CRU revenues flow to "IBRD (through HSBC) which will be used to fund the bonds
  variable coupon"; underperformance yields "a lower than expected (or no) CRU-linked coupon".
- The bond is **100% principal-protected** and the fixed coupon is an unconditional IBRD obligation payable
  from IBRD's general resources — recorded by FR-1 itself on the fixed-coupon entry.
- **No CRU-linked coupon payment has occurred.** Both readers record the CRU receipts as beginning July 2028.
  Every element of the dispute is prospective.
- **The offering circular / pricing supplement was recovered by neither reader.** SR-1 records it as an
  unresolved item and the source-access manifest carries the same access limitation. This is the document that
  would state the coupon formula and the funding mechanics.

## D. Governing rules, as actually in force at the date of this run

- **R9**: `attributable_to_specific_engine` requires `link_basis` of `explicit_evidence` **or**
  `instrument_mechanics`. FR-1's route is admitted by the rule, not excluded by it.
- **CM-52**: "'No other engine evidenced' is not 'no other engine exists.' Where only one source is observed
  and exclusivity or linkage is not established, use `supported_by_general_vehicle_economics` or
  `unresolved`." *v3 re-audit: all three v2 specific-engine attributions were downgraded. None survives.*
- **P-11 §1 distinction 4**: the Nature-related payment relationship and the investor-facing coupon are
  separate economic relationships; neither is substituted for the other merely because the two are linked in
  one instrument.
- **P-11 §1 distinction 5** and **A-2 OPTION C**: both relationships are modelled separately. Already applied
  — this is not what is open.
- **CM-39**: the forbidden inferences about return are the most natural inferences available.

**Explicitly not relied on:** the "Economic Reconstruction Methodology patch" referred to in the tasking is
**not present in this repository or the project vault** and has not completed any version-integration process
that this session can verify. It is therefore not in force and is not used. The principle it expresses is,
however, already carried in force by P-11 §1 distinction 4 together with CM-52, which is the basis used above.

## E. Why the rules do not yield a unique answer — and the finding that changes the routing

The rule-level ambiguity is real: R9 admits `instrument_mechanics` as a link basis, and CM-52 directs a
downgrade where linkage is not established. Whether a *contractual indexation* to an engine, with no payment
yet made and a AAA general obligor standing behind the instrument, is "linkage established by instrument
mechanics" or "not established" is exactly the space between those two rules.

**But there is a prior problem, and Product HQ should see it before deciding anything.**

> **`V1_CODING_MANUAL_v1.0.md` CM-53 states, verbatim:
> "`F-10`: fixed coupon `supported_by_general_vehicle_economics`; variable coupon `unresolved`."**

The frozen Coding Manual — a **mandatory input for FR, SR and BR alike** — already assigns the contested
value, and assigns it SR-1's value. Two consequences follow and neither is a matter of reading preference:

1. **If the frozen worked cases are normative (K-7 answer: normative), K-2 is already decided** by CM-53,
   FR-1's `attributable_to_specific_engine` is a departure from a frozen rule that no gate rule catches, and
   what Product HQ owes is a confirmation, not an adjudication.
2. **If they are descriptive of the pilot (K-7 answer: descriptive), CM-53's line is a prior pilot encoding
   value published inside a document every reader must read** — the same defect class that withdrew the
   original blind re-encode sample. It then has no normative force, but it also means the two reads were not
   independent of it: SR-1's recorded value matches the frozen text exactly.

**K-2 is therefore sequenced behind K-7.** Deciding K-2 first would silently decide K-7 in one direction or
the other.

This is not confined to `F-10`. Eight of the ten Batch-1 records are named in the frozen model or manual, and
for several the frozen text states judgement values outright — `F-128`'s object merge, P-07 allocation
boundary and Payer class; `F-121`'s `payment_object`, `payer_benefit` and deployment class; `F-108`'s R2b
correction and downgraded attribution. Only `F-03` and `F-73` are named in neither. The full finding is
recorded in `BATCH_01_K3_CONSTRUCTION.md` §6 and carried to G3.

## F. Available attribution states

From the frozen vocabulary, in full, so the choice is made against the real option set:

| State | Applies here? |
|---|---|
| `attributable_to_specific_engine` | FR-1's value. Requires `explicit_evidence` or `instrument_mechanics` (R9) |
| `attributable_to_multiple_engines_allocation_undisclosed` | not argued by either reader; the instrument names one engine |
| `supported_by_general_vehicle_economics` | **not proposed by either reader**, and it is the state CM-52 names first for an unestablished linkage. Arguably the closest description of a 100%-principal-protected IBRD obligation whose coupon is indexed to an engine |
| `not_applicable` | no |
| `unresolved` | SR-1's value, and the value CM-53 states |

There is **no value meaning "pending adjudication"**, which is why `F-10` cannot be written into the Batch-1
adjudicated encoding until this is decided (FU-03).

## G. Consequences

| | `attributable_to_specific_engine` | `unresolved` | `supported_by_general_vehicle_economics` |
|---|---|---|---|
| **`F-10`** | the corpus states that a specific Nature engine funds an investor return | the link is recorded as unestablished; the relationship is still modelled | the return is supported by the vehicle's economics generally; the CRU indexation is recorded without a funding claim |
| **G2** | `F-10` leaves G2 under any of the three | same | same |
| **Batch-1 encoding** | `F-10` becomes encodable and enters the file | same | same |
| **Public claim** | the strongest claim in the batch, on the field CM-52 records as the pilot's worst failure | no claim; the evidence state is visible | a claim about the vehicle, not about an engine |
| **BR / G3** | none on the `F-03` comparison. G3 must then explain why this batch produced a specific-engine attribution where the pilot's re-audit downgraded all three | none | none |
| **Future records** | every indexed instrument becomes a candidate specific-engine attribution | the conservative default holds | a middle state becomes the routine answer for indexed instruments |

## H. Recommendation, and its limits

**No Product-level decision on K-2 should be taken before K-7.** That is the recommendation, and it follows
from existing Product semantics rather than from any new methodological judgement: a decision taken while
CM-53's status is unsettled decides CM-53's status as a side effect.

**Two things Product HQ can do now, neither of which is the K-2 decision:**

1. **Decide K-7** — are the frozen model's and manual's worked cases normative for new encodings or
   descriptive of the pilot? It is already an open Product HQ item, it now blocks K-2, and it bears on `F-37`
   and `F-114` as well.
2. **Authorise one targeted source recovery** — the `F-10` offering circular / pricing supplement, which
   neither reader recovered and which the manifest already flags as an access limitation. It is the document
   that would settle whether the coupon is funded by the CRU stream or indexed to it, and settling K-2 on
   evidence is better than settling it on the balance between two rules. No source research was performed in
   this run; this is a recommendation, not an action.

**If Product HQ nevertheless decides K-2 now**, the reading that follows from the rules in force, taken
together, is **`unresolved` / `not_established`**: CM-52 directs the conservative value where linkage is not
established, no payment has occurred, the funding document was never recovered, and the pilot's v3 re-audit
downgraded every specific-engine attribution it examined. That is stated as what the current rule set points
to — not as agreement with SR-1, whose recorded value may itself be an echo of CM-53 rather than an
independent reading.

---

## Recording

Both decisions, when taken, are recorded in `governance/PRODUCT_DECISIONS.md` as rules and applied at record
level in `database/migrations/` — the split P-11's scope note requires. The losing reading is recorded on the
record in both cases. Neither decision is applied to any reader output: `batch_01_fr1.yaml` and
`batch_01_sr1.yaml` are not edited retroactively.
