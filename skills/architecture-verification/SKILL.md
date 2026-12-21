---
name: architecture-verification
description: Produces a filled verification plan at docs/verification/<change-slug>.md that classifies a proposed change into three assurance pillars (structure and effects, business rules, orchestration), picks the smallest checking mechanism per risk, runs checks against the proposed rule before implementation, and records test evidence afterwards. Use it before changing behaviour, and reach for it on any change touching eligibility, approval, rejection, limits, pricing, payments, identity matching, access control, state transitions, retries, replay, idempotency, migrations, generated code, config schemas or declared side effects; also on "how do we prove this rule", "write a test plan", "is this verified", "add property tests" or "evaluate this verification tool". Do not use it to run paid or external operations (use operational-safety), for whole-system structure reviews (architecture-assessment), for reviewing a finished diff (engineering-review) or for writing requirements (requirements-engineering).
---

# Purpose

Decide, before any code changes, what evidence a change needs and how strong that evidence must be, then collect it. The plan exists because agents tend to report "tests pass" as if it meant "the rule is correct". This skill separates what was proved, what was tested and what is still assumed, so a reviewer can see exactly how much trust each claim deserves (Spec §14, §19).

# When to use this skill

Use it when:
- A change adds or alters a business decision: eligibility, approval, rejection, limits, constraints, state transitions, identity matching, access rules, data consistency.
- A change produces or consumes machine-readable structure: generated code, configuration, policies, schemas, typed workflows, declared side effects.
- A change spans several dependent steps, paid or external actions, database mutations, retries, recovery, audit trails or replay.
- Someone asks to evaluate a verification tool, a formal method or a new testing framework.
- Someone asks whether a change is "verified", "proved" or "safe to ship".

Do not use it when:
- The change is cosmetic, a pure rename with type-checked call sites, or documentation only. Record "Not applicable" in the change notes and move on; a plan for every typo adds noise that hides real risk.
- The work is executing a paid or external operation. Use `/ai-engineering:operational-safety`, which this skill relies on for Pillar C approvals.
- The question is overall architecture fitness. Use `/ai-engineering:architecture-assessment`.
- The code is already written and needs a review. Use `/ai-engineering:engineering-review`, which reads the plan this skill produces.
- Rules are still undefined. Use `/ai-engineering:requirements-engineering` or `/ai-engineering:business-flow` first; you cannot verify a rule nobody has stated.

# Required context

- AGENTS.md, especially testing requirements, business rule ownership and external operations sections.
- The functional requirements and acceptance criteria that the change serves (output of `/ai-engineering:requirements-engineering`).
- The business flow in shorthand: `Use case (status): Input → Business action → Observable result` (output of `/ai-engineering:business-flow`).
- Existing ADRs that constrain the affected module.
- The project's existing test, type-check, lint and schema-validation commands (output of `/ai-engineering:project-discovery` or `/ai-engineering:environment-bootstrap`).

## Key terms

- **Pillar A, structure and effects**: is the artefact well formed, correctly typed, and does it only cause the side effects it declares?
- **Pillar B, business rule verification**: does the decision logic produce the right answer for every relevant input?
- **Pillar C, orchestration and execution**: do multi-step and external actions behave safely under denial, retry, failure and replay?
- **Assurance level**: how much a piece of evidence establishes. The ladder, strongest first:
  1. Static proof: a property holds for all inputs under stated assumptions, shown without running the code.
  2. Exhaustive finite-domain test: every input in a small, fully enumerated domain was executed.
  3. Property-based test: many generated inputs satisfied a stated property; absence of a counterexample, not proof.
  4. Runtime validation: the running system rejects bad inputs or states when they occur; protects production but proves nothing in advance.
  5. Example-based test: specific hand-picked cases behave as expected.
  6. Unproved: an assumption with no evidence yet.

  Runtime validation and property-based testing answer different questions, so treat the ladder as a guide to strength, not a strict ranking for every rule. Read [references/verification.md](references/verification.md) for what each level does and does not establish.

# Inputs

- The proposed change: a requirement ID, issue, or a plain description from the user.
- The modules and files it will touch.
- `templates/verification-plan.md` from the plugin root.

# Procedure

1. **Name the change.** Pick a short kebab-case slug, for example `refund-limit-per-day`. Copy `templates/verification-plan.md` to `docs/verification/<change-slug>.md` in the target project. Fill the change summary: business flow, requirement IDs, change type and risk if wrong. If the business flow or requirement is missing, mark the plan Blocked and say what is needed; verifying an unstated rule produces false confidence.

2. **Classify into pillars.** For each pillar answer Yes or No with a reason. A change may need zero, one, two or three pillars. Use these questions:
   - A: Does it produce or change generated code, configuration, schemas, policies, typed workflows or declared side effects?
   - B: Does it contain a precise decision (eligibility, approval, rejection, identity match, limit, transaction constraint, state transition, consistency rule, access restriction)?
   - C: Does it involve multiple dependent steps, paid or external actions, database mutations, retries, recovery, approvals, audit trails, replay or long-running work?

   If all three are No, record that with the reason and stop. That is a valid outcome.

3. **Choose the smallest mechanism per risk.** Start with the project's native tooling: its compiler, type checker, schema validator, existing test framework, contract system. Escalate only when the native tool cannot express the risk. Do not translate ordinary application code into extra languages to verify it (Spec §14); each translation is a second implementation that can drift.
   - Pillar A: read [references/syntax.md](references/syntax.md) when the change has structural or effect risk.
   - Pillar B: read [references/verification.md](references/verification.md) when the change contains a business decision.
   - Pillar C: read [references/orchestration.md](references/orchestration.md) when the change has multi-step, retry or external-action risk.
   - New tool: read [references/tool-evaluation.md](references/tool-evaluation.md) before proposing any specialised verification tool, including Edict, Vera or Boruna. Installing a new third-party verification tool needs approval first (Spec §2).

4. **Write the rule as an independent model (Pillar B).** In the plan, state inputs, preconditions, postconditions and invariants in a few lines, separate from the implementation. List valid, invalid and boundary examples and at least one deliberately wrong implementation the checks must catch. The model is the yardstick; if it is derived from the code, it will agree with the code's bugs.

5. **Run checks against the proposed rule before implementing.** Write the tests, properties, schemas or models first and run them against the model or a minimal reference implementation. Confirm that negative cases fail as expected and that the deliberately wrong implementation is detected. A check that cannot fail is not evidence. Record each result as Passed, Failed, Blocked, Not applicable or Unproved.

6. **Handle missing tools honestly.** If a required tool is unavailable, describe the alternative and what it cannot establish. Do not silently substitute a weaker method for a required one; obtain approval before replacing a mandatory check (Spec §2, §14).

7. **Implement** the approved change, or hand the plan to whoever implements it.

8. **Run equivalent examples against the native code.** After implementation, run the same valid, invalid, boundary and wrong-implementation cases against the real application code and its test suite. Follow the test order below and fill the Post-implementation section of the plan.

9. **Fill the summary table** with one row per applicable pillar check: `Business flow | Rule | Tool | Version | Positive case | Negative case | Result | Remaining limitations`. Every row names its limitation; "none" is almost never true.

10. **Report status** in the change notes or handover using the engineering status vocabulary: Proposed, Observed, Implemented, Tested, Verified, Formally Proved, Blocked, Unknown, Not Applicable. Use Verified only when the evidence meets the acceptance criteria. Use Formally Proved only for a precise property proved statically under stated assumptions, and name those assumptions.

## Testing strategy (Spec §19)

Use the project's existing testing conventions. For a significant business rule, cover all ten:

1. Expected successful behaviour.
2. Expected rejection behaviour.
3. Boundary values.
4. Missing values.
5. Conflicting evidence.
6. Repeated execution.
7. Previously completed work.
8. Partial failure.
9. Recovery.
10. Unexpected external behaviour.

Mark any that do not apply as Not applicable with a reason rather than omitting them.

Run tests in this order, because a fast, narrow failure is cheaper to diagnose than a broad one:

1. The smallest relevant test.
2. Related integration tests.
3. The broader applicable suite.
4. Applicable static checks (type checker, linter, architecture checks).
5. Verify actual output where possible, not only exit codes.

Record every run:

| Command | Scope | Result | Failures | Skipped checks | Remaining risks |
|---------|-------|--------|----------|----------------|-----------------|
| `<exact command>` | <unit / integration / suite / static> | Passed / Failed / Blocked | <count and names> | <what did not run and why> | <what this run does not cover> |

Rules for test evidence:
- Use synthetic data and isolated local environments. Never use live accounts, production records, real customers or paid services in ordinary automated tests.
- Never remove meaningful tests, loosen assertions or widen tolerances to obtain a pass. If a test is wrong, say why and get agreement before changing it.
- Run the suite before your change when practical, so pre-existing failures are recorded separately from failures your change introduced. Do not silently fix unrelated failures; list them.

# Business rules

- Never represent runtime testing as a static proof. A passing property test or a runtime assertion is not "proved".
- A baseline demonstration is not verification of every future change. A tool shown working on one rule says nothing about the next rule; each change gets its own checks.
- Static proofs do not establish complete production correctness: they hold only for the modelled property under stated assumptions.
- Valid rule structure does not guarantee correct business meaning. Pillar A passing does not discharge Pillar B.
- Successful execution does not guarantee deterministic replay. Pillar C needs its own evidence.
- Implemented, Tested and Verified are different states and are never reported as equivalent.

# Constraints

- Do not install verification tools, global software or new dependencies without approval (Spec §2). Read [references/tool-evaluation.md](references/tool-evaluation.md) first.
- Do not run checks that call live external services or spend credits; route those through `/ai-engineering:operational-safety`.
- Do not paste real customer or production data into examples or fixtures.
- Keep specialised tools (Edict, Vera, Boruna or others) in an isolated proof-of-concept location, pinned, and out of production dependencies.

# Negative cases

- **"All tests pass, mark it proved."** Refuse the word proved. Report Tested or Verified with the assurance level actually achieved.
- **Plan written after the code.** Still write it, but say so in the plan and treat the model with suspicion; check that the deliberately wrong implementation is caught.
- **Property test with no failing counterexample possible** (for example, the property restates the implementation). Mark the row Unproved and rewrite the property from the independent model.
- **Required tool unavailable.** Mark Blocked, describe the alternative and its limits, ask for approval before substituting.
- **Pre-existing failing tests.** Record them in their own rows as pre-existing; do not count them as introduced and do not silently fix them.
- **Request to delete a failing test to get green.** Decline; explain which rule the test protects.

# Verification

- The plan file exists at `docs/verification/<change-slug>.md` and was created before implementation (check file history or note when it was not).
- Each applicable pillar has at least one positive and one negative case with a recorded result.
- Pillar B includes a deliberately wrong implementation and evidence it was detected.
- The Post-implementation section lists exact commands, scope and results run against native code.
- The assurance level stated matches the mechanism used (no example test labelled as proof).

# Expected output

- `docs/verification/<change-slug>.md`, filled from `templates/verification-plan.md`.
- Tests, properties, schemas or models added to the project's normal test locations.
- A test record table (Command | Scope | Result | Failures | Skipped checks | Remaining risks) in the plan's Post-implementation section.

# Completion criteria

- [ ] Pillars classified with reasons, including explicit No answers.
- [ ] Smallest native mechanism chosen per risk; any specialised tool has passed [references/tool-evaluation.md](references/tool-evaluation.md) and has approval.
- [ ] Checks ran against the proposed rule before implementation, and negative cases failed as expected.
- [ ] Equivalent examples ran against the native implementation after the change.
- [ ] The ten significant-rule cases are covered or marked Not applicable with a reason.
- [ ] Every summary row has a result from Passed, Failed, Blocked, Not applicable, Unproved and a stated limitation.
- [ ] Pre-existing failures are listed separately from new ones.
- [ ] Final status uses the AECS vocabulary and does not claim more than the evidence shows.
