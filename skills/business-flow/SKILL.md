---
name: business-flow
description: 'Produces docs/business/workflows.md, a set of one-line business flows in the form `Use case (status): Input → Business action → Observable result`, with separate lines for rejection, retry, skip and alternate paths, plus a Mermaid diagram that starts from business activities. Use it after business-discovery, and whenever the user asks to "map the workflows", "describe the business flows", "show how an order (or claim, shipment, invoice) moves through the system", "draw the process", "what happens when a payment fails", "summarise what the system does end to end", or when a requirement, feature or test plan needs a flow to trace against. Use it before writing requirements or reviewing architecture so both can reference the same flow names. Do not use it to discover business rules or vocabulary from scratch (use business-discovery), to write requirement IDs and Given/When/Then criteria (use requirements-engineering), or to draw component or deployment diagrams (use architecture-assessment).'
---

# Purpose

Describe what the system does for the business in short, consistent lines that anyone can read and any later skill can reference (Spec §6). A good flow set shows the happy path, what is rejected, what is retried and what is still missing, and it chains: the result of one flow is the input of the next. Requirements, tests and architecture reviews can then all point at the same named flows.

# When to use this skill

- Right after `business-discovery`, as the third step of a bootstrap.
- When the user wants workflows, a process map or an end-to-end summary.
- Before `requirements-engineering`, so each requirement can name its flow.
- When a feature, bug or incident needs to be placed in its business context.

Do not use it for:
- Finding actors, rules and vocabulary: use `business-discovery` first.
- Requirement IDs, acceptance criteria and traceability matrices: use `requirements-engineering`.
- Technical component, sequence or deployment diagrams: use `architecture-assessment`.

Users can invoke it directly as `/ai-engineering:business-flow`.

# Required context

- `docs/aecs/02-business-context.md` from `business-discovery`: use cases, glossary, rules, rejections, manual-review cases and the certainty groups.
- `docs/aecs/01-project-inventory.md` from `project-discovery`: entry points and core modules, used as evidence for status.
- Spec §6, and Spec §5 for the meaning of the certainty groups.

If the business context is missing, run `business-discovery` first. Flows written without it tend to describe code paths instead of business activity.

# Inputs

- Primary use cases, inputs, outputs, rejections and manual-review situations from `docs/aecs/02-business-context.md`.
- The glossary proposal from the same file; flows must use its preferred terms.
- Entry points, handlers, jobs and tests that show whether each flow is built.
- An existing `docs/business/workflows.md` or equivalent, if present. Update it rather than creating a parallel document.

# Procedure

1. **List use cases.** Take the primary use cases from the business context. Order them by the life of the main business entity (for example request → booking → delivery, or sign-up → invoice → payment).

2. **Write one primary line per use case** in this exact form:

   `Use case (status): Input → Business action → Observable result`

   - Input and result are concrete business nouns from the glossary ("booked shipment", "open invoice"), not "data" or "request object".
   - The action is a short verb phrase ("confirm capacity", "charge payment method").
   - The result is something a person or another system can observe.
   - Keep one path per line. If you need "and" or "or" in the action, split the line.

3. **Add separate lines for paths that change the outcome.** Write each as its own flow with a descriptive use-case name:
   - Rejection and failure paths, from the "must be rejected" and consequence items in the business context.
   - Retry paths, when a retry changes the outcome (for example, a second attempt succeeds or leads to suspension).
   - Skipped operations, when skipping changes the outcome (for example, a zero-amount invoice is not charged).
   - Alternate paths, such as manual review.

4. **Chain names.** Use the same name for the output of one flow and the input of the next. If one line produces "booked shipment", the next line consumes "booked shipment", not "confirmed order". Mismatched names usually reveal a missing flow or a vocabulary conflict; fix the wording or record the gap.

5. **Assign a status to every line**, based on evidence, not on documentation claims alone:
   - `implemented`: code for the whole path exists (cite `path:symbol`).
   - `partial`: some of the path exists (stubs, missing branch, disabled flag).
   - `planned`: described in documents or by the user, not built.
   - `blocked`: cannot proceed because of a missing decision, dependency or permission.

   These labels map to the AECS status vocabulary as Implemented, Implemented with a gap, Proposed and Blocked. `implemented` never means Tested or Verified; record test evidence separately in the evidence table, and only call a flow Tested if a test for it was actually run.

6. **Cite evidence** for each line in a table under the flows: code entry point, test name if one exists, and the business source.

7. **Draw the Mermaid diagram.** Start from business activities (nodes are actions and business states, not services, queues or tables). Show rejection and retry branches. Mark planned or blocked steps visibly, for example with a dashed edge or a `(planned)` suffix.

8. **Record gaps.** List flows whose status is uncertain, chains that break, and open decisions inherited from the business context.

## Worked example 1 — logistics (parcel delivery)

```text
Shipment booking (implemented):
Shipping request → confirm capacity and price → booked shipment

Shipment booking rejection (implemented):
Shipping request with restricted goods → refuse booking → rejection notice to shipper

Parcel pickup (implemented):
Booked shipment → collect parcels from shipper → picked-up shipment

Pickup retry (partial):
Booked shipment with missed pickup → schedule next pickup window → booked shipment

Parcel delivery (implemented):
Picked-up shipment → hand over to consignee → proof of delivery

Failed delivery (implemented):
Picked-up shipment with consignee absent → leave delivery notice → undelivered shipment

Delivery retry (planned):
Undelivered shipment → reattempt next business day → proof of delivery or return-to-sender request
```

Notes: "booked shipment" is the output of booking and the input of pickup, so the chain holds; the pickup retry returns the shipment to that same state. "Undelivered shipment" is produced by the failed-delivery line and consumed by the delivery retry. Each retry is its own line because it changes the outcome.

## Worked example 2 — subscription billing

```text
Subscription start (implemented):
Plan selection with payment method → activate subscription → active subscription

Renewal invoicing (implemented):
Active subscription at period end → issue renewal invoice → open invoice

Zero-amount renewal (implemented):
Open invoice with zero balance → skip charge → paid invoice

Payment collection (implemented):
Open invoice → charge payment method → paid invoice

Payment rejection (implemented):
Open invoice with declined payment method → record failed charge → past-due invoice

Payment retry (partial):
Past-due invoice → retry charge on reminder schedule → paid invoice

Retry exhaustion (blocked):
Past-due invoice after final retry → suspend subscription → suspended subscription
```

Notes: the skip line exists because skipping the charge changes what happens next. "Retry exhaustion" is blocked because the business context lists the number of retries as an open decision.

Mermaid diagram for example 2:

```mermaid
flowchart LR
  A[Plan selection] --> B[Activate subscription]
  B --> C((Active subscription))
  C --> D[Issue renewal invoice]
  D --> E((Open invoice))
  E -->|zero balance| F[Skip charge]
  E --> G[Charge payment method]
  F --> H((Paid invoice))
  G -->|approved| H
  G -->|declined| I((Past-due invoice))
  I --> J[Retry charge]
  J -->|approved| H
  J -.->|final retry fails - blocked| K[Suspend subscription]
```

Square nodes are business actions; round nodes are business states that one flow produces and the next consumes. The dashed edge marks the blocked flow.

# Business rules

- Flow wording follows the glossary from `business-discovery`. If a flow needs a term that is not in the glossary, add it to the glossary proposal rather than inventing a synonym.
- A flow describes business behaviour. Do not encode a rule into a flow that the business context lists as an assumption or open decision; mark the flow `blocked` or `planned` and reference the decision.
- Avoid technical terms unless they are needed to understand the business outcome.

# Constraints

- Read-only on application code. This skill writes documentation only.
- Do not run jobs, send messages or call external services to "see the flow happen"; that is an external side effect that needs approval (Spec §2).
- Do not overwrite an existing workflow document wholesale. Merge, keep existing flow names where they are sound, and note renames.

# Negative cases

- **Flows that are really technical steps.** `JSON payload → POST /invoices → 201 Created` or `Message → consume from queue → row inserted` describe mechanics, not business. Rewrite in business terms (`Open invoice → charge payment method → paid invoice`) and move technical detail to the evidence table. If no business meaning can be found, the step is probably internal to another flow; fold it in.
- **Flows with vague nouns.** `Data → process → result` or `Request → handle → response` cannot be traced or tested. Replace each noun with a glossary term. If you cannot, the business context is missing something; record a gap and an open question rather than guessing.
- **Flows whose status cannot be determined.** If you cannot find code, tests or a document that settles the status, do not default to `implemented`. Write the status as `unknown` (AECS Unknown), cite what you searched, and list it under gaps. Documentation saying a feature exists is not enough to mark it implemented.
- **Two outcomes in one line.** `Order → validate and ship → shipped or rejected order` hides a branch. Split into a primary line and a rejection line.
- **Broken chain.** A flow consumes a noun no other flow produces and no actor supplies. Either a flow is missing or a name is inconsistent; record which.
- **No business flows at all** (for example a pure utility library). Describe the consumer-facing operations as flows if meaningful; otherwise mark the deliverable Not Applicable and explain why.

# Verification

- Every line matches the form `Use case (status): Input → Business action → Observable result`, with status in implemented, partial, planned, blocked or unknown.
- Every implemented or partial line has a `path:symbol` reference that resolves.
- Every output that is meant to continue appears verbatim as an input of another line; breaks are listed under gaps.
- Each rejection and manual-review situation from the business context appears as its own line or is listed as a gap.
- The Mermaid block renders (check balanced brackets and arrow syntax; render it in a previewer if one is available locally).
- No flow states a rule that the business context marks as an assumption or open decision.

# Expected output

Write `docs/business/workflows.md` in the target project (Spec §22). Adapt the path if the project already keeps workflow documentation elsewhere, and say where in the handover. It feeds the "Shorthand business flows" line of section 2 in `templates/engineering-assessment.md`. Use this shape:

```markdown
# Business workflows — <project name>

Date: <YYYY-MM-DD> · Based on: docs/aecs/02-business-context.md (<date>)
Status labels: implemented · partial · planned · blocked · unknown

## <Capability or lifecycle stage>

<Use case> (<status>):
<Input> → <Business action> → <Observable result>

<Rejection / retry / skip / alternate lines, each separate>

## Diagram

(mermaid flowchart starting from business activities)

## Evidence
| Flow | Status | Code | Tests (exists / executed) | Business source |
|------|--------|------|---------------------------|-----------------|

## Gaps and open decisions
- <broken chain, unknown status, missing rejection path, decision from business context>

## Next
requirements-engineering
```

# Completion criteria

- [ ] `docs/aecs/02-business-context.md` was read; its glossary terms are used.
- [ ] Every primary use case has one line in the required format.
- [ ] Rejection, retry, skip and alternate paths that change the outcome have their own lines.
- [ ] Output and input names chain, or each break is recorded.
- [ ] Every line has a status backed by cited evidence, with no flow marked implemented on documentation alone.
- [ ] A Mermaid diagram starting from business activities is included.
- [ ] Output saved at `docs/business/workflows.md` (or the project's existing equivalent).
