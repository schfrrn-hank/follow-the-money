# Batch-2 Blind Re-encode Log — F-01

## Information barrier

- Reader/session: `BR-2-F01`.
- Start confirmation: I had no project-memory or chat exposure containing Batch-2 record outputs and had not seen prohibited Batch-2 material.
- I read the eligibility/isolation section of `BATCH_02_SOURCE_ACCESS_MANIFEST.md` first.
- Permitted basis used: the exhaustively enumerated governance, methodology, frozen-model, Coding Manual, QA, migration-plan and validator paths; the `F-01` legacy record only; and original sources reached through the `F-01` manifest routes.
- Prohibited exposure during the read: none.
- No Batch-2 FR/SR output or log, reconciliation, adjudication, integration artefact, work log, prior pilot encoding, Product-HQ record correspondence, project-memory output, git diff/status/log content, or another agent's file was opened.
- No empirical V1 representation failure was observed. The bounded labelled-bond allocation, mixed portfolio and ordinary credit-service economics were representable without altering V1.

## Access record

| Route | Outcome | Detail |
|---|---|---|
| GSAM press release dated 27 Feb 2025 | Opened | Named manifest URL opened successfully. It establishes launch, the corporate-bond portfolio, labelled use-of-proceeds bonds, unlabelled issuer-revenue-screened bonds, SDG alignment and Article 9 disclosure. |
| ESG Dive item | Opened | Located by title/date search. The opened article is dated **4 Mar 2025**, rather than the manifest/legacy's 3 Mar date. Used as corroboration, not as a substitute for primary fund documents. |
| GSAM Key Information Document | Opened | Issuer route; production date 29 Jan 2025. Establishes the named sub-fund/legal umbrella, manufacturer, UCITS form, term, shareholding and product mechanics. |
| GSAM prospectus, Biodiversity Bond section | Opened | Issuer document route. Establishes launch date and the two investment-policy routes. |
| GSAM factsheet | Opened | Issuer document route, data as of 31 May 2026. Establishes a live portfolio, total net assets, holdings, benchmark, performance and accumulation mechanics. |

Search snippets were used only as locators. Every evidentiary source listed above was opened.

## Independent encoding decisions

- Object boundary: the named Luxembourg sub-fund, not GSAM generally and not portfolio issuers.
- Qualification was assessed in B2.1 → B2.2 → B2.3 → B2.4 order before recording the derived verdict.
- The unlabelled issuer-revenue screen was not treated as a qualifying Nature allocation or Nature payment.
- Qualification rests on the bounded designated allocation to eligible labelled bonds. The labelled portfolio category is not evidenced as a separate financing structure, so no narrower financing boundary was identified.
- The allocation has no established amount or minimum portfolio share. Fund-level net assets are retained only as `asset_value` context and expressly not attributed to Nature.
- No Nature-linked payment at the fund boundary was established in the reviewed evidence. This is an evidence-bounded non-establishment finding, not an affirmative claim of absence.
- Bond credit service is the economic support at the Object boundary. Issuer operating revenues were not imported through look-through.
- Investor return is supported by pooled/general fund economics. No payment-to-return link to a specific Nature engine was established.

## Timing

Times were recorded during the session rather than reconstructed after completion.

| Activity | Minutes |
|---|---:|
| Barrier and permitted-basis review | 12 |
| Source recovery and opening | 11 |
| Source reading and evidence assessment | 19 |
| Encoding and evidence linkage | 25 |
| G1 run and corrections | 1 (no corrections required) |
| Total before G1 | 67 |

## Gate

Command run: `python3 database/schema/v1_migration_gate.py database/staging/batch_02_br_f01.yaml`

Result: **0 violations of implemented validation rules**. The gate reported 1 Object, 0 rejected/entity-only candidates, 1 Entity, 4 Legs and 19 evidence pointers.
