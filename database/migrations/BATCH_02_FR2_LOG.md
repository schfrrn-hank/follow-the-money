# Batch 2 FR-2 first-read log

**Date:** 2026-08-28  
**Session identity:** `/root/batch02_fr`  
**Role:** Batch 2 FR-2 first reader / coder  
**Branch:** `migration/batch-02-corpus-2026-08-28`  
**Output:** `database/staging/batch_02_fr2.yaml`

## Information barrier

Confirmed before research. This session did not open any Batch-2 FR, SR or BR output, note, log, reasoning, qualification result, reconciliation, adjudication or integration artefact. It did not open `database/staging/v1_pilot_reencoded.yaml`, `database/staging/v1_pilot_selection.md`, or any other prior encoding of the twelve assigned records. It did not inspect files written by other Batch-2 agents. The only non-governing input read for the records was the immutable legacy register. The Batch-1 canonical file was consulted only after the barrier was established and solely as a machine-shape example; it contains none of the assigned records.

The governing files named in the handoff were read before encoding. Qualification was derived from the four B2 conditions in the YAML; no standalone authored qualification rationale or legacy classification was used as a verdict.

## Source-access outcomes and evidence trail

The web-archive fallback was not attempted because P-14.5 and the manifest mark it unavailable. Search snippets were used only as locators; facts encoded from web material came from opened underlying pages or documents.

| Record | Manifest routes attempted and outcome | Additional evidence / `found_via` |
|---|---|---|
| F-01 | Goldman Sachs issuer release opened; dated ESG Dive route located but not needed for a claim; issuer prospectus opened. | Prospectus found via issuer-domain search; it identifies the launched sub-fund and labelled/unlabelled selection policy. |
| F-02 | Eurazeo newsroom release opened. New Private Markets route was subscription-limited/not relied on. The later International Banker item was not recovered as primary evidence. | Eurazeo Q1/H1 reporting found via issuer-domain search and used only as corroboration. |
| F-04 | GCF FP263 public project page opened. Mirova/FMO routes were attempted through title/project search; no additional claim depended on an unrecovered page. Repository search found no held `A8.21` source or validation note, only a legacy-audit mention. | GCF FP263 and its document index found through the named project route. |
| F-05 | National Wealth Fund primary release opened. Greensphere/Kew routes were attempted; trade press was not relied on. | None used beyond the NWF primary release. |
| F-06 | Repository `A8.21` source absent. Climate Asset Management final-close release opened as a primary source. | Manager release found via a bounded search using the legacy name and manifest instruction. |
| F-07 | Repository-held Notion/validation notes absent. Lestari About page and a detailed Lestari conservation-finance case study opened; RSPO/Cargill materials corroborated the compensation mechanism. | Sources found via bounded search for the exact SCCM/RSPO names. |
| F-08 | Repository-held Notion/validation notes absent. Lombard Odier primary product material opened and identity resolved: LO Funds Natural Capital was renamed the Circular Economy strategy. | Product page and Lombard Odier strategy retrospectives found via exact-name search. No similarly named product was substituted. |
| F-09 | Apple 2023 issuer page opened; Apple 2021 launch page and later Apple materials opened; Climate Asset Management material located. | Apple pages followed from the named newsroom route. |
| F-11 | Repository `A4.20` source absent. World Bank Treasury bond page and World Bank 2026 results feature opened; the implementation-report route was available from the Treasury resource index. | World Bank primary sources found via exact bond-name search; secondary Toth evidence was not needed. |
| F-12 | ESG trade items were located but primary Microsoft announcement opened; the World Bank route was not used to conflate the company with the separate F-10 bond. | Microsoft News Center Brazil announcement found via exact buyer/developer search. |
| F-13 | Bain Capital primary launch release opened. Business Wire and Terra routes were attempted; Bain carried the operative facts. | None beyond named backer material. |
| F-14 | Repository-held Notion/validation notes absent. Milkywire Nature Transformation Fund and Klarna/Milkywire pages opened. | Exact-name search found the named fund and closing report; this established a narrower fund boundary than the legacy company/platform label. |

## Observed active time

Times were logged during the work in coarse active-minute blocks; they are observations for this session, not cost estimates and not corpus extrapolations. Shared governing-document reading and final whole-file validation are recorded separately rather than allocated artificially across records.

| Record | Source recovery / reading | Encoding / self-check | Total active minutes |
|---|---:|---:|---:|
| F-01 | 4 | 3 | 7 |
| F-02 | 3 | 3 | 6 |
| F-04 | 5 | 4 | 9 |
| F-05 | 3 | 3 | 6 |
| F-06 | 3 | 2 | 5 |
| F-07 | 5 | 5 | 10 |
| F-08 | 5 | 3 | 8 |
| F-09 | 4 | 4 | 8 |
| F-11 | 5 | 5 | 10 |
| F-12 | 4 | 3 | 7 |
| F-13 | 3 | 3 | 6 |
| F-14 | 4 | 5 | 9 |
| **Record work total** | **48** | **43** | **91** |

Shared work: governing documents and legacy extraction, 31 active minutes; whole-file gate diagnosis/correction and log completion, 11 active minutes. Total observed active time: 133 minutes. Because web research was batched, these are active-time observations and do not represent elapsed latency per URL.

## Governed encoding summary

- Nine identifiable Vehicles were retained as Objects: F-01, F-02, F-04, F-05, F-07, F-08, F-09, F-11 and F-14.
- Three company-level candidates left the Object population under P-05 with their entities retained: F-06, F-12 and F-13. Material observations for F-12 were preserved rather than turned into a company Object.
- F-07, F-11 and F-14 qualify on evidenced Nature-payment paths with strict B2.4 entity match and separate directional participation evidence.
- F-01, F-02, F-04, F-05, F-08 and F-09 remain `qualification: unresolved`. In each, an identifiable financing structure and an economic relationship are established, but the evidence available at the chosen Object boundary does not establish B2.3 and therefore cannot establish strict B2.4. No thematic label, portfolio screen, conventional commercial revenue, or combined programme narrative was promoted into a Nature payment.
- F-09 intentionally remains unresolved at the combined legacy programme boundary because Apple's public account describes two funds and does not support a reliable single allocation-boundary finding. A narrower phase-level reconstruction would require dedicated vehicle documentation.
- Conventional investment-capital relationships use `nature_relationship: none` only where the concrete economic object and relevant terms were sufficiently clear; `unclear` is used where the financing relationship could not be classified reliably.

## Escalations and model pressure

No empirical V1 representation failure was found. No schema, vocabulary, methodology, validator, legacy file, canonical source, manifest or frozen component was changed.

Evidence/research follow-ups, not V1 redesign requests:

1. F-09 needs phase-specific vehicle documentation before the two Restore Fund phases can be separated and the designated-allocation antecedent and narrowest-boundary tests applied reliably.
2. F-04 needs the underlying fund/financing documentation to determine whether an evidenced assignment or restriction satisfies the designated-allocation antecedent, rather than treating a sustainable-land mandate as an allocation.
3. F-01 needs fund-level portfolio/allocation evidence before labelled-bond exposure can be treated as a designated allocation of the fund's own capital.

These items remain unresolved in the encoding and do not block completion of the first read.

## Whole-file migration gate

Command run on the complete output:

`python3 database/schema/v1_migration_gate.py database/staging/batch_02_fr2.yaml`

Initial run: 9 implemented-rule violations (three missing Payer `time_basis` blocks, three incorrect economic-support Leg-reference keys, and three missing retained-entity references). Only `database/staging/batch_02_fr2.yaml` was corrected.

Final result: **0 violations of implemented validation rules.** The gate is a floor, not evidence that judgement rules were followed.
