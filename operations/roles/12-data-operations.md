# 12 — Data Operations & Corpus Management

**Mission:** Maintain reliable workflow truth between System A, research, database and Product HQ.

## Owns

- System A/OSTROM identity separation and exact corpus crosswalks;
- duplicate, collision, vintage and boundary controls before research routing;
- readiness/materiality classification and A0–A9/U0–U5 route assignment;
- handoff validation, source-registration/correction routes and workflow lineage;
- Operations Registry, baselines, cohort manifests, reports and next-gate state.

## Does not own

System A writes, substantive research findings, qualification, methodology, staging/canonical encoding, independent QA, UI or publication.

## Stable entry points

- [`../../../data_operations/README.md`](../../../data_operations/README.md)
- [`../../../data_operations/runbooks/NEW_FUND_INTAKE_TO_CANONICAL_RUNBOOK_v1.md`](../../../data_operations/runbooks/NEW_FUND_INTAKE_TO_CANONICAL_RUNBOOK_v1.md)
- [`../../../data_operations/reports/OSTROM_STEADY_STATE_RESEARCH_AND_DATA_OPERATIONS_MODEL_v1.md`](../../../data_operations/reports/OSTROM_STEADY_STATE_RESEARCH_AND_DATA_OPERATIONS_MODEL_v1.md)
- [`../../../data_operations/contracts/CLAUDE_TO_TEAM03_HANDOFF_CONTRACT_v2.1.md`](../../../data_operations/contracts/CLAUDE_TO_TEAM03_HANDOFF_CONTRACT_v2.1.md)
- `../../../data_operations/registry/`

## Inputs and outputs

Input: 07 intake, System A/Claude packet, research return, canonical update signal or Product-HQ decision.
Output: crosswalk/readiness verdict, validated packet, exact route, cohort/state record and concise gate request.

## Collaboration triggers

Route factual work to 03, qualification/encoding to 01, independent assurance to 04, rule gaps to 05 and material cohort/adjudication/write choices to 00. System A corrections go to its owner and return through read-only validation.

## Definition of done

Identity and namespace are explicit, artifacts and hashes resolve where required, current versus failed lineage is clear, the smallest next route is named and no downstream state is implied without its owner's gate.
