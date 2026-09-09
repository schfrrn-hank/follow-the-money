# Task and Handoff Contract

**Owner:** 00 — Product HQ, operated with 12 — Data Operations
**Applies to:** every short-lived OSTROM execution task and every cross-team handoff

## Task brief minimum

Every task starts with:

```yaml
title: "<team code> — <bounded outcome>"
accountable_team: "<00-12>"
objective: "<observable result>"
why_now: "<decision or dependency served>"
in_scope: []
out_of_scope: []
required_inputs: []
authoritative_rules: []
permitted_actions: []
prohibited_actions: []
required_outputs: []
reviewer_or_next_gate: "<team or Product HQ>"
return_to: "00 — Product HQ"
stop_conditions: []
```

Use links to stable repository files. Do not paste large prior conversations into the brief.

## Execution rules

1. Read the repository `AGENTS.md`, the accountable role card and cited authority before acting.
2. Verify that inputs exist and distinguish current authority from historical or failed lineage.
3. Make only in-scope changes. Preserve unrelated and user-owned working-tree changes.
4. Ask the relevant team directly when a dependency falls within its ownership.
5. Record decisions, evidence, state and reusable outputs in the owned durable location.
6. Do not treat commentary, a task summary or an external system's status as authoritative evidence.
7. Stop on missing authority, material identity/boundary conflict, validation failure or a required user choice.

## Orchestration status

Use only `DRAFT`, `READY`, `ACTIVE`, `BLOCKED`, `IN_REVIEW`, `DONE`, `CANCELLED` or `SUPERSEDED` for task execution state. The accountable team manages progress; the named acceptance owner alone marks the task `DONE`.

These values never replace domain states. Match status, A0–A9/U0–U5, research readiness, qualification, canonicalisation and publication remain in their governed domain artifacts. A task can be `DONE` while its subject correctly remains `RESEARCH_ONLY`.

## Direct collaboration trigger

A team should contact another team without waiting for Product HQ when:

- the second team's rule or decision is required to finish the first team's bounded task;
- the question is within an already authorised outcome;
- the request does not create a new canonical write, publication, schema/methodology change or material scope expansion.

The consultation message states the question, relevant artifact, exact decision needed and response destination. The consulted team returns advice or a governed artifact; the accountable team integrates it.

## Handoff minimum

Every completed handoff includes:

```yaml
from: "<team>"
to: "<team or Product HQ>"
subject: "<exact object/task>"
status: "PASS | PASS_WITH_LIMITS | HOLD | FAIL | COMPLETE"
result: "<short outcome>"
controlling_artifacts: []
checks_performed: []
unresolved_items: []
exact_next_action: "<one bounded request>"
authority_required: "<none or exact authority>"
actions_not_taken: []
```

Use hashes where byte identity matters. Do not use hashes as a substitute for semantic review.

## Durable state versus task history

| Put in durable project state | Leave in the execution task |
|---|---|
| approved decisions and rules | exploratory discussion |
| canonical/staging/research artifacts | progress narration |
| workflow state and next gate | repeated file dumps |
| source and evidence provenance | temporary scratch work |
| validated design/product contracts | discarded alternatives unless decision-relevant |
| reusable implementation and tests | conversational context already captured elsewhere |

## Completion rule

A task is complete only when the required artifact exists, proportional verification has passed, the next owner can act without reconstructing chat history, and Product HQ receives a concise decision-oriented return. Completion of research, canonicalisation and publication are separate states.
