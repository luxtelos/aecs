---
name: context-handover
description: Produces or updates `docs/HANDOVER.md` from `templates/handover.md` so the next session can resume safely, and reads it at the start of a resumed session, rechecking critical state before acting. Also defines the contract for delegating work to sub-agents. Use it whenever someone says "write a handover", "save where we are", "we'll continue tomorrow", "pick up where we left off", "resume", "what was I doing", "the context is getting long", "hand this to another agent", "split this across agents", or when a session ends with work unfinished, external actions taken or decisions pending. Do not use it for the final bootstrap report (use aecs-bootstrap), for newcomer documentation (use developer-onboarding), or for planning a paid or irreversible operation (use operational-safety; record its outcome here afterwards).
---

# Purpose

Keep work continuous across conversations, agents and people without trusting memory. The handover is a short map of where things stand: what was decided, what was done and proven, what must not be done again, and the one next step that is safe. It is a navigation aid, not evidence; the code, tests and receipts are the evidence (Spec §21). The same discipline applies when handing work to sub-agents in one session (Spec §20).

# When to use this skill

At the end of a session:
- work is unfinished and will continue later;
- external actions were executed (messages sent, records written, credits spent, resources created);
- decisions are open or approvals are pending.

At the start of a session:
- a `docs/HANDOVER.md` exists, or the user says "continue", "resume" or "where were we".

During a session:
- you are about to delegate part of the work to another agent.

Do not use it for:
- The bootstrap's final report: `aecs-bootstrap` (`docs/aecs/engineering-assessment.md`).
- Teaching a newcomer the codebase: `developer-onboarding`.
- Deciding whether a costly action may run: `operational-safety`. Record its outcome here.

# Required context

- `AGENTS.md` section 16 (the project's handover rule), and section 12 (approval boundaries).
- `templates/handover.md` (plugin root).
- The existing `docs/HANDOVER.md`, if any.

# Inputs

- This session's work: changed files (`git status`, `git diff --stat`), commands run and their results, approvals given, external actions and their receipts.
- The current commit (`git rev-parse HEAD`) and branch.

# Procedure

## A. Writing or updating a handover (end of session)

1. Copy `templates/handover.md` to `docs/HANDOVER.md`, or update the existing file in place. Fill the header with date and time including time zone, who wrote it, and the current commit.
2. **Current objective**: one sentence.
3. **Confirmed business decisions**: only those the user actually confirmed, with where and when. Your own assumptions go under Open decisions.
4. **Approved scope**: what is allowed, and what needs new approval.
5. **Completed work**: each item with evidence (file, test name, command). Use the status vocabulary: Implemented, Tested and Verified are different claims.
6. **Changed files**: from `git status`, with whether each was reviewed.
7. **Verification performed**: command, scope, result, failures, skipped, remaining risk. Summarise; do not paste raw logs.
8. **Blockers, open decisions, remaining tasks**: short, each with who or what unblocks it.
9. **External actions already executed**: every action that changed something outside the repository, with target, time, receipt (identifier, response reference, log line) and actual cost. If an outcome is uncertain (for example a timeout), say so; a timeout does not mean the action did not happen (Spec §17).
10. **Actions that must not be repeated**: anything non-idempotent already done (a message sent, a payment made, a migration run), and why.
11. **Next safe action**: exactly one step that is safe without new approval. If nothing is safe, say what approval is needed.
12. Keep it short; aim for one screen. Link to detail instead of copying it.

## B. Resuming from a handover (start of session)

1. Read `AGENTS.md`, then `docs/HANDOVER.md`.
2. Compare the handover's commit with the current one (`git log --oneline <handover-commit>..HEAD`). New commits mean the handover may be stale; read what changed.
3. Before any costly, destructive or irreversible action, recheck the state it depends on directly: the record exists or not, the job finished or not, the balance, the deployed version. Do not act on "done" or "not done" from the handover alone.
4. Treat "Actions that must not be repeated" as binding until you have checked the real state.
5. Confirm or replace the next safe action, then proceed.

## C. Delegating to other agents (Spec §20)

Use multiple agents only if the client supports them and the work splits into independent parts. Prefer a single agent for straightforward tasks; coordination has a cost.

For each delegated task, write a brief that states:

| Field | Content |
|-------|---------|
| Objective | The one outcome expected |
| Context | Only what this task needs: relevant files, decisions, links |
| Scope | What is in and out |
| Allowed files | The files or folders this agent may write |
| Prohibited actions | Approval-gated actions, other agents' files, anything outside scope |
| Expected output | Exact artefact or report format |
| Verification | How the agent proves its result |

Rules:
- No two agents get write access to the same file.
- Do not duplicate an investigation another agent already owns.
- A delegated agent never gets broader permissions than the coordinator.
- Do not send private project information to unapproved external agents or services.
- The coordinator resolves contradictions, reviews findings, checks integration, runs final validation and reports the consolidated result. Delegation does not transfer responsibility.

## D. Token hygiene (Spec §21)

Prefer: durable rules in `AGENTS.md`; procedures in skills; background in reference docs; targeted search and partial reads over loading whole files; structured summaries over raw logs; links to evidence over duplicated text; small bounded tasks.

Avoid: loading irrelevant files; restating what is already established; pasting dependency trees or long logs; putting sensitive data in summaries; storing temporary logs in instruction files; writing documents nobody will maintain.

# Constraints

- Never write secrets, tokens, passwords, personal data or customer records into the handover. Refer to where a credential is managed, never its value.
- Do not claim an external action happened without a receipt, or did not happen without checking.
- Do not commit the handover unless commits are requested.

# Negative cases

| Situation | What to do |
|-----------|------------|
| Handover says "deployed" (or "sent", "paid", "migrated") but gives no receipt | Treat the state as Unknown. Check the real system read-only if you can; otherwise ask. Do not redo the action and do not build on it until confirmed. |
| Handover is older than repository HEAD | Read the commits since its recorded commit, note what changed, and update the handover before relying on it. If it has no commit recorded, treat all of its claims as needing a recheck. |
| Handover contains secrets | Do not repeat or use them. Remove the values from the file, tell the user which secret was exposed and where so they can rotate it, and note that it may persist in version history. |
| Handover conflicts with code or tests | The code and test results win for current state. Record the conflict and correct the handover. |
| Two delegated agents report contradictory findings | The coordinator checks the evidence directly and records which finding holds and why. |

# Verification

- Every completed item and external action has evidence or is explicitly marked Unknown.
- The recorded commit matches `git rev-parse HEAD` at writing time.
- A scan of the file finds no secret-like strings.
- There is exactly one next safe action, or a stated approval need.

# Expected output

`docs/HANDOVER.md`, filled from `templates/handover.md`. For delegation, a brief per agent with the seven fields above, kept in the conversation or in the handover if the delegation spans sessions.

# Completion criteria

- [ ] `docs/HANDOVER.md` exists, is current to HEAD, and contains every template section (empty ones say "none").
- [ ] External actions list receipts and actual cost; actions not to repeat are explicit.
- [ ] A single next safe action is stated.
- [ ] On resume, critical state was rechecked before any costly, destructive or irreversible action.
- [ ] Any delegation had a complete brief with non-overlapping write access, and the coordinator ran final validation.
