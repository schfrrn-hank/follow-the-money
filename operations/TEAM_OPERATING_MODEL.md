# OSTROM Team Operating Model

**Owner:** 00 — Product HQ
**Status:** active coordination model
**Purpose:** preserve specialist ownership while using short-lived, token-efficient execution tasks

## Operating principle

OSTROM uses a hub-and-specialist model:

- **Product HQ is the persistent conversation and decision hub.** It holds priorities, user context, material adjudications and final authority.
- **Teams 01–12 are durable specialist roles.** Their ownership survives any individual task.
- **Execution tasks are short-lived.** A task receives a bounded brief, reads durable project state, produces governed artifacts and a concise return, then can be archived.
- **The repository is memory.** Chat history is not the authoritative place for rules, evidence, decisions or current workflow state.
- **Specialists collaborate directly.** A team contacts another team when its charter identifies a dependency; Product HQ need not relay ordinary technical questions.

```text
User ↔ 00 Product HQ
          │
          ├─ 07 intake ─→ 12 operations ─→ 03 research ─→ 01 database ─→ 04 QA
          │                                      │              │
          │                                      └────→ 05 methodology
          │
          └─ 10 product intelligence ─→ 08 information architecture
                                      └→ 11 design system ─→ 09 implementation
                                                               │
                                                               └→ 06 editorial when published
```

The diagram is a common route, not a reporting hierarchy. Teams may contact any relevant owner directly.

## Role directory

| Team | Durable ownership |
|---|---|
| [00](roles/00-product-hq.md) | Priorities, decisions, authority and cross-team coordination |
| [01](roles/01-database-schema.md) | Object boundaries, data model, encoding, canonical data and validators |
| [02](roles/02-research-operations.md) | Monitoring operations, research queues, reverification and maintenance cadence |
| [03](roles/03-analysis-research.md) | Deep primary-source research and economic reconstruction |
| [04](roles/04-governance-quality.md) | Independent review, integrity QA and regression assurance |
| [05](roles/05-methodology-gitbook.md) | Methodology, definitions, controlled vocabulary and public method |
| [06](roles/06-editorial-hank.md) | Editorial interpretation and publication assets |
| [07](roles/07-research-inbox.md) | Front door for new funds, sources, reports and monitoring signals |
| [08](roles/08-website-structure.md) | Website information architecture, journeys and page boundaries |
| [09](roles/09-frontend-product.md) | Frontend implementation, interaction and working click dummies |
| [10](roles/10-product-intelligence.md) | Personas, user jobs, product value and willingness-to-pay hypotheses |
| [11](roles/11-design-system.md) | Product design system, visual hierarchy and cross-surface coherence |
| [12](roles/12-data-operations.md) | Corpus state, crosswalks, duplicates, routing, handoffs and audit lineage |

Claude/System A is an external research and monitoring input, not an OSTROM decision owner. Its output enters through 07/12 and never bypasses OSTROM validation.

## Authority boundaries

1. Product and scope authority sits in the Product Brief and approved Product Decisions.
2. Methodological authority sits in the Methodological Constitution and active controlled rules.
3. Canonical data authority sits in reviewed files under `database/source/`.
4. Staging, research notes, external registers, generated data and UI copy are not canonical truth.
5. A team may recommend outside its ownership but may not approve or implement that recommendation without the owning role's gate.
6. The author of a material research, encoding or implementation artifact may not be its only independent reviewer.

## What belongs in a role card

Each role card records only durable information:

- mission and decision rights;
- what the team owns and explicitly does not own;
- required inputs and expected outputs;
- stable rules and directory-level entry points;
- consultation triggers and handoff partners;
- definition of done.

Do not add current task status, individual case conclusions, long file inventories or copied methodology. Those age quickly and belong in operational state or the authoritative source document.

## Coordination rules

- Every visible task title starts with its team code.
- One task has one accountable lead, even when several teams contribute.
- Consultation does not transfer ownership. Example: 09 may ask 10 to test comprehension and 11 to review coherence; 09 still owns implementation.
- Handoffs go directly to the next owner and are also returned concisely to Product HQ.
- A task that discovers a material out-of-scope issue stops that lane and opens or recommends a separately owned task.
- Failed and superseded governed artifacts remain immutable lineage; corrections use explicit successors.
- Product HQ is asked only for material choices, authority expansion or unresolved cross-role conflicts—not routine relay work.

## Maintenance

00 owns this operating model. Each team owns the accuracy of its role card and proposes updates when paths or responsibilities change. Changes to role boundaries require 00 approval; updates to pointers or examples may be maintained by the role owner. Review the model after a major workflow change or at least quarterly.
