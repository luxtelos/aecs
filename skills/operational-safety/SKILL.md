---
name: operational-safety
description: Produces an execution plan at docs/aecs/execution-plan-<slug>.md for any significant external, paid or data-changing operation, scoped approval requests in a fixed nine-point format, and a permissions section for AGENTS.md. Use it before anything that spends money, API credits or model tokens, sends messages or emails, publishes or deploys, creates infrastructure, starts long-running resources, writes to production or shared data, runs migrations, changes schemas, contracts or identifiers, merges or deduplicates records, retries a failed external call, or enables an MCP server, hook or plugin. Trigger on "run it against prod", "backfill", "re-run the import", "charge", "send to customers", "call the API for all records", "it timed out, try again", "install this MCP server", "add a hook", "who approves this". Do not use it to design tests for a rule (use architecture-verification), to assess overall architecture (architecture-assessment) or to set up a local dev environment (environment-bootstrap).
---

# Purpose

Keep agent actions inside what was actually authorised. Access to investigate is not authority to execute: an agent that can read a billing API can usually also call it. This skill makes the boundary explicit, gets scoped approval for anything costly or irreversible, records every attempt so uncertain outcomes can be reconciled, and keeps identifiers and shared data from silently changing meaning (Spec §2, §13, §17, §18).

# When to use this skill

Use it when the next step would:
- Spend money, consume API credits or model tokens.
- Change external state, send a message, publish, deploy or distribute.
- Create infrastructure or start a long-running resource.
- Modify persistent or production data, run a migration, or change a schema, canonical model, shared event, public contract, persisted file format or identifier rule.
- Expose private information outside the project.
- Retry an external operation whose outcome is uncertain.
- Enable or recommend an MCP server, automatic hook or executable plugin.

Also use it when bootstrapping a project's AGENTS.md permissions section.

Do not use it for:
- Verifying a business rule or designing tests. Use `/ai-engineering:architecture-verification`; its Pillar C covers how orchestration is tested, this skill covers how it is authorised and run.
- Reviewing architecture. Use `/ai-engineering:architecture-assessment`.
- Installing project-local dependencies from an existing lockfile. Use `/ai-engineering:environment-bootstrap`, which calls back here only when approval is needed.
- Writing AGENTS.md as a whole. Use `/ai-engineering:agent-bootstrap`; this skill supplies only its permissions section.

# Required context

- AGENTS.md, especially the external operations, permissions, cost and schema sections, if they exist.
- Any existing execution plans in `docs/aecs/` and records of prior runs (so completed work is not repeated).
- The data and identifier documentation for affected records.
- Tool and integration configuration already present in the repository (to see what is enabled, not to read secrets).

## Key terms

- **Scope**: the exact targets, operation types, counts and cost ceiling an approval covers. Anything outside it is unapproved.
- **Uncertain outcome**: the agent cannot tell whether an external action took effect, for example after a timeout, dropped connection or crash.
- **Idempotency key**: a value derived from the business operation and sent with the request so the provider applies a repeated request only once.
- **Protected reserve**: a balance, quota or credit floor the operation must never cross.

# Inputs

- The requested operation, its targets and the user's stated scope.
- Existing evidence: logs, attempt records, provider dashboards the user shares, database state readable without modification.
- Provider limits and pricing, from official documentation (label as Documented) or from the user.

# Procedure

## 1. Classify the action

Spec §2 splits actions into two lists.

Proceed without asking (reasonable, reversible, project-local):
- Reading documentation, source, repository structure, manifests and lockfiles.
- Discovering build and test systems; inspecting local tool versions and existing agent instructions and skills.
- Evaluating architecture and business workflows; reviewing safe configuration templates.
- Running reviewed, offline, non-destructive checks and existing isolated tests that use no live systems.
- Creating assessments, project-local agent documentation and skills, synthetic examples and isolated fixtures, and handover documents.
- Preparing reversible project-local environments from approved dependencies and existing lockfiles.

Obtain approval first for:
- Installing global software, needing elevated privileges, installing new third-party verification tools.
- Using previously unapproved external services; transmitting private project information externally.
- Enabling persistent background processes, activating MCP servers, installing automatic hooks.
- Running unknown installation or lifecycle scripts.
- Changing production infrastructure, modifying production records, executing database migrations.
- Changing public APIs or shared or canonical data schemas; substantial architecture changes; removing or replacing dependencies.
- Spending API credits or other paid resources.
- Destructive filesystem operations.
- Publishing, deploying or distributing software.
- Changing credentials or access permissions.
- Creating commits, branches or pull requests unless requested.

Do not re-ask for actions already authorised; repeated prompts for low-risk work train people to approve without reading. When unsure which list an action belongs to, treat it as approval-required.

## 2. Request approval in the standard format

Every approval request states:

1. What you intend to do.
2. Why it is needed.
3. What it will modify.
4. Whether it is reversible.
5. Maximum expected financial cost, if applicable.
6. Network and data-sharing implications.
7. Risks.
8. Safer alternatives.
9. Your recommendation.

Group related requests into one message so the approver sees the whole picture. While waiting, or if a request is refused, continue all other independent authorised work and report what remains blocked. Never bypass an unavailable tool, a denied permission or a security restriction, and never substitute a weaker verification method for a required one without approval.

## 3. Write the execution plan for significant external operations

Identify every operation in the task that can spend money, consume credits or tokens, change external state, modify persistent data, publish, send messages, create infrastructure, start long-running resources or expose private information. For each significant one, copy `templates/execution-plan.md` to `docs/aecs/execution-plan-<slug>.md` and fill these fields (Spec §17):

```
# Execution plan — <operation>
Status: Proposed
1.  Business purpose:
2.  Requested scope:
3.  Approved targets:            (exact list or query; nothing else)
4.  Existing completed work:     (with evidence source)
5.  Missing work:
6.  Estimated number of operations:
7.  Maximum number of attempts:
8.  Maximum financial cost:      (with the pricing source and its evidence kind)
9.  Rate limits:
10. Protected balance or operating reserve:
11. Retry policy:                (which errors are safe to retry, and how)
12. Stop conditions:             (cost reached, error rate, reserve, divergence)
13. Expected outputs:
14. Required evidence:           (what is preserved per attempt)
15. Recovery procedure:
Approval: <who, when, exact scope approved>
Attempt log: <path to append-only record>
Reconciliation: <actual operations, actual cost, differences>
```

Enforce the limits in code or configuration where practical (maximum count, cost ceiling, target allow-list, dry-run default). A written limit is an instruction, not a control.

## 4. Execute in this order

Existing evidence → identify missing operations → estimate maximum cost → obtain scoped approval → validate prerequisites → record attempt → perform operation → preserve response → validate outcome → reconcile actual cost → publish confirmed results.

Why the order matters:
- Checking existing evidence first avoids paying twice for work already done.
- Recording the attempt before performing it means a crash mid-call still leaves a trace to reconcile.
- Preserving the raw response keeps the only proof of what the provider did.
- Publishing only confirmed results stops a partial or failed run from being reported as done.

Rules during execution:
- Never assume that a timeout means the operation did not occur. Mark the attempt uncertain and reconcile it (query the provider, check by idempotency key, inspect the target) before any further action.
- Never automatically retry an uncertain paid or irreversible action unless the integration provides a verified safe mechanism, such as a provider-supported idempotency key you have confirmed in its documentation and tested.
- Never expand scope. An approval for scope A does not cover scope B, even if B is smaller, similar or "obviously fine". Stop and request a new approval.
- Stop when any stop condition is met, record why, and report.

## 5. Govern data and identifiers (Spec §18)

Where the operation reads, writes or transforms data, record in the plan, as applicable: source ownership, data classification, authorised acquisition method, raw data retention, original evidence, provenance, validation and normalisation rules, canonical contracts, identifier semantics, duplicate handling, conflict resolution, transaction boundaries, recovery requirements, retention and deletion, privacy obligations.

Treat these identifier kinds as distinct; they are not interchangeable:

| Kind | Example meaning |
|------|-----------------|
| Source identifier | The key a source system gave a record |
| Content fingerprint | A hash of content, identical for identical content from different sources |
| Database identifier | The project's own primary key |
| Business entity identifier | The real-world thing (a customer, an order) across systems |
| External provider identifier | The key a third-party service returned for an object it holds |
| Derived analytical identifier | A key computed for reporting or grouping |

Never merge, join or deduplicate across kinds by assumption. Two records sharing a fingerprint are not necessarily the same business entity. State the matching rule, and treat identity matching as a business rule to verify with `/ai-engineering:architecture-verification`.

Preserve original evidence where legally permitted and operationally appropriate. Do not silently change the meaning or format of shared data. Before changing a database schema, canonical model, shared event, public contract, persisted file format or identifier-generation rule, write a migration plan (forward steps, compatibility window, backfill, rollback, verification) and obtain approval; record significant ones as an ADR with `templates/architecture-decision.md`.

For any operation that can run more than once, check whether repeated execution produces duplicates, data loss or inconsistent results, and prefer deterministic transformations.

## 6. Gate MCP servers, hooks and plugins (Spec §13)

Availability of an integration is not a requirement to enable it. Prefer existing local CLI tools and native integrations when they meet the need. The mechanisms have different jobs:

| Mechanism | Responsibility |
|-----------|----------------|
| AGENTS.md | Persistent instructions |
| Skills | Specialised knowledge and workflows |
| Plugins | Packaging and distribution of capabilities |
| MCP | Standardised tool interoperability |
| Hooks | Automatic actions and enforcement points |
| Subagents | Bounded delegation of work |
| Structured outputs | Predictable machine-readable results |
| Permissions | Operational access controls |
| ADRs | Persistent architectural reasoning |
| CI/CD | Independent quality gates |

Before recommending an MCP server or automatic hook, evaluate and record: business purpose, existing alternatives, publisher, original source repository, maintenance status, release integrity, version compatibility, required permissions, accessible files and resources, network access, data transmitted, credential handling, execution privileges, failure behaviour, operating cost, and removal and rollback procedure.

Then:
- Use least privilege; prefer read-only capabilities.
- Obtain approval before enabling any persistent MCP server, automatic hook, remote integration or executable plugin.
- Never put credentials, private source records or environment secrets inside a plugin or its configuration.
- Create only configuration the target client supports, validated against its official schema and version. Do not write placeholder MCP or hook configuration that does not work; it looks like a control and is not one.

## 7. Write the AGENTS.md permissions section

Fill section 12 of `templates/AGENTS.md` (External operations, permissions and cost controls) for the project with:
- The project-specific autonomous list and approval-required list, derived from step 1 and adjusted for this project's real systems (name system categories, never secrets or hostnames of production credentials).
- The execution sequence from step 4.
- Where execution plans live (`docs/aecs/execution-plan-<slug>.md`) and where attempt logs live.
- Protected reserves and default cost ceilings, if the user has set any.
- Which controls are programmatic (hooks, CI gates, permission settings) and which are instructions only.

# Business rules

- Access to investigate is not authority to execute.
- Approval is scoped: target, operation, count, cost. Nothing carries over to a different scope.
- A timeout is an unknown outcome, not a failure.
- Implemented, Tested and Verified are different states; an operation is Verified only after its outcome was validated and its cost reconciled.

# Constraints

- Do not read secrets, credential files or environment secrets to plan an operation; ask the user for the facts you need.
- Do not run unknown installation or lifecycle scripts.
- Do not use live accounts, production records, real customers or paid services for ordinary automated tests.
- Do not perform any approval-required action from step 1 without approval first.

# Negative cases

- **Timeout on a paid call.** Do not retry. Mark the attempt uncertain, preserve whatever response or error exists, reconcile with the provider by idempotency key or by inspecting the target, then decide with the user. Retrying blindly risks paying twice.
- **Approval for scope A used for scope B.** For example, approval to reprocess 200 failed records in one region does not cover the same job in another region or for all records. Stop, write the new scope into the plan, request approval.
- **A "harmless" hook that posts externally.** A hook that sends build summaries to a chat service transmits project information externally and runs automatically. It needs the full §13 evaluation and approval, regardless of how small it looks.
- **Identifiers merged by assumption.** A request to join records on matching external provider IDs and database IDs, or to dedupe by content fingerprint as if it were business identity, is refused until the matching rule is stated, verified and, if it changes shared data, covered by a migration plan.
- **"Just re-run the import."** Check completed work first; rerunning without an idempotency check can create duplicates.
- **Placeholder MCP configuration "to fill in later".** Do not create it.

# Verification

- Each significant external operation has a plan with all fifteen fields filled or marked Not Applicable with a reason.
- The plan records an approval whose scope matches what was executed.
- The attempt log has one entry per attempt, written before each call, with the preserved response or the uncertain marker.
- Reconciliation compares actual operations and cost with the plan's maxima.
- Any MCP server, hook or plugin recommendation has all sixteen evaluation points recorded and an approval before enabling.

# Expected output

- `docs/aecs/execution-plan-<slug>.md` for each significant external operation, using the structure in step 3.
- Approval requests in the nine-point format, grouped.
- The External operations, permissions and cost controls section of the project's AGENTS.md, based on `templates/AGENTS.md`.
- Migration plans or ADRs (`templates/architecture-decision.md`) for schema, contract, format or identifier changes.

# Completion criteria

- [ ] Every action in the task classified as autonomous or approval-required.
- [ ] Approval obtained, in the nine-point format, for every approval-required action performed; refused or pending items listed as Blocked.
- [ ] Execution plan written before any significant external operation, with limits enforced programmatically where practical.
- [ ] No uncertain paid or irreversible action retried without a verified safe mechanism.
- [ ] Executed scope equals approved scope.
- [ ] Actual cost reconciled and only confirmed results published.
- [ ] Identifier kinds kept distinct; migration plans exist for any shared data change.
- [ ] AGENTS.md permissions section written or updated.
