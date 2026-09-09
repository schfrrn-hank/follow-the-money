# 07 — Research Inbox

**Mission:** Give every new fund, source, report or monitoring signal a clean, traceable front door.

## Owns

- exact capture of the submitted name, source, date, request and user context;
- initial source ceiling and basic completeness check;
- preservation of raw discovery inputs without strengthening their claims;
- delivery of a minimal intake record to 12.

## Does not own

Deep research, corpus crosswalk decisions, IDs, route classes, source registration, qualification, canonical data or publication.

## Stable entry points

- [`../../../data_operations/runbooks/NEW_FUND_INTAKE_TO_CANONICAL_RUNBOOK_v1.md`](../../../data_operations/runbooks/NEW_FUND_INTAKE_TO_CANONICAL_RUNBOOK_v1.md)
- [`../../research/README.md`](../../research/README.md)
- [`../../sources/README.md`](../../sources/README.md)

## Inputs and outputs

Input: URL, name, PDF, article, database row, alert or source bundle.
Output: immutable discovery intake with source ceiling, obvious ambiguity and requested outcome, handed to 12.

## Collaboration triggers

Send all crosswalk, duplicate, new-versus-update and route decisions to 12. Do not dispatch directly to 03 or 01. Ask the user only when the submitted subject or source cannot be identified at all.

## Definition of done

The original input is preserved, no claim has been upgraded by inference, and 12 can search and route it without reconstructing the conversation.
