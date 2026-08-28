# Batch 1 — Source-Access Manifest

```
STATUS: APPROVED INPUT — v1.2
```

**Version:** v1.2, 2026-08-28 (v1.1, 2026-08-27; v1.0, 2026-08-26)
**Authority:** Product Decisions **P-10** and **P-14.4–P-14.5**; Product HQ pre-start decision, 2026-08-26 (Database & Schema owns creation)
**Scope:** the ten approved Batch-1 records — `F-03`, `F-10`, `F-37`, `F-73`, `F-108`, `F-114`, `F-118`, `F-121`, `F-128`, `F-134`
**Issued to:** FR-1, SR-1 and BR — **the same manifest, unchanged**
**Governed by:** `V1_MIGRATION_QA_PROTOCOL.md` v1.2 → this manifest

---

## 0. What this document is, and what it is not

**It is:** a list of where the evidence for each Batch-1 record is said to live, and how to get to it. Its only purpose is that FR and SR can reach the **same evidentiary universe independently**.

**It is not, and must never become:** source interpretation, proposed coding, qualification judgement, an inferred claim, or any FR conclusion. Nothing in this document says what the evidence *means*. Where a line here describes a source's coverage or a gap in it, that is a statement about **artefact availability**, not about the record's economics, and it does not pre-decide any §3 judgement area.

A manifest that starts telling a reader what they will find is no longer an access document — it is a first reading, and it destroys the independence the manifest exists to protect. Any addition to this file is tested against that sentence.

---

## 1. Rules of use

1. **FR, SR and BR receive this file identically.** No reader receives an annotated, extended or pre-resolved version.
2. **Accessibility here is declared, not verified.** Every status below is what planning recorded from the legacy citation. **No source was opened, retrieved or resolved in preparing this manifest** — deliberately. Retrieval is FR-1 source recovery, it is one of the measured quantities in the Batch-1 Economics Calibration (QA protocol §11), and pre-resolving sources here would both contaminate the second read and falsify that measurement.
3. **A source that cannot be recovered is recorded as unrecoverable**, with what was attempted, and the element follows the existing `unresolved` and parking rules. It is never substituted by inference (Coding Manual; QA protocol §6).
4. **The legacy citations are reproduced verbatim**, including their imprecision. Where a citation names a verification act rather than an artefact, that is shown as it stands rather than tidied into something more locatable than it is.
5. **The legacy register is not a source.** It is the immutable input whose claims are being tested. Neither is this manifest.
6. **Prior pilot encodings are out of bounds.** `database/staging/v1_pilot_reencoded.yaml` and `database/staging/v1_pilot_selection.md` contain earlier encodings of seven Batch-1 records (`F-10`, `F-37`, `F-108`, `F-114`, `F-118`, `F-121`, `F-128`). FR, SR and BR do not open them for any Batch-1 record. They are prior readings, not evidence, and reading one ends the independence of the read that follows it.
7. **This manifest is versioned.** If a Batch-1 source route is corrected during the batch, the correction is committed here so that FR, SR and BR remain on the same access basis, and the change is recorded in §4.
8. **This manifest is a floor, not a ceiling.** It is the minimum evidence set a reader must attempt. Additional relevant evidence may be followed when discovered through a documented evidence trail or legitimate bounded research. The reader records provenance and `found_via` for every additional source and makes it reproducibly available to subsequent readers where technically possible.

---

## 2. Status and route vocabulary

Used only to describe how far a citation gets a reader toward an artefact.

| Status | Meaning |
|---|---|
| `url_named` | the citation contains an address that can be entered directly |
| `url_partial` | the citation contains an address that stops above the article (section or date path, no slug) |
| `domain_named` | only a domain or site is named; the specific page must be located |
| `publisher_named` | publisher and usually a title are named; no address |
| `document_named` | a specific named document (report, note) is identified; no address |
| `compound_citation` | one citation line covers several publishers or an act of verification rather than one artefact |
| `paywall_expected` | subscription trade press or terminal content; access route may require a subscription |
| `secondary_route` | the citation reaches the primary source through an aggregator or newsletter |

Every entry is additionally **`verified: no`** — see rule 1.2. Verification is FR-1's first act on the record, not a precondition of this file.

**Archive route status: `unavailable`.** The previously stated standing `web.archive.org` fallback was not
technically reachable in the observed reader environment and must not be represented as operational. It remains
unavailable unless and until a technically reachable route is demonstrated and versioned here. A retrieval date may
still identify a desired snapshot target; it does not make the route available.

---

## 3. The ten records

### F-03 — Rewilding Europe Capital

| # | Legacy citation (verbatim) | Source type | Access route | Status |
|---|---|---|---|---|
| 1 | `EIB Projektdatenbank FP20150607 (eib.org)` | development-bank project-database entry | EIB public project database, search by project number `FP20150607` | `publisher_named` + project ID |
| 2 | `Rewilding Europe Capital Seite (rewildingeurope.com/rewilding-europe-capital/)` | operator's own website | direct address | `url_named` |

**Access limitations:** source 1 documents the EIB facility; whether it also documents downstream lending is unknown until opened. Source 2 is self-published and changes over time — an archive snapshot is the stable citation, and the legacy retrieval date is 2026-06-10.
**Claim-level limitations recorded in planning:** none recorded beyond the above.

---

### F-10 — World Bank Amazon Reforestation-Linked Outcome Bond

| # | Legacy citation (verbatim) | Source type | Access route | Status |
|---|---|---|---|---|
| 1 | `World Bank Pressemitteilung 20.08.2024 (worldbank.org/en/news/press-release/2024/08/20)` | issuer press release | World Bank news site; date path given, article slug missing | `url_partial` |
| 2 | `World Bank Feature 12.08.2024 (worldbank.org/en/news/feature/2024/08/12)` | issuer feature article | as above | `url_partial` |
| 3 | `Clifford Chance Advisory Note (cliffordchance.com)` | law-firm client briefing | firm insights/publications archive; no title or date given | `domain_named` |

**Access limitations:** no bond documentation (offering circular, pricing supplement, term sheet) is among the cited sources. If transaction-level terms are needed, that is a recovery task with no route named in the legacy record.
**Claim-level limitations recorded in planning:** none recorded.

---

### F-37 — BTG Pactual TIG Reforestation Strategy

| # | Legacy citation (verbatim) | Source type | Access route | Status |
|---|---|---|---|---|
| 1 | `Web-Verifikation 2026-06-10 (Businesswire, timberlandinvestmentgroup.com)` | wire-service release + manager website | two publishers named, no article identified; the line records a verification act, not an artefact | `compound_citation` |
| 2 | `Forest Trends / TNC 'Gaining Ground — State of Private Investment in Nature 2026' (Juni 2026)` | named market report (PDF) | Forest Trends publications library | `document_named` |
| 3 | recorded in the legacy `note`, not in `sources`: `Esben Brandi 'Stop Counting the Nature Finance Gap', Substack 2026-07-10` | newsletter commentary | Substack archive by date | `publisher_named` |

**Access limitations:** citation 1 must be reconstructed before it can be cited at pointer level. Citation 3 is listed here because it is a source reference identified in planning; it sits outside the legacy `sources` field and carries no status from it.
**Claim-level limitations recorded in planning:** the named corporate offtake agreements are not among the cited sources; no contract-level artefact has a route in the legacy record.

---

### F-73 — Gabon Blue Bond (Debt-for-Nature Conversion 2023)

| # | Legacy citation (verbatim) | Source type | Access route | Status |
|---|---|---|---|---|
| 1 | `TNC Newsroom: 'TNC Announces Debt Conversion for Ocean Conservation in Gabon' (nature.org)` | NGO counterparty newsroom | nature.org newsroom, search by title | `publisher_named` |
| 2 | `BofA Pressemitteilung 14.08.2023` | arranger press release | Bank of America newsroom, by date | `publisher_named` |
| 3 | `Bloomberg 15.08.2023` | financial news wire | date only, no title | `publisher_named`, `paywall_expected` |

**Access limitations:** no transaction documentation (SPV structure, bond terms, DFC political-risk-insurance documentation, conservation covenants) is among the cited sources.
**Claim-level limitations recorded in planning:** none recorded.

---

### F-108 — Rebalance Earth (RE Darwin Fund)

| # | Legacy citation (verbatim) | Source type | Access route | Status |
|---|---|---|---|---|
| 1 | `rebalance.earth (abgerufen 2026-07-08)` | operator's own website | domain only; specific page must be located; archive target 2026-07-08 | `domain_named` |
| 2 | `Impact Investor: RE(Darwin), £150M Ziel, Pensionsfonds als Zielinvestoren, Launch-Plan Anfang 2025` | trade press | publisher named; no title, date or address | `publisher_named` |
| 3 | `Water Magazine 2026-03-05: Rebalance Earth investiert in Great Yellow (£1 Mrd. UK-Catchment-Ambition/3 J.)` | sector trade press | publisher and date given; no title or address | `publisher_named` |

**Access limitations:** citation 2 carries no date or title and is the weakest locator in Batch 1 apart from `F-37` citation 1.
**Claim-level limitations recorded in planning:** the legacy entry records that no first close is confirmed in the cited sources, and that the per-catchment contracts it refers to are thinly documented in them. Both are statements about what the cited sources contain, not about the record.

---

### F-114 — ProFloresta+ Amazon Restoration Auction (Petrobras/BNDES)

| # | Legacy citation (verbatim) | Source type | Access route | Status |
|---|---|---|---|---|
| 1 | `carbonherald.com/petrobras-bndes-pick-three-firms-to-supply-5m-amazon-carbon-credits (via Nature Premium #6, 2026-07-03)` | trade press, reached via newsletter | direct address; the newsletter back issue is the secondary route | `url_named`, `secondary_route` |

**Access limitations:** a single cited source, reached through an aggregation. No primary auction documentation from Petrobras or BNDES is among the cited sources, and none has a route in the legacy record. Portuguese-language primary material is likely to be the recovery path.
**Claim-level limitations recorded in planning:** every element of this record rests on one trade-press article unless further sources are recovered.

---

### F-118 — RE.bound Resilience Bond (Program)

*Batch-1 blind re-encode record (QA protocol §5). BR receives this manifest and nothing else from FR or the reconciliation.*

| # | Legacy citation (verbatim) | Source type | Access route | Status |
|---|---|---|---|---|
| 1 | `RefocusPartners RE.bound Program Report 'A Guide for Public-Sector Resilience Bond Sponsorship' (Sept 2017)` | named programme report (PDF) | re:focus partners site; archive route likely, publisher activity status unknown | `document_named` |
| 2 | `RMS Newsroom 2015-12-09: 'The RE.bound Program Develops New Resilience Bond'` | corporate newsroom item | original publisher has since been absorbed into Moody's — an archive snapshot may be the only route; to be confirmed on recovery | `publisher_named` |
| 3 | `Artemis.bm: 'Resilience (catastrophe) bond framework developed by RE:bound'` | ILS trade press | artemis.bm, search by title | `publisher_named` |
| 4 | `Insurance Insider ILS / Trading Risk: 'Resilience bonds: A concept too ambitious or ahead of its time?'` | subscription ILS trade press | publisher archive | `publisher_named`, `paywall_expected` |

**Access limitations:** planning identified no transaction or issuance documentation for this record; the identified artefacts are programme reports and trade-press commentary. This manifest states artefact availability only — what that availability implies is an FR/SR judgement and is not decided here.
**Claim-level limitations recorded in planning:** the cited sources are secondary or programme-level throughout; none is a counterparty document.

---

### F-121 — WWF France, Nature Impact

| # | Legacy citation (verbatim) | Source type | Access route | Status |
|---|---|---|---|---|
| 1 | `wwf.fr/nature-impact ; wwf.fr/natureimpact (abgerufen 2026-07-16)` | operator's own website, two path variants | direct address; archive target 2026-07-16 | `url_named` |
| 2 | `Option Finance: 'WWF lance le fonds Nature Impact'` | French financial trade press | publisher archive, search by title; no date | `publisher_named`, `paywall_expected` |

**Access limitations:** both sources are French-language; the reader must be able to work in French without translation drift at pointer level. The ORE contract instruments named in the legacy entry are not among the cited sources.
**Claim-level limitations recorded in planning:** the legacy entry carries `status: needs_review` — a legacy state, recorded here only because it bears on how much of this record's evidence was ever checked.

---

### F-128 — Columbia Threadneedle Real Estate, Carlshead Farm

| # | Legacy citation (verbatim) | Source type | Access route | Status |
|---|---|---|---|---|
| 1 | `benews.co.uk — 'Columbia Threadneedle Real Estate makes first natural capital investment' (2026-07)` | property trade press | publisher archive, search by title | `publisher_named`, `paywall_expected` |
| 2 | `Carbon Pulse #534126 (2026-07) — Erlösprojektion ~£17 Mio./10 Jahre` | subscription environmental-markets news | article number `#534126` is a precise locator inside the publisher's archive | `publisher_named`, `paywall_expected` |
| 3 | `The Nature Premium #10 (Elena Doms & Chris Winter, LinkedIn Pulse, 2026-07-31) — Sekundäraggregation` | newsletter, self-declared secondary aggregation | LinkedIn Pulse, by author and date | `publisher_named`, `secondary_route` |

**Access limitations:** two of three sources are subscription trade press. If no subscription route exists, this record's evidence base is a secondary aggregation, and that is a source-access outcome to record rather than to work around.
**Claim-level limitations recorded in planning:** the legacy entry records that purchase price, fund share and covenant duration are not published in the cited sources, and that the figure carried in source 2 is described in that source as a projection.

---

### F-134 — Sienna IM, Sienna Biodiversity Private Credit Fund

| # | Legacy citation (verbatim) | Source type | Access route | Status |
|---|---|---|---|---|
| 1 | `European Investment Fund — Pressemitteilung zur 60-Mio.-€-Garantie (eif.org)` | EU institution press release | eif.org press archive; no date or title given | `domain_named` |
| 2 | `Alternative Credit Investor — 'Sienna IM launches European biodiversity private debt impact fund' (2024-12-17)` | trade press | publisher archive, title and date given | `publisher_named`, `paywall_expected` |
| 3 | `New Private Markets — 'Sienna seeks €200m for biodiversity credit fund'` | subscription trade press | publisher archive, title given, no date | `publisher_named`, `paywall_expected` |
| 4 | `Real Asset Insight (2024-12-17); Sienna IM Pressemitteilungen` | trade press + manager press releases | two publishers in one line; manager route is sienna-im.com press section | `compound_citation` |
| 5 | `Carbon Cutter — 'Panorama des fonds biodiversité dans le Private Equity' (via BioInt, 2026-08)` | French-language market overview, reached via an aggregator | publisher archive; BioInt is the secondary route | `publisher_named`, `secondary_route` |

**Access limitations:** citation 4 must be split before either half can be cited at pointer level. Citation 5 is French-language. No fund documentation (LPA, final-close announcement, loan terms) is among the cited sources.
**Claim-level limitations recorded in planning:** the legacy entry records that final-close volume, borrower composition, the design of the `MSA.km²` proxy and the size of the margin adjustment are not published in the cited sources.

---

## 4. Change log

| Date | Change | Commit |
|---|---|---|
| 2026-08-26 | v1.0 issued for Batch 1 | `6cd8592` |
| 2026-08-27 | v1.1 — rule 6 no longer asserts that the mandatory blind re-encode record is among the pilot-encoded seven. The Batch-1 blind re-encode sample was changed to `F-03` under P-11, and the sentence would otherwise have told a blind re-encoder something false about its own record. **No source line, route, status, access limitation or claim-level limitation changed**; the ten records and their 29 source lines are untouched, so the evidentiary universe FR-1 and SR-1 worked from is identical to the one issued to BR. FR-1 and SR-1 read v1.0; the delta is access-neutral. | this commit |
| 2026-08-28 | v1.2 — P-14.4 registers the manifest as a floor, not a ceiling, with provenance / `found_via` and reproducible handover for additional evidence; P-14.5 marks the current archive fallback unavailable. No source interpretation or encoding changed. | this commit |

---

## 5. What this manifest does not resolve

Stated plainly so that no reader mistakes the existence of this file for solved source access:

- **Not one source was opened.** Every status is declared from the legacy citation. The first reader may find that a named artefact does not exist, is not reachable, or does not contain what the citation implies.
- **Several citations name a publisher rather than an artefact.** Locating the artefact is research time, and it is measured (§11 of the QA protocol) rather than assumed away.
- **Subscription access is not established** for the paywalled routes above. Where it does not exist, the record's evidence base is what remains, recorded as such.
- **No route is named for counterparty or transaction documentation** on any Batch-1 record. Where a judgement area needs that level of evidence, the honest outcome may be `unresolved`.

None of this is a reason to delay Batch 1. It is the condition Batch 1 was authorised to measure.
