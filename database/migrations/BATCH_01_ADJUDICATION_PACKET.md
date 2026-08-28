# Batch 1 — Human Adjudication Packet

```
FOR: René Schäfer, Human Adjudicator (Batch 1, P-10)
FROM: Database & Schema — reconciliation session
DATE: 2026-08-27
STATUS: PREPARED, NOT EXECUTED. Nothing here has been decided.
```

Two independent reads of the same ten records are complete. They agree more than they disagree, but
where they disagree the disagreement is usually about one thing repeated across several records rather
than several separate things. This packet groups them accordingly: **six decisions cover eight
records.**

**What you are not being asked.** Routine differences, wording, granularity and equivalent citations
have been reconciled and are not here (QA §1 makes that a standing instruction). Two further material
disagreements — on `F-114` and `F-134` — are held back because both records are already parked pending
a Methodology decision that may make the question disappear. Four governance questions go to Product HQ
rather than to you, including one that stops the blind re-encode.

**How to read a decision.** Each states the question, both readings, what each rests on, the rule
involved, the options, and what follows from each. Where a Product HQ decision already appears to bear
on the answer, that is said. Recommendations are the reconciler's view, not a preference you need to
accommodate.

**One thing worth knowing before you start.** Both readers were required to read the frozen model and
Coding Manual, and those documents contain worked examples that state the pilot's answers for seven of
these ten records. The readers complied with the information barrier — neither opened the pilot
encodings — but the manual told them several of the answers anyway. Where that affects a decision
below, it is flagged. It is also why FR/SR agreement in this batch should not be read as confirmation.

---

## DECISION 1 — Is a fund's manager the fund's own entity?

**Records affected:** `F-37` (decides the verdict), `F-134` and `F-73` (same choice, smaller effect).

**Question:** When no source names a legal entity for the financing structure itself, may the manager
or sponsor entity stand in as the Object's own entity — so that a contract signed by the manager counts
as a contract of the Object?

**Why it matters:** It decides whether `F-37` qualifies. It also sets a precedent for every record
where a strategy, sleeve or programme is announced without its own legal entity, which on this evidence
is common. B2.4 asks whether the Object sits on the receiving or organising side of the qualifying
relationship; if the manager can stand in, most such records will reach `met`, and if it cannot, most
will not.

**FR position:** No. `F-37`'s two recovered sources both attribute the Microsoft and Meta carbon
offtakes to "BTG Pactual TIG" — the manager — and neither says that the Latin American Reforestation
Strategy is a party to either agreement. FR left `vehicle_entity` empty and coded B2.4 `unresolved`,
reasoning that coding `met` would infer the contracting party from proximity in a press release.

**SR position:** Yes. SR read "BTG Pactual TIG" as the fund itself, made it the Object's entity, and
coded B2.4 `met` — the fund is the direct counterparty on both offtake legs.

**Evidence supporting FR:** The manager's own release and the Business Wire release of 28 April 2026:
"BTG Pactual TIG has already finalized two landmark nature-based carbon removal credit agreements in
June and September of 2024." No contracting seller entity is named anywhere. The VM0047 credit issuance
is recorded against "the strategy's first carbon project" — which places the strategy in the credit
generation but not in the payment relationship.

**Evidence supporting SR:** The same sentences, read as identifying the fund with its manager, which is
how the trade press and the manager themselves speak about it.

**Canonical rule implicated:** B2.4 and R12 (the Object's own entity must be a party to a
qualification-supporting relationship); CM-21 and CM-75 (do not infer a party, and never infer Payer
Benefit); P-05 and CM-01 (a manager or operating company does not enter the Object population through
its own corporate activity).

**Options:**

**A.** The manager may stand in where the fund is announced without its own entity, and B2.4 is
assessed against the manager. `F-37` qualifies.

**B.** The manager may not stand in. Where no entity is evidenced for the Object, B2.4 stays
`unresolved` until a source names the contracting party. `F-37` stays unresolved.

**C.** The manager may stand in for the *organising* limb of B2.4 but not the *receiving* limb — the
Object is credited with organising a relationship its manager signed, without being credited as the
recipient. `F-37` reaches `met` on a narrower basis, and the distinction is recorded on the record.

**Database & Schema recommendation:** **B**, with C as the fallback if B proves too strict once more
records are seen. The protocol's stated bias is toward refusing to record a claim rather than
completing a field, and A completes exactly the field the pilot's failure mode fills. C is coherent —
FR itself used the organising limb on `F-73` — but it introduces a distinction the frozen documents do
not currently make, which is a change to the model rather than an adjudication, and QA §6 says an
adjudicator who finds themselves creating a rule is escalating.

**Consequences:**
- **A:** `F-37` qualifies; `F-134`'s legs route to the manager entity; more records will reach B2.4
  `met` across the corpus, on press-release attribution.
- **B:** `F-37` stays unresolved; a class of records will sit unresolved until fund documentation is
  recovered, which the source-access manifest suggests is rarely available.
- **C:** requires a versioned change to B2.4's definition before it can be coded; route to Methodology
  rather than deciding here.

---

## DECISION 2 — In a linked instrument, which payment is the Nature payment?

**Records affected:** `F-121` (decides the verdict), `F-10` (decides the economics, not the verdict).

**Question:** When money comes into a structure and money goes out of it, and only one of the two is
tied to a Nature outcome, which relationship carries the Nature Relationship — the money going out to
the Nature activity, or the money coming back to investors?

**Why it matters:** On `F-121` it decides the verdict outright. On `F-10` both readers say *qualifies*
and mean opposite things: in one encoding the World Bank bond pays for carbon removal, in the other it
pays investors a carbon-linked coupon and the money to the developer is somebody else's payment passing
through. Both cannot be shown. It also decides whether the bond has a carbon revenue source at all, and
whether an investor return is attributed to a specific engine — the field the pilot got wrong three
times out of three.

**FR position:** The payment side carries it. On `F-10`: the USD 36m to Mombak is a purchase of a carbon
outcome in substance, with a Payer, and the CRU revenue coming back into the issuer through HSBC is a
revenue relationship of the bond. On `F-121`: the corporate *mécénat* going into the WWF fund is a
payment whose object is forest biodiversity — the contributors receive no product at all.

**SR position:** The investor side, or nowhere. On `F-10`: the CRU-linked variable coupon is the
Nature-linked mechanism; the money to Mombak is a downstream movement of someone else's Nature payment,
with no Payer; there is no revenue leg for the CRU receipt and the coupon's funding source is
unresolved. On `F-121`: the *mécénat* is capital into the fund, not a payment, which leaves the French
conservation covenant (ORE) as the only Nature-linked element — and that route is blocked by a gate rule
(see the Product HQ note below), so the record falls to unresolved.

**Evidence supporting FR:** The World Bank's own transaction case study: USD 36m "expected to be
disbursed to Mombak in 11 scheduled installments, contingent on Mombak meeting agreed milestones";
"IBRD executed a forward flow agreement with HSBC, which in turn contracted with Mombak"; CRU revenues
flow to "IBRD (through HSBC) which will be used to fund the bonds variable coupon". On `F-121`: WWF
France describes the mechanism as payments for ecosystem services compensating forest owners, with a
minimum 70% pass-through, and states directly that "il n'y a pas de retour sur investissement pour les
entreprises qui nous financent."

**Evidence supporting SR:** The same case study, emphasising that CRU generation is "subject to
independent third-party verification" and that the verified quantity is what varies the coupon — the
mechanism the instrument was built around. On `F-121`: the fund's own framing as a EUR 40m raise.

**Canonical rule implicated:** B2.3 (the object of the relationship); CM-52 and R9 (a specific-engine
attribution needs explicit evidence or instrument mechanics — "no other engine evidenced" is not "no
other engine exists"); CM-40 and R15 (deployment class decides whether a Payer may exist); CM-43 (a
grant and earned revenue are never one category).

**Options:**

**A.** The Nature Relationship attaches to the outbound payment for the Nature outcome. `F-10` records
a carbon revenue source, a Payer on the deployment and a specific-engine attribution on the variable
coupon; `F-121` qualifies.

**B.** It attaches to the investor-facing linked payment. `F-10` records no carbon revenue source and
leaves the coupon attribution unresolved; `F-121` falls to unresolved and then waits on the Product HQ
gate question.

**C.** Both relationships carry it where both are evidenced — the outbound payment and the linked
coupon are separate Nature relationships of the same Object, neither collapsed into the other. `F-10`
records both; `F-121` qualifies on the *mécénat* with the ORE covenant recorded alongside.

**Database & Schema recommendation:** **A on `F-121`, and C on `F-10`.** They are different shapes and
one answer does not fit both. `F-121` has a payment with no product against it and a direct quote that
there is no investor return; treating it as capital is hard to sustain. `F-10` genuinely has two
evidenced Nature-linked relationships, and the frozen model already anticipates this — its own F11
worked chain treats the bond principal and a purchaser paying for an outcome as *different chains that
are never summed*, which is C, not A or B. One caution against A's second half: FR's specific-engine
attribution on the variable coupon is precisely the value the pilot's v3 re-audit removed in all three
cases it found, and it deserves its own look rather than riding along with the rest of A.

**Consequences:**
- **A:** the corpus shows the World Bank bond as buying carbon removal; the strongest claim available
  and the one most exposed if the forward-flow mechanics are more complicated than the case study says.
- **B:** the corpus shows almost no Nature payments in this batch, and `F-121` — one of the cleanest
  payment-for-biodiversity structures in it — records as unresolved.
- **C:** most accurate, most work, and it requires the `F-10` record to hold two Nature relationships
  without double-counting the money. F11's boundary rule already covers that.

---

## DECISION 3 — Does this batch name anyone as paying for Nature?

**Records affected:** `F-10`, `F-37`, `F-73`, `F-121`, `F-128`.

**Question:** Where a Leg is eligible to carry a Payer, must the record carry a Payer block with an
honest state — including "unknown" — or may it be left off?

**Why it matters:** "Who pays for Nature" is the product's headline claim. The two encodings support
opposite answers to it across the whole batch, and this is a single methodological difference rather
than five record-level ones.

| | FR | SR |
|---|---|---|
| Legs eligible for a Payer | 23 | 16 |
| carrying a Payer block | **23 (100%)** | **4 (25%)** |
| naming an identified Nature Payer | **6** | **0** |

**FR position:** Every eligible Leg carries a block with a reasoned state. Six name a payer: the
Gabonese Republic, Microsoft, Meta, England's BNG-liable developers, French corporate *mécènes*, and a
class of CRU purchasers. Seven say `unknown` and ten say `not_applicable`, each with a basis.

**SR position:** A Payer block appears only where the model forces one. Across ten records SR names no
Nature Payer at all.

**Evidence supporting FR:** Per-Leg, from the recovered sources, each with a written basis — and CM-71,
which says silence is `unknown` rather than nothing. On `F-128` FR deliberately records
`payer_benefit: unknown` rather than inferring what a developer receives, which is the discipline the
rule asks for.

**Evidence supporting SR:** None recorded — the blocks are absent rather than reasoned to a different
value. On `F-37` and `F-128` the two readers hold the *same Leg from the same sources* and differ only
on whether a Payer appears on it.

**Canonical rule implicated:** CM-70 and R3 (Payer blocks sit on `existence`, `terms` and `unclear`
only); CM-71 (silence is `unknown`); CM-75 (Payer Benefit is never inferred); E2 (the stopping rule).

**Options:**

**A.** A Payer block is required on every eligible Leg, with `unknown` where the source is silent.
FR's encoding stands; the machine gate is extended to enforce presence so this cannot differ silently
again.

**B.** A Payer block is recorded only where a Payer is actually established. SR's encoding stands and
the batch names no Nature Payer.

**Database & Schema recommendation:** **A.** CM-71 already says silence is `unknown`, and an absent
block and an `unknown` block make different public statements: one says nothing was found, the other
says nothing was looked for. The gate gap that let this pass unnoticed is recorded separately for
Database & Schema and is not yours to fix. Note that A is a decision about *recording*, not about
whether the six named payers are correct — the identifications on `F-10` and `F-121` also depend on
DECISION 2, and `F-73`'s on DECISION 4.

**Consequences:**
- **A:** the corpus can answer "who pays" per Leg, including honestly negative answers. Costs a
  judgement on every eligible Leg.
- **B:** faster, and the product cannot say who pays for anything in this batch.

---

## DECISION 4 — Is Gabon's debt conversion a financing structure, or just Gabon?

**Record affected:** `F-73`.

**Question:** Is the USD 500m August 2023 Gabon blue bond a distinct financing structure — an Object —
or is it a sovereign refinancing its own debt, with no separate structure to record?

**Why it matters:** It decides the verdict, and it decides whether the record enters the corpus at all.
P-05 has already removed structures that turned out not to be distinct financing structures; this is
the same test applied to a sovereign, and debt-for-nature conversions are a category, not a one-off.

**FR position:** It is an Object. A specific USD 500m issuance with Bank of America as sole initial
purchaser, structuring agent and bookrunner, whose proceeds repurchased Gabonese Eurobonds and funded a
DFC-insured Blue Loan. The issuing vehicle is not named in any recovered source; FR recorded that as a
gap rather than treating it as fatal, and coded B2.1 `met`. Verdict: qualifies.

**SR position:** Unresolved. The DFC's own release says plainly that "the Government of Gabon is the
borrower/bond issuer" — no SPV is mentioned anywhere, and the legacy record's claim of one is
unconfirmed. Whether a government refinancing its own debt is a financing structure separate from the
state is exactly the question SR could not answer from the evidence. Verdict: unresolved.

**Evidence supporting FR:** The Bank of America release (structure, roles, use of proceeds); TNC
(USD 5m per year for 15 years, an endowment reaching ~USD 88m by 2038); DFC (marine spatial plan, 30%
ocean designation, fisheries commitments, and that the insurance "lowers the cost of debt for Gabon").

**Evidence supporting SR:** The DFC sentence naming Gabon as the issuer. Note that SR did not recover
the Bank of America release, which is where the structuring detail lives — so this is partly a
difference in what each reader could reach, not only in how they read it.

**Canonical rule implicated:** B1 and D2 (what constitutes a distinct financing structure); P-05 (an
entity's own activity does not create an Object); CM-07 (identifiability is separate from
constitution); CM-05 (`not_met` requires positive evidence, not silence).

**Options:**

**A.** A debt conversion with its own arranger, insurer, proceeds application and covenant package is a
financing structure, whether or not an SPV is named. `F-73` qualifies.

**B.** Without an identified issuing structure separate from the sovereign, B2.1 stays `unresolved`
pending transaction documentation. `F-73` stays unresolved.

**Database & Schema recommendation:** **A**, but the reasoning is worth stating because it is close.
CM-07 already separates *identifiable* from *constituted*, and the transaction has everything a
financing structure has except a name for the issuing vehicle. B risks treating an unnamed SPV as
absent, which CM-05 warns against in the other direction. Against A: SR is right that the DFC says
Gabon is the issuer, and if that is literally true then A records a structure that does not exist. What
would settle it is the offering documentation, which neither reader could reach.

**Consequences:**
- **A:** `F-73` qualifies and becomes a precedent for debt-for-nature conversions; the FR record then
  also carries a named Nature Payer (the Gabonese Republic), which interacts with DECISION 3.
- **B:** `F-73` stays unresolved and the whole debt-conversion category likely sits unresolved with it,
  since transaction documentation is rarely public.

---

## DECISION 5 — Whose £25 million is it?

**Record affected:** `F-108`.

**Question:** Is the £25m from West Yorkshire Pension Fund capital committed to the RE(Darwin) fund, or
equity in Rebalance Earth Ltd, the company that manages it?

**Why it matters:** Both readers reach the same verdict here, so the difference is invisible in the
verdict and completely visible in what the record shows. One encoding has a fund with a £25m
cornerstone commitment; the other has a fund with no evidenced relationships at all.

**FR position:** Company equity, therefore not part of this Object. FR recorded **zero Legs** on this
record.

**SR position:** Fund capital. SR recorded a £25m commitment plus two further legs, including a
beneficiary revenue leg for a revenue model SR simultaneously says no named contract evidences.

**Evidence supporting FR:** West Yorkshire Pension Fund's own release of 9 September 2024 describes
WYPF as "a significant minority shareholder" **in Rebalance Earth** — the company. The manager's site
says the fund is "Backed by West Yorkshire Pension Fund with a cornerstone portfolio seeded with £25m",
which does not say the £25m is committed to the fund.

**Evidence supporting SR:** The manager's site wording, read at face value. SR never opened the WYPF
release — it is not in the source manifest and only FR found it — so SR did not have the sentence that
drives FR's reading.

**Canonical rule implicated:** CM-01 and P-05 (an operating company's own capital does not enter the
Object population); CM-51 (absence of a capital-side record is `unresolved`); Product HQ **Decision E**,
which names `F-108` explicitly and says an unevidenced rationale is not preserved because legacy or
pilot material carried it.

**Options:**

**A.** The £25m stays out until a source establishes it is committed to the fund. FR's zero-leg
encoding stands, with the ambiguity recorded as a named unresolved item.

**B.** The £25m is recorded as fund capital at the confidence the operator's own page supports, with
the company-level alternative noted.

**Database & Schema recommendation:** **A** — and Product HQ should confirm whether Decision E already
disposes of this without needing your time, since it names this record and this is the situation it
describes. SR's beneficiary revenue leg has a further problem independent of the £25m: SR rates it
`analyst_interpretation` at `low` confidence while stating elsewhere that no contract evidences it,
which is the pattern the protocol was built to catch.

**Consequences:**
- **A:** the record shows a named fund with an honest empty middle; the corpus does not claim a £25m
  commitment it cannot evidence.
- **B:** the corpus displays £25m against a fund whose own manager's wording is ambiguous, and the
  claim will be quoted.

---

## DECISION 6 — When the published numbers disagree, publish which one?

**Records affected:** `F-03`, `F-121`.

**Question:** Where two figures from the same publisher conflict, or where the only figure available is
a target rather than money raised, does the record show a number or show nothing?

**Why it matters:** Neither record's assessment changes either way — this is purely about what the
product displays. It will recur at every record where a sponsor publishes an ambition.

**FR position:** Show nothing where sources conflict; show only what is realised. On `F-03` FR recorded
no value at all, with both EIB figures in the basis and the reconciliation listed as an open item. On
`F-121` FR recorded EUR 2m actually collected in 2023.

**SR position:** Show the figure and note the conflict. On `F-03` SR recorded EUR 6m with the tension
written into a note. On `F-121` SR recorded EUR 40m — the ten-year fundraising target — as contracted
capital.

**Evidence supporting FR:** On `F-03`, the EIB publishes EUR 6m in a press release and EUR 2,000,000 in
its own project database for the same project. On `F-121`, EUR 2m is what the fund reports collecting;
EUR 40m is what it aims to raise over ten years.

**Evidence supporting SR:** The EUR 6m figure appears in the EIB's own narrative account of the facility
and is the number the outside world has. The EUR 40m target is stated by WWF France as the fund's
objective.

**Canonical rule implicated:** CM-81 (an undisclosed or unresolved amount is `null`, never a stand-in);
CM-79 (projections and expectations carry their own economic type and are never aggregated with
realised or committed amounts); F8.

**Options:**

**A.** Conflicting figures produce `null` with both recorded in the basis; targets are recorded only as
projections, never as committed or contracted capital. FR's approach on both records.

**B.** Record the more authoritative figure with the conflict noted; permit a stated target as a
contracted amount where the sponsor states it.

**Database & Schema recommendation:** **A**, and note that `F-121` is not really a close call: CM-79
already forbids a projection carrying a realised or committed type, and SR's EUR 40m is typed as
contracted capital in. `F-03` is the genuine question, and A costs the product a number it could
otherwise show.

**Consequences:**
- **A:** the product shows fewer numbers and every number it shows is one somebody actually reported as
  having happened. `F-03` displays no facility size.
- **B:** the product shows EUR 6m and EUR 40m, and inherits the job of explaining them when they are
  challenged.

---

## Held back from you deliberately

**Two material disagreements are deferred, not hidden.** `F-114` (does an auction award evidence a
payment relationship?) and `F-134` (does a fund have credit revenue when no borrower is evidenced?) are
real category-listed disagreements. Both records are already parked pending Methodology decisions that
may make the question moot, and QA §1 says a scarce human decision is not spent on a record that cannot
proceed either way. They are in the register in full and return to you if Methodology's answer leaves
them live.

**Four questions go to Product HQ, not to you.** The gate-versus-manual inconsistency behind `F-73` and
`F-121`; the frozen manual's `F-114` interest-rate example, which both independent reads contradict;
whether the frozen model's worked-case tables are binding on new encodings; and one that blocks the
batch —

> **The blind re-encode of `F-118` cannot be run blind.** The frozen model states, in a document the
> blind re-encoder is required to read, that `F-118` is a rejected candidate with zero legs. That is the
> entire answer. Per Product HQ's own instruction this session stopped before starting it. If Batch 1 is
> to have a genuine blind re-encode, it has to be on `F-03`, `F-73` or `F-134` — the three records the
> pilot never touched.

**Nothing above has been decided, and no record has been promoted.** After your six decisions the batch
still needs a blind re-encode and a G3 batch review before anything is promoted.
