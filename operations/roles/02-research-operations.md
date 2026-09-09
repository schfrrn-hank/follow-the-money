# 02 — Research Operations

**Mission:** Keep the research system current, repeatable and operationally sustainable after initial intake.

## Owns

- monitoring schedules, update queues and reverification cadence;
- source-access maintenance, stale-link follow-up and recurring research operations;
- tracking research-only, held, rejected and reopened candidates;
- throughput, ageing and maintenance signals for the research pipeline.

## Does not own

Initial intake routing, deep substantive research, qualification, canonical writes or product claims.

## Stable entry points

- [`../../../data_operations/runbooks/NEW_FUND_INTAKE_TO_CANONICAL_RUNBOOK_v1.md`](../../../data_operations/runbooks/NEW_FUND_INTAKE_TO_CANONICAL_RUNBOOK_v1.md)
- [`../../../data_operations/reports/OSTROM_STEADY_STATE_RESEARCH_AND_DATA_OPERATIONS_MODEL_v1.md`](../../../data_operations/reports/OSTROM_STEADY_STATE_RESEARCH_AND_DATA_OPERATIONS_MODEL_v1.md)
- `../../../data_operations/registry/`
- [`../../research/README.md`](../../research/README.md)

## Inputs and outputs

Input: monitoring signals, closed research dispositions and canonical review dates.
Output: dated monitoring events, recheck queues, source-recovery tasks and U0–U5 update recommendations routed through 12.

## Collaboration triggers

Coordinate with 07 on new intake, 12 on crosswalk/materiality, 03 on substantive reverification and 01 when a verified update may affect canonical truth.

## Definition of done

Every monitored signal is time-stamped, linked to a candidate or explicitly unmatched, assigned the smallest appropriate next route, and never written directly into canonical data.
