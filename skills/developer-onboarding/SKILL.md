---
name: developer-onboarding
description: Produces `docs/development/onboarding.md` (or improves the onboarding section of README.md), a guide that tells a newcomer where to start reading, how to run the project, how to follow one important business flow through the code file by file, how to make and verify a safe change, and how to use the project's AI skills. Use it whenever someone says "onboard a new developer", "how do I get started on this codebase", "explain this repo to a new joiner", "write a getting-started guide", "walk me through how a request flows through the code", or when a bootstrap reaches its final reporting phase. It consumes the outputs of project-discovery, business-flow, environment-bootstrap and agent-bootstrap rather than redoing them. Do not use it to make the environment work (use environment-bootstrap), to write agent rules (use agent-bootstrap), or to record mid-task state for the next session (use context-handover).
---

# Purpose

Let a newly onboarded developer, or a capable high-school student, navigate, run, test and change the application without the original authors in the room (Spec §25 item 13). The guide is short, concrete and checked against the code: every file it names exists and every command it shows has been run or is marked otherwise. It answers the six questions of Spec §24 part 12.

# When to use this skill

- A new person (human or agent) is about to work on the project.
- README explains what the product is but not how the code is organised.
- A bootstrap needs the "Developer onboarding" section of its final report.

Do not use it for:
- Getting setup commands to work: `environment-bootstrap`.
- Agent instructions and project skills: `agent-bootstrap`.
- Notes about unfinished work: `context-handover`.
- Mapping all business flows: `business-flow`. This skill traces one flow in depth.

# Required context

Read these first; they are your sources, not things to redo:
- `project-discovery` output: `docs/aecs/01-project-inventory.md` (repository map, components, entry points, and the documentation-location mapping if the project keeps docs elsewhere).
- `architecture-assessment` output, if present: `docs/architecture/overview.md`.
- `business-flow` output: `docs/business/workflows.md` with shorthand flows.
- `environment-bootstrap` output: `docs/development/setup.md` with Verified commands.
- `agent-bootstrap` output: `AGENTS.md` and `.claude/skills/`.
- `README.md` and any existing onboarding or contributing docs.

If one of these is missing, say so in the guide and either run the missing skill first or mark the affected section Unknown. Do not fill the gap with guesses.

# Inputs

- The four outputs above.
- The source tree, for the file-by-file trail.

# Procedure

1. **Pick one important business flow.** Choose a flow that is implemented (not planned), central to the product's purpose, and touches most layers: entry point, business logic, persistence. Prefer one with tests. Copy its shorthand line from `docs/business/workflows.md` exactly, in the form `Use case (status): Input → Business action → Observable result`.

2. **Trace it through the code.** Start at the entry point (route, command handler, message consumer, UI action, scheduled job) and follow the call path to where the result is stored or returned. For each hop, record:
   - file path and the function, class or symbol;
   - what that step does in business terms, in one line;
   - the test that covers it, if any.

   Read the code to confirm each hop; do not infer it from names. Stop at the last project-owned step (usually the repository or adapter that writes to storage). Five to ten hops is typical; collapse trivial pass-through layers into one line.

3. **Write "Where to start reading".** Three to six items in order, each with one line of why. Typically: README (what and why), `AGENTS.md` (rules), `docs/business/workflows.md` (what the system does), the architecture overview, then the domain module where business rules live.

4. **Write "How to run it".** Link to `docs/development/setup.md` and repeat only the three or four commands a newcomer needs first (install, run, test), with their status from that file. A command not marked Verified there is shown with its status, not as if it works.

5. **Write "How to make a safe change".** Use the traced flow as the example. Name a small, realistic change (for example adjusting a validation message or a boundary value), where it would go, which test to update or add first, and which rules from `AGENTS.md` apply (dependency direction, business-rule ownership, schema rules). Point out what needs approval first, from `AGENTS.md` section 12.

6. **Write "How to verify it".** The order from smallest to widest: the single relevant test, related tests, the full applicable suite, then format, static analysis and type checks. Explain the status vocabulary in one sentence: running a test makes the change Tested; it is Verified only when the evidence satisfies the acceptance criteria.

7. **Write "How to use the project AI skills".** List each project skill from `.claude/skills/` with one line on when to use it, plus how to invoke it in the client in use. Add: if skills do not load automatically, read the `SKILL.md` directly before the task. Mention `context-handover` for work that spans sessions.

8. **Check the guide against reality.** Every path exists; every symbol is found by search; every command's status matches `docs/development/setup.md`. Where README and code disagree, the code wins for "what it does now"; say so (see Negative cases).

9. **Write for the reader.** Plain English, short sentences, define each project term the first time (or link to the glossary). Accuracy is not traded for simplicity: a simplified sentence must still be true.

# Constraints

- Do not change application code while writing the guide.
- Do not include secrets, real customer data or production URLs with credentials. Use synthetic examples.
- Do not duplicate long content from README or setup docs; link to it.
- Do not present planned or partial behaviour as implemented; carry the status from `docs/business/workflows.md`.

# Negative cases

| Situation | What to do |
|-----------|------------|
| README contradicts the code | State which is true now, cite both (README line and code path), and say the guide follows the code. Recommend fixing README; fix it only if that is in scope. |
| No runnable entry point (library, or the app cannot start locally) | For a library, trace from the public API function a caller would use, and show how to exercise it through a test. For an app that cannot start, say so, link to the blocker in `docs/development/setup.md`, and trace from the entry point in code without claiming it runs. |
| The flow crosses an external service | Trace up to the project's port or adapter for that service (the interface the project owns), name the service, and stop there. Say that behaviour beyond it is external and how tests replace it (fake, stub, recorded fixture). Do not call the real service to demonstrate. |
| No implemented flow touches persistence | Pick the most important implemented flow and state where its result ends up (returned, displayed, emitted). |
| Earlier skill outputs are missing | Mark the dependent sections Unknown, name the skill that would fill them, and keep the rest of the guide. |

# Verification

- Run a search for every file path and symbol in the trail; all are found.
- Every command shown has the same status as in `docs/development/setup.md`.
- The flow's shorthand line matches `docs/business/workflows.md` word for word, including status.
- Every listed project skill exists at the stated path.
- A reader following the guide in order reaches a running test without needing anything not written in it or linked from it; anything that blocks this is stated.

# Expected output

`docs/development/onboarding.md`, or an "Onboarding" section in `README.md` if the project keeps docs there and the guide is short. Structure:

```markdown
# Onboarding

## 1. Where to start reading
## 2. How to run it
## 3. Follow one business flow through the code
<Use case (status): Input → Business action → Observable result>

| Step | File | Symbol | What happens (business terms) | Covered by test |
|------|------|--------|-------------------------------|-----------------|

## 4. How to make a safe change
## 5. How to verify it
## 6. How to use the project AI skills
```

Link the guide from `README.md` and from `AGENTS.md` section 8 or 14.

# Completion criteria

- [ ] All six questions of Spec §24 part 12 are answered, or a section is explicitly Unknown with the reason.
- [ ] The traced flow has its shorthand line and a file-by-file trail from entry point to persistence (or to an external port, stated).
- [ ] Every path, symbol and command in the guide was checked.
- [ ] Contradictions between docs and code are stated with citations.
- [ ] The guide is linked from README.
