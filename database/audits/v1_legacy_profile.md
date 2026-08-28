# Legacy Corpus Profile — `nature_funds_register.yaml.md`

**Artefact type:** mechanical corpus profile
**Status:** DESCRIPTIVE — NON-CANONICAL
**Input:** `database/legacy/nature_funds_register.yaml.md` (register version `1.21`, front-matter `updated: 2026-08-14`)
**Produced:** 2026-08-25, branch `data/v1-minimum-model`
**Method:** the single fenced `yaml` block (source lines 40–3331) parsed with PyYAML; all other content in the file (front matter, `## Zweck`, `## Schema`, `## Erste Befunde`, `## Workflow-Hook`, `## Changelog`) read but not parsed as data.

## Reading rules for this document

1. This is a **mechanical** report. Legacy values are reproduced verbatim, including German, mixed-language and free-text values. No value has been normalised, translated, corrected or reinterpreted.
2. Frequencies are **corpus frequencies in an open research corpus**. Under Constitution F1/F7.1 they are not prevalence estimates for Nature Finance and must not be read as market shares. They describe what this register contains and how it was maintained.
3. Where a legacy label happens to resemble a constitutional concept (`anchor` and Binding Instrument, `payer_obligation` and Payer, `flow` and Leg), no equivalence is asserted here. Disposition is Part K.
4. Counts below were produced by script; the denominator is always 134 unless stated.

---

## 1. Record count and identifier space

| Measure | Value |
|---|---|
| Records in the `funds:` list | **134** |
| Distinct `id` values | 134 (no duplicates) |
| Distinct `name` values | 134 (no duplicate names) |
| Identifier range | `F-01` … `F-136` |
| Identifiers absent from the range | `F-19`, `F-64` |

Both absences are documented as YAML comments inside the data block, i.e. the identifier space is deliberately sparse rather than corrupt:

- line 405 — `# F-19 GELÖSCHT (v0.2): Global Carbon Credit Corp — kein belegbares Vehikel mit Nature-Bezug auffindbar.`
- line 1578 — `# F-64 (Ökopunkte/Eingriffsregelung) am 2026-06-15 ausgegliedert → enabler_markets_register.yaml.md E-03.`

**Referential integrity.** 62 of 134 records reference other `F-` identifiers in free text (`note`, `mismatch`). Scanning every field of every record for `F-\d+` tokens produces **zero dangling references** at this snapshot: every referenced identifier resolves to a record present in the file. (`F-19` and `F-64` appear only inside the two comments above and in the changelog, not as live cross-references.)

Identifiers are assigned in intake order, not in any classification order.

---

## 2. Field inventory and completeness

22 distinct field names occur. 20 of them occur on every record.

| Field | Present | Completeness | Value shape |
|---|---:|---:|---|
| `id` | 134 | 100.0 % | controlled pattern `F-nn` |
| `name` | 134 | 100.0 % | free text |
| `type` | 134 | 100.0 % | free text (129 distinct values) |
| `size` | 134 | 100.0 % | free text containing amounts |
| `geo` | 134 | 100.0 % | free text (114 distinct values) |
| `instrument` | 134 | 100.0 % | free text |
| `flow` | 134 | 100.0 % | free text |
| `payer_obligation` | 134 | 100.0 % | free text |
| `quadrant` | 134 | 100.0 % | pseudo-controlled (5 observed values) |
| `anchor` | 134 | 100.0 % | pseudo-controlled (6 observed values) |
| `capital` | 134 | 100.0 % | pseudo-controlled (7 observed values) |
| `mismatch` | 134 | 100.0 % | pseudo-controlled prefix + free-text justification |
| `confidence` | 134 | 100.0 % | pseudo-controlled (3 observed values) |
| `status` | 134 | 100.0 % | pseudo-controlled (2 observed values) |
| `scope` | 134 | 100.0 % | pseudo-controlled (3 observed values) |
| `market_role` | 134 | 100.0 % | pseudo-controlled (4 observed values, one free text) |
| `nature_thesis` | 134 | 100.0 % | pseudo-controlled (5 observed values) |
| `enabler_ref` | 134 | 100.0 % | free text (44 distinct values) |
| `sources` | 134 | 100.0 % | list of free-text strings |
| `updated` | 134 | 100.0 % | ISO date |
| `note` | 107 | 79.9 % | free text |
| `board_a` | 2 | 1.5 % | boolean, undocumented in the file's `## Schema` table |

**Formal completeness is 100 % for 20 fields.** This is a property of the writing convention, not of the evidence: every record carries a value in every mandatory field even where the underlying evidence is absent, and the absence is then expressed inside the free text (see §5 and §11).

Free-text field length (characters, min / median / max):

| Field | min | median | max |
|---|---:|---:|---:|
| `flow` | 3 | 69 | 252 |
| `payer_obligation` | 3 | 63 | 337 |
| `size` | 3 | 119 | 369 |
| `instrument` | 14 | 115 | 530 |
| `mismatch` | 2 | 102 | 392 |
| `note` (n=107) | 41 | 281 | 2287 |

---

## 3. `quadrant`

Documented in the file's `## Schema` as `underwritable / revenue_case / charge / protect / unclear`.

| Value | Count |
|---|---:|
| `revenue_case` | 91 |
| `protect` | 19 |
| `unclear` | 12 |
| `underwritable` | 11 |
| `protection` | 1 |

Observations, mechanical:

- `charge` is documented in the schema table and occurs **0 times**. `F-44` records the reason in `note`: `Retag charge→underwritable 2026-06-25 (Matrix-Konsistenz)`.
- `protection` (1×, `F-121`, source line 2939) is not a documented value; `protect` (19×) is. Two spellings of what appears to be one value.

---

## 4. `anchor`

Documented as `contract / mandate / standard / sovereign / voluntary / none`.

| Value | Count |
|---|---:|
| `contract` | 64 |
| `voluntary` | 30 |
| `none` | 12 |
| `mandate` | 12 |
| `sovereign` | 12 |
| `standard` | 4 |

All observed values are within the documented vocabulary. `quadrant` × `anchor` co-occurrence:

| quadrant | anchor | n |
|---|---|---:|
| revenue_case | contract | 61 |
| revenue_case | voluntary | 21 |
| revenue_case | standard | 4 |
| revenue_case | none | 4 |
| revenue_case | sovereign | 1 |
| protect | sovereign | 11 |
| protect | voluntary | 3 |
| protect | none | 3 |
| protect | contract | 1 |
| protect | mandate | 1 |
| protection | contract | 1 |
| underwritable | mandate | 11 |
| unclear | voluntary | 6 |
| unclear | none | 5 |
| unclear | contract | 1 |

`underwritable` is perfectly collinear with `anchor: mandate` (11/11 and 11/12). This is a property of the retagging rule recorded in `F-44`, not an independent observation.

---

## 5. `status`, `confidence`, `scope`

`status` — documented as `verified / needs_review / stub`:

| Value | Count |
|---|---:|
| `verified` | 116 |
| `needs_review` | 18 |
| `stub` | **0** |

`stub` is documented, carries an explicit hygiene rule in the file (`Einträge mit status: stub werden nicht zitiert und nicht gemappt, bis verifiziert`), and is never used. The concept survives instead as an uppercase token inside free text: `STUB` appears in the `note` of 5 records — `F-08`, `F-62`, `F-95`, `F-96`, `F-125` — of which 4 carry `status: needs_review` or `verified` rather than a stub state.

`confidence`:

| Value | Count |
|---|---:|
| `high` | 65 |
| `medium` | 55 |
| `low` | 14 |

`confidence` × `status`:

| confidence | status | n |
|---|---|---:|
| high | verified | 65 |
| medium | verified | 41 |
| medium | needs_review | 14 |
| low | verified | **10** |
| low | needs_review | 4 |

10 records are simultaneously `confidence: low` and `status: verified`. The two fields are therefore not two readings of one scale.

`scope`:

| Value | Count |
|---|---:|
| `core` | 114 |
| `adjacent` | 16 |
| `out` | 4 |

`scope` × `status`: core/verified 100, core/needs_review 14, adjacent/verified 12, adjacent/needs_review 4, out/verified 4.

---

## 6. `capital`

Documented as `institutional / blended / philanthropic / corporate / public / retail`.

| Value | Count |
|---|---:|
| `institutional` | 54 |
| `blended` | 54 |
| `corporate` | 13 |
| `philanthropic` | 6 |
| `public` | 4 |
| `retail` | 2 |
| `n/a` | 1 |

`n/a` (1×) is outside the documented vocabulary. The field is single-valued by construction: `blended` (54) is a container value that stands in for a combination whose components are not separately recorded anywhere in the schema.

`quadrant` × `capital`, in full:

| quadrant | capital | n |
|---|---|---:|
| revenue_case | blended | 44 |
| revenue_case | institutional | 35 |
| revenue_case | corporate | 10 |
| revenue_case | philanthropic | 1 |
| revenue_case | public | 1 |
| protect | blended | 7 |
| protect | institutional | 5 |
| protect | philanthropic | 3 |
| protect | public | 3 |
| protect | corporate | 1 |
| protection | philanthropic | 1 |
| underwritable | institutional | 8 |
| underwritable | blended | 2 |
| underwritable | corporate | 1 |
| unclear | institutional | 6 |
| unclear | retail | 2 |
| unclear | blended | 1 |
| unclear | corporate | 1 |
| unclear | philanthropic | 1 |
| unclear | n/a | 1 |

---

## 7. `market_role` and `nature_thesis`

`market_role`:

| Value | Count |
|---|---:|
| `fund` | 81 |
| `instrument` | 29 |
| `operator` | 23 |
| `enabler/operator (Plattform/Infrastruktur + proposed asset class)` | 1 |

The fourth value (`F-122`) is a free-text escape from the vocabulary. `market_role` is not defined in the file's `## Schema` table at all; it is a lived convention.

`market_role` × `quadrant`:

| market_role | quadrant | n |
|---|---|---:|
| fund | revenue_case | 67 |
| fund | unclear | 6 |
| fund | underwritable | 5 |
| fund | protect | 2 |
| fund | protection | 1 |
| instrument | protect | 15 |
| instrument | revenue_case | 10 |
| instrument | unclear | 3 |
| instrument | underwritable | 1 |
| operator | revenue_case | 14 |
| operator | underwritable | 5 |
| operator | protect | 2 |
| operator | unclear | 2 |
| enabler/operator (free text) | unclear | 1 |

`nature_thesis` — also absent from the `## Schema` table:

| Value | Count |
|---|---:|
| `bio_onground` | 42 |
| `mixed` | 29 |
| `carbon_removal` | 29 |
| `timber_agri_yield` | 26 |
| `label_screen` | 8 |

`nature_thesis` × `quadrant`: `timber_agri_yield` occurs only inside `revenue_case` (26/26). `label_screen` occurs only in `revenue_case` (3) and `unclear` (5). `bio_onground` is the only value spread across four quadrants (protect 14, revenue_case 15, underwritable 10, unclear 2, protection 1).

---

## 8. `mismatch`

Structure: a controlled-looking prefix, an em dash, then free-text justification. Prefix distribution:

| Prefix as parsed | Count | Note |
|---|---:|---|
| `watch` | 66 | |
| `no` | 49 | quoted string |
| `yes` | 8 | |
| `false` (boolean) | 7 | unquoted `mismatch: no` → YAML boolean `false` |
| `n/a` | 4 | outside the documented vocabulary |

Source lines with unquoted `mismatch: no`: 124, 176, 537, 747, 798, 846, 918. In a YAML 1.1 parser these become boolean `false`, not the string `"no"`. Lines 607 and 676 carry unquoted `n/a`. This is a serialisation defect in the legacy file, reported here and **not** repaired: the legacy input is immutable.

Median justification length 102 characters, max 392. The justification text is where the record's actual economic reasoning lives; the prefix alone carries almost none of it.

---

## 9. `enabler_ref`

Free text. 44 distinct values across 134 records.

| Value (verbatim) | Count |
|---|---:|
| `none` | 43 |
| `VCM` | 29 |
| `sovereign` | 11 |
| `VCM (RSCF-Seed-Capital)` | 5 |
| `US Wetland/Conservation Banking (CWA §404 / ESA)` | 4 |
| `UK BNG` | 2 |
| `contract (beneficiary agreements) + USFS cost-share` | 2 |
| `E-02` | 2 |
| 36 further values | 1 each |

The 36 singletons include, verbatim: `standard (RSPO/Supply-Chain)`, `contract (World Bank)`, `none (GEF)`, `UK BNG (nah)`, `VCM (Carbon) + Biodiversity-Credit-Schema (La Esperanza)`, `standard (zero-deforestation)`, `standard`, `standard (UNCCD/LDN)`, `none (voluntary)`, `VCM (offtake)`, `contract`, `UK BNG + VCM`, `Colombian Compensatory Conservation Framework`, `AU Nature Repair Act 2023 / NSW BOS`, `none (Trust Fund)`, `sovereign + philanthropic`, `UK Nutrient Neutrality (Habitats Regs) + BNG`, `VBM (voluntary)`, `VCM + UK BNG (Teil)`, `none (corporate patronage)`, `RSCF-Seed-Capital`, `WEF-10-Priority-Tool (NAC, 'not yet deployed'); NCAP/SEEA-EA Accounting`, `VCM (ICVCM CCP)`, `Biodiversity-Credit-Schema (zu spezifizieren)`, `VCM (offtake) + FSC Verified Impact (Biodiversity)`, `ACCU (Australian carbon compliance/voluntary)`, `standard (ICMA)`, `standard (ICMA Blue Bond)`, `UK Woodland Carbon Code + Defra Landscape Recovery`, `sovereign (Petrobras offtake + BNDES finance)`, `contract (FRB beneficiary agreements) + California IBank Climate Catalyst`, `ORE (Obligation Réelle Environnementale, Loi Biodiversité 2016)`, `eigener Standard-in-Entstehung (NCA/NAPA rulebook); IAS 38`, `GCF Board Approval; Deutsche Bank Accredited-Entity-Status`, `SFDR (promoting sustainable, Art. 8-artig); EU-Taxonomy-aligned; FSC/PEFC-Zertifizierung; TNFD Early Adopter`, `VCM + Compliance-Carbon-Märkte`.

Mechanical observations:

- Only **2 of 134** records reference the sibling enabler register by key (`E-02`, on `F-128` and `F-130`). The remaining 89 non-`none` values are free-text labels.
- The field mixes at least four different kinds of referent: a market (`VCM`, `UK BNG`), a legal regime (`Environment Act`-derived, `CWA §404 / ESA`, `ORE`), a standard (`ICMA`, `RSPO`, `FSC`, `SFDR`), and a specific counterparty contract (`contract (World Bank)`, `sovereign (Petrobras offtake + BNDES finance)`).
- `none` on 43 records is a single token doing at least three jobs, distinguishable only from the parenthetical: bare `none` (43), and separately `none (GEF)`, `none (voluntary)`, `none (Trust Fund)`, `none (corporate patronage)` — each of which names something.

---

## 10. `size` and amount patterns

`size` is a single free-text string on every record.

Currency tokens counted across all 134 `size` strings: `$` 145, `€` 49, `£` 23, `USD` 7, `EUR` 5, `R$` 4, `A$` 3, `C$` 1, `CHF` 1.

| Pattern | Records |
|---|---:|
| Two or more distinct numeric amounts inside one `size` string | **77 / 134** |
| `size` contains a negation/unknown qualifier (`nicht`, `keine`, `unbekannt`, `n/a`, `undisclosed`, `unklar`) | 28 / 134 |

Records with a qualifier in `size`: `F-01 F-07 F-08 F-13 F-14 F-15 F-21 F-23 F-24 F-26 F-28 F-32 F-51 F-52 F-56 F-65 F-68 F-88 F-93 F-95 F-104 F-117 F-118 F-124 F-126 F-127 F-128 F-130`.

Economic type is asserted inside the string rather than in a field:

| Type word appearing in `size` | Records |
|---|---:|
| `Ziel` (target; substring match, so it includes compounds such as `Zielvolumen`, `Ziel-LPs`) | 46 |
| `AUM` | 22 |
| first close | 12 |
| `commit`ment | 11 |
| `Portfolio` | 7 |
| raised | 7 |
| issuance / `Emission` | 5 |
| cumulative | 2 |
| annual (`/J`, `p.a.`) | 1 |

Two records carry an explicit non-mixing instruction inside `size` itself, e.g. `F-56`: `Zwei distinkte Emissionen — nicht mischen.`; `F-128` distinguishes manager AUM from fund volume inside the same string (`Manager-AUM $662 Mrd. (nicht Fondsvolumen)`).

---

## 11. Sources

| Sources per record | Records |
|---|---:|
| 1 | 29 |
| 2 | 50 |
| 3 | 31 |
| 4 | 18 |
| 5 | 6 |

Total source strings: **324**. Mean 2.4 per record. Maximum observed: 5.

Sources are opaque free-text strings. Heuristic scan of the 324 strings: 27 contain a press-release marker (`Pressemitteilung`, `press release`, `PR Newswire`, `Businesswire`), 12 name LinkedIn, 39 are research-process notes rather than sources (`Websearch-Validierung`, `Web-Verifikation` plus a date), 45 point at internal vault objects (`[[wikilinks]]`, claims-register IDs such as `A8.21`, `_Intake/` scan notes).

**There is no observation-level provenance.** Sources attach to the record. Nothing in the schema links a specific field value — an amount, a payer, a lifecycle state — to a specific source string.

`updated` distribution:

| Month | Records |
|---|---:|
| 2026-06 | 55 |
| 2026-07 | 67 |
| 2026-08 | 12 |

`updated` is a single scalar per record. The file contains no per-field verification date, and no prior value of any field: the register overwrites.

---

## 12. Lifecycle language (free text)

Searched across `type`, `size`, `instrument`, `flow`, `payer_obligation`, `mismatch`, `note`, `name`. Counts are records containing the pattern in at least one of those fields.

| Pattern | Records | Example IDs |
|---|---:|---|
| `Ziel` (target; whole-word match) | 45 | F-01 F-02 F-04 F-05 F-09 F-11 F-16 F-17 … |
| close / closed | 34 | F-04 F-05 F-16 F-29 F-32 F-33 F-35 F-37 … |
| `AUM` | 26 | F-01 F-20 F-22 F-25 F-31 F-34 F-46 F-47 … |
| first close | 14 | F-04 F-05 F-16 F-29 F-38 F-52 F-61 F-65 F-67 F-99 F-107 F-108 F-124 F-135 |
| raised / raise | 10 | F-02 F-12 F-46 F-55 F-60 F-59 F-93 F-101 F-116 F-129 |
| `Launch` | 9 | F-01 F-09 F-45 F-49 F-60 F-59 F-63 F-106 F-112 |
| undisclosed / `nicht offengelegt` | 9 | F-01 F-08 F-13 F-24 F-51 F-65 F-88 F-95 F-102 |
| matured / `Laufzeit` / maturity | 8 | F-11 F-43 F-53 F-57 F-114 F-128 F-129 F-130 |
| deploy | 7 | F-18 F-47 F-51 F-52 F-93 F-120 F-122 |
| concept / `Konzept` | 7 | F-86 F-104 F-110 F-118 F-121 F-122 F-129 |
| pilot | 6 | F-24 F-45 F-103 F-107 F-115 F-116 |
| announced / `angekündigt` / `geplant` | 5 | F-32 F-45 F-65 F-112 F-128 |
| `STUB` | 5 | F-08 F-62 F-95 F-96 F-125 |
| seed | 4 | F-58 F-93 F-108 F-122 |
| exit | 4 | F-54 F-57 F-135 F-136 |
| evergreen | 3 | F-49 F-50 F-105 |
| open / subscription | 3 | F-50 F-110 F-124 |
| never issued (`NIE EMITTIERT`) | 2 | F-118, F-127 |

**No lifecycle field exists.** Every statement above sits inside prose. Records routinely combine several states in one string — `F-108`: `£150M Ziel (RE Darwin); Seed-Kapital + erstes Investment Great Yellow (März 2026); kein First Close belegt` carries a target, a seed state, a realised deployment and a negative finding about fundraising in 17 words.

Investor accessibility is expressed nowhere in YAML. The audit trail records it living in Notion (`Stage: Live/Raising/Concept`, `Open to private capital?`) — outside this file.

---

## 13. Return / revenue language (free text)

Same field set. Counts are records, not mentions.

| Pattern | Records |
|---|---:|
| carbon vocabulary (`carbon`, `CO₂`, `CRU`, `VCU`, `ACCU`) | 69 |
| generic revenue (`Umsätze`, `revenue`, `Erlös`, `Erträge`) | 57 |
| agriculture / agri | 33 |
| public payment (`öffentlich`, `Staat`, `budget`, `Subvention`) | 29 |
| timber / `Holz` | 22 |
| philanthropy / grant / `Spenden` / `mécénat` | 21 |
| outcome payment (`outcome`, `results-based`, `Pay-for-Success`, `Erfolgszahlung`) | 21 |
| offtake / `ERPA` / `Abnahme` | 20 |
| UK BNG | 11 |
| coupon / `Kupon` | 10 |
| biodiversity credits | 10 |
| habitat / mitigation banking | 9 |
| tourism | 9 |
| appreciation / exit / `Wertsteigerung` | 9 |
| beneficiary / avoided cost / cost-share | 9 |
| interest / `Zins` | 7 |
| ecosystem-service payment (`PES`, `Ökosystemleistung`, `Umweltleistung`) | 7 |
| fee | 4 |
| dividend | 2 |

The `flow` field is where most of this sits, at a median of 69 characters. Multi-source economics are compressed into one string: `F-37` — `Timber (Floor) + Removal Credits (Microsoft 8M bis 2043, Meta 1,3M bis 2038); Verra VM0047 Erstausgabe` encodes two revenue sources, two named counterparties, two dated contract horizons and a methodology in a single value.

There is no field distinguishing **investor return** from **vehicle/project revenue**. `F-49` states the split inside `instrument`: `Rendite ~50% Carbon-Wertsteigerung + 50% Timber/Other Revenue`.

---

## 14. Payer language (free text)

Searched across `payer_obligation`, `flow`, `mismatch`, `note`.

| Pattern | Records |
|---|---:|
| `kein`/`keine` (any negation) | 66 |
| buyer / `Käufer` | 52 |
| corporate / `Unternehmen` | 33 |
| DFI / MDB (`EIB`, `IDB`, `GCF`, `Weltbank`, `World Bank`) | 25 |
| government / sovereign | 22 |
| foundation / `Stiftung` / philanthropic | 13 |
| **`keine naturgebundene` / `keine naturbezogene` (explicit statement that no Nature-bound obligation exists)** | **10** — F-01 F-05 F-08 F-25 F-28 F-53 F-61 F-98 F-109 F-110 |
| insurer / `Versicher` | 8 |
| developer / `Entwickler` | 7 |
| `Kunden der …` (customers of the portfolio companies) | 6 |
| utility / `Versorger` | 5 |
| explicit unknown-payer wording | 1 (F-104) |

Two mechanical points:

1. `payer_obligation` is a **single free-text string**, minimum length 3 characters. It routinely holds several distinct relations at once, e.g. `F-114`: `Staatsunternehmen Petrobras (Offtake) + Entwicklungsbank BNDES (Finanzierung) — hergestellter Payer` — one offtake counterparty and one lender, which are different economic functions, in one value.
2. The field is populated on 134/134 records **including the 10 that explicitly state no Nature-bound obligation exists**, and including records where the value names a capital provider rather than a payer (`F-134`: `keine naturbezogene Zahlungsverpflichtung Dritter — Rückzahlung aus dem operativen Geschäft der Kreditnehmer`). Formal completeness of this field is therefore not evidence of payer coverage.

---

## 15. Nature-market language (free text, incl. `enabler_ref`)

| Market / regime | Records | IDs |
|---|---:|---|
| VCM (voluntary carbon market) | 42 | F-04 F-06 F-09 F-12 F-13 F-15 F-16 F-18 F-22 F-23 F-24 F-26 F-27 F-29 … |
| certification standard (`RSPO`, `FSC`, `PEFC`, `Zertifizier`) | 13 | F-07 F-09 F-29 F-31 F-38 F-58 F-60 F-72 F-97 F-124 F-128 F-129 F-132 |
| compliance-market wording | 13 | F-07 F-31 F-44 F-49 F-66 F-68 F-70 F-71 F-81 F-82 F-109 F-124 F-125 |
| UK BNG | 11 | F-17 F-44 F-66 F-67 F-69 F-72 F-82 F-83 F-84 F-115 F-128 |
| SFDR | 6 | F-01 F-52 F-63 F-112 F-124 F-136 |
| Green Climate Fund | 5 | F-04 F-30 F-100 F-123 F-131 |
| US wetland/species banking (`CWA §404`, `ESA`) | 4 | F-68 F-70 F-71 F-81 |
| Article 6 / CORSIA | 3 | F-13 F-32 F-49 |
| ICMA | 2 | F-110 F-111 |
| AU ACCU | 2 | F-72 F-109 |
| other biodiversity-credit scheme | 2 | F-22 F-96 |
| ICVCM / CCP | 1 | F-94 |
| UK Nutrient Neutrality | 1 | F-82 |
| AU Nature Repair Act / NSW BOS | 1 | F-72 |
| Colombian Compensatory Conservation Framework | 1 | F-69 |
| FR ORE (Obligation Réelle Environnementale) | 1 | F-121 |
| UK Woodland Carbon Code / Landscape Recovery | 1 | F-113 |
| REDD+ | 1 | F-23 |

The relationship between a record and the market it names is not typed anywhere. `enabler_ref: VCM` on `F-37` (named, dated corporate offtakes issued under Verra VM0047) and `enabler_ref: VCM` on `F-04` (a land-management fund whose stated `flow` is `nachhaltige Agrar-/Forst-Erträge`, with no carbon revenue mentioned at all) are the same token.

---

## 16. Uncertainty qualifiers — verbatim, not normalised

German and English qualifiers are recorded here exactly as they occur. They are **not** merged, translated or ranked; Constitution F7.5 (`Unknown ≠ none ≠ not applicable`) makes the distinctions load-bearing, and the audit trail already records that at least one of these tokens (`n/a`) demonstrably carries more than one meaning in this corpus.

| Qualifier (verbatim) | Records | IDs |
|---|---:|---|
| `ca.` / `~` (approximation) | 53 | F-01 F-03 F-05 F-10 F-11 F-17 F-24 F-38 F-41 F-42 F-45 F-47 F-48 F-49 … |
| `NICHT` (emphatic negation, uppercase) | 53 | F-01 F-02 F-08 F-10 F-11 F-13 F-20 F-22 F-32 F-39 F-40 F-45 F-51 F-52 … |
| `n/a` | 12 | F-07 F-13 F-14 F-15 F-20 F-21 F-23 F-25 F-26 F-28 F-68 F-95 |
| `noch nicht` | 7 | F-32 F-45 F-65 F-93 F-122 F-123 F-129 |
| `offen` | 7 | F-41 F-59 F-128 F-129 F-130 F-134 F-135 |
| `nicht offengelegt` | 6 | F-01 F-08 F-13 F-51 F-65 F-102 |
| `ABGRENZUNG` / `nicht identisch` | 4 | F-25 F-59 F-60 F-108 |
| `undisclosed` | 3 | F-24 F-88 F-95 |
| `nicht belegt` | 2 | F-61 F-65 |
| `Stand <date>` | 2 | F-12 F-97 |
| `unklar` | 1 | F-104 |
| `nicht verifiziert` | 1 | F-133 |
| `Firmenangabe` (company's own figure) | 1 | F-112 |
| `vermutlich` | 1 | F-102 |
| `unclear` | 1 | F-65 |
| `caveat` | 1 | F-108 |
| `KONFLIKT` | **0** | — |
| `TBD` / `TODO` | 0 | — |

`KONFLIKT` is a documented convention in the writer instructions referenced by the audit trail and occurs zero times in this file.

---

## 17. Undocumented conventions living in `note`

`note` is present on 107/134 records and carries the register's actual control vocabulary:

| Marker | Records | IDs |
|---|---:|---|
| `PROMOTION-TRIGGER` | 11 | F-123 F-124 F-125 F-126 F-127 F-128 F-129 F-130 F-131 F-133 F-136 |
| `HÄRTEGRAD` | 11 | F-57 F-84 F-128 F-129 F-130 F-131 F-132 F-133 F-134 F-135 F-136 |
| claims-register cross-reference (`A8.21`, `B11.16`, …) | 22 | F-22 F-41 F-43 F-50 F-53 F-54 F-55 F-56 F-57 F-58 F-94 F-95 F-97 F-110 F-124 F-126 … |
| Hank reference | 21 | F-61 F-66 F-68 F-86 F-93 F-94 F-97 F-113 F-115 F-116 F-117 F-118 F-119 F-120 F-122 F-123 … |
| `ENRICHMENT` | 6 | F-02 F-37 F-57 F-84 F-110 F-124 |
| `STUB` | 5 | F-08 F-62 F-95 F-96 F-125 |
| `Existenz-Bar` | 4 | F-128 F-130 F-134 F-135 |
| `ABGRENZUNG` | 4 | F-25 F-59 F-60 F-108 |
| `KORREKTUR` / `KORRIGIERT` | 3 | F-12 F-110 F-122 |
| `CAUTIONARY` | 1 | F-118 |

None of these is a field. All 11 `HÄRTEGRAD` and all 11 `PROMOTION-TRIGGER` records are recent intake (F-123 upward, plus F-57/F-84), i.e. the convention is younger than most of the corpus and applied unevenly across it.

`board_a: false` occurs on `F-30` and `F-36` with an identical inline comment (`# 2026-06-15 Grenzfall geloggt, NICHT auf Produkt-Board (Renés Entscheidung)`). It is a two-record publication flag absent from the schema table.

---

## 18. `geo` and `type` shape

- `geo`: 114 distinct values across 134 records. 87 records contain a parenthesis or a slash, i.e. the field routinely carries a qualifier alongside a place (`global (Schwerpunkt Emerging Markets)`, `LATAM (Panama, Mexiko) / global`, `Brasilien, Paraguay`). Only 10 records share the single most common value, `global`.
- `type`: 129 distinct values across 134 records. It is a free-text description of legal/commercial form, frequently carrying analytical content as well (`Konzeptionelles Framework — Resilience Bond (Cat-Bond-Variante + Project-Finance-Hybrid). NIE EMITTIERT.`, `Projektentwicklungs-Plattform (Software/Tech, Forest Carbon) — KEIN Fonds, kein Investor`). Only three type strings recur: `sovereign debt-for-nature swap` (4), `outcome bond` (2), `timberland fund / natural capital strategy` (2).

---

## 19. Summary of mechanical findings

1. 134 records, 22 fields, 20 of them formally complete on every record. Completeness is a writing convention; the evidence state lives in the prose.
2. Two of the seven fields documented in the file's own `## Schema` table have values that never occur (`quadrant: charge`, `status: stub`); three fields in active use (`market_role`, `nature_thesis`, `enabler_ref`) are not documented there at all.
3. Five value-hygiene defects: `protection`/`protect` split (1 vs 19); 7 unquoted `mismatch: no` parsed as boolean; 2 unquoted `n/a`; `capital: n/a` outside the vocabulary; one free-text `market_role`.
4. `quadrant`, `anchor` and `capital` are single-valued and mutually entangled — `underwritable` ↔ `mandate` is 11/11 collinear by an explicit retagging rule, not by observation.
5. Economic structure is present in the corpus but compressed: 77/134 `size` strings hold two or more amounts, `flow` and `payer_obligation` routinely hold multiple distinct relations in one string, and economic type (target / raised / AUM / committed) is asserted inside the amount string rather than as a field.
6. There is no lifecycle field, no investor-accessibility field, no conditionality field, no separation of investor return from project revenue, and no directed relationship of any kind.
7. Evidence is record-level only: 324 source strings, no observation-level provenance, one `updated` scalar per record and no prior values retained.
8. Uncertainty is expressed in at least 16 distinct verbatim qualifiers across two languages, unranked and unnormalised, with `n/a` (12 records) known to be overloaded.
9. Undocumented conventions (`HÄRTEGRAD`, `Existenz-Bar`, `PROMOTION-TRIGGER`, `STUB`, `board_a`) carry real control semantics inside free text on up to 11 records each, unevenly applied and concentrated in recent intake.

None of the above is a market finding. All of it is a property of this register and its production process.
