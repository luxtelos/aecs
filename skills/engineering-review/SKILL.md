---
name: engineering-review
description: Produces either a 30-capability engineering maturity table scored 0/1/2/3/4/N/A/Unknown with evidence (section 4 of templates/engineering-assessment.md), or a change review of a diff or pull request against AECS naming, documentation and readability standards. Use it when someone asks to "assess engineering maturity", "score this repo", "how mature is our testing", "where are our gaps", "review this PR", "review my diff", "is this code readable", "check naming", "are the docstrings good enough", or before a handover or planning session that needs an honest baseline. Use change-review mode whenever an agent finishes a change and wants a self-review before reporting. Do not use it for architecture structure and dependency direction (use architecture-assessment), for requirement traceability (use requirements-engineering), for proving a change against acceptance criteria (use architecture-verification), or for permission and cost safety of external actions (use operational-safety).
---

# Purpose

Give an honest, evidence-backed picture of engineering quality, either for the whole repository or for one change. Maturity mode tells a team which capabilities are missing or fragile so they can fix the ones that carry real business risk. Change-review mode checks that a diff leaves the code easier, not harder, for the next developer to read. Both modes matter because inflated scores and vague review comments produce false confidence, which is worse than a known gap. See Spec §9 for maturity, Spec §16 for coding and documentation standards, and the overview §7 for documentation levels.

# When to use this skill

Use maturity mode when:

- A project is being bootstrapped or handed over and needs a baseline.
- Someone asks how mature, ready or healthy the engineering practice is.
- A team wants to choose the next improvements by risk.

Use change-review mode when:

- A diff, branch or pull request needs review for naming, documentation and readability.
- An agent has just made a change and should review it before reporting completion.

Do not use it when:

- The question is about module boundaries, layering or dependency direction. Use `/ai-engineering:architecture-assessment`.
- The question is whether requirements are traced to code and tests. Use `/ai-engineering:requirements-engineering`.
- The question is whether a specific change satisfies its acceptance criteria. Use `/ai-engineering:architecture-verification`.
- The question is whether an external action, spend or production write is safe. Use `/ai-engineering:operational-safety`.

# Required context

- The project's `AGENTS.md`, for its conventions. Project conventions override generic preferences where they are sound.
- For maturity mode, any outputs already produced by sibling skills: `docs/aecs/02-business-context.md`, `docs/business/workflows.md`, `docs/business/requirements.md`, `docs/architecture/overview.md`. Reuse their evidence rather than re-deriving it.
- For change-review mode, the diff and enough surrounding code to understand each changed function.

Terms used here:

- **Maturity score**: an ordinal rating of one capability. Ordinal means 3 is better than 2, but not "one more unit" of anything; scores cannot be meaningfully averaged.
- **Evidence**: a file, symbol, command output, test result or document you actually inspected.
- **Pre-existing issue**: a problem present before the change under review. **Introduced issue**: a problem the change creates or makes worse.

# Inputs

- Maturity mode: the repository, read only; documentation; CI configuration; test, lint and type-check commands that are already approved for the project.
- Change-review mode: a diff (`git diff`, a patch file, or a pull request reference) and the base revision.

# Procedure — maturity mode

1. **Prepare the table.** Use section 4 of `templates/engineering-assessment.md`. Keep all thirty capability rows in the template's order: business documentation, functional requirements, requirement traceability, architecture, module boundaries, naming and readability, developer onboarding, dependency management, build reproducibility, environment setup, unit testing, integration testing, contract testing, business-rule verification, failure and recovery testing, static analysis, type safety, data integrity, security, privacy, configuration management, external operation safety, observability, deployment readiness, cost controls, agent instructions, agent skills, AI tool permissions, AI verification practices, cross-session continuity.

2. **Gather evidence per capability.** For each row, find concrete artefacts: documents, configuration, test suites, CI jobs, lint rules, lockfiles, runbooks, agent instruction files. Run only checks that are offline, non-destructive and already part of the project; obtain approval first for anything that installs tools, uses the network, touches live systems or spends money (Spec §2).

3. **Score with the exact scale.** Use only these values:
   - 0 — Missing.
   - 1 — Informal or inconsistent.
   - 2 — Defined but incomplete.
   - 3 — Implemented and repeatable.
   - 4 — Independently verified.
   - N/A — Not applicable.
   - Unknown — Insufficient evidence.

   Score what the evidence shows, not what is plausible. A test suite you did not run supports "exists" but not "repeatable". A 4 requires verification by something independent of the author: CI, a second reviewer, an external audit or an automated check that would fail on regression.

4. **Fill every column.** For each row write `Capability | Score | Evidence | Gap | Recommendation | Priority`. Evidence cites files or command output. Gap says what is missing for the next level. Recommendation is the smallest useful step. Priority reflects business risk and developer value.

5. **Prioritise by risk, not score.** Rank recommendations by the harm the gap could cause (lost money, corrupted data, privacy exposure, blocked delivery) and by how much it helps developers. Raising a 1 to a 2 in a low-risk area is worth less than moving external operation safety from 2 to 3 on a system that sends payments. Do not chase a higher total.

6. **Handle aggregates carefully.** The template states that no aggregate is given. If the user asks for one, give it only with its limitation stated next to it: the scale is ordinal, capabilities are not equally weighted, and N/A and Unknown rows are excluded, so the number hides exactly the gaps that matter.

# Procedure — change-review mode

1. **Establish the baseline.** Identify the base revision and read the changed functions in full, not only the changed lines. Why: you need to know what was already there to separate pre-existing issues from introduced ones.

2. **Check names against Spec §16.** Flag vague names introduced by the change when a more precise business name exists: `process`, `handle`, `manage`, `perform`, `execute`, `prepare`, `preserve`, `reserve`, `ticket`, `data`, `result`. Suggest a name that says what business thing happens, in the project's naming style. For example `process_payment` might become `check_payment_eligibility` or `record_settlement_attempt`, depending on what the code actually does.

3. **Respect conventions.** Do not ask to rename standard library functions, framework conventions or well-understood domain terms, even when they appear in the vague list. A web framework's `handle` method, a test framework's `setUp`, a queue library's `process` callback, or a domain where "ticket" is the real business noun are all correct as they are.

4. **Check documentation at three levels** (overview §7), using the language's native documentation conventions:
   - Module: a short purpose and its business responsibility and boundary.
   - Function: behaviour, non-obvious inputs and return values, side effects, and expected error or rejection conditions.
   - Business flow: why the operation exists and how it contributes to the workflow.
   Ask for documentation where a reader would otherwise have to guess. Do not ask for comments that repeat the syntax or narrate obvious assignments.

5. **Check flow comments.** For non-obvious business operations, look for a concise flow comment in the form `Input → Action → Result`, for example `Saved invoices → identify unpaid balances → calculate outstanding amount`. Check that comments near tricky code explain why: why another module is called, why a value is checked, why an operation is skipped, why ordering matters.

6. **Apply the top-to-bottom test.** Read the main changed file as a new developer would, from top to bottom. Can you relate each important function to its business use case without jumping through unrelated modules? If not, say where you got lost and what would fix it.

7. **Classify each finding.** Mark it Introduced (created or worsened by this change) or Pre-existing (already present). Introduced issues are the author's to fix in this change. Pre-existing issues are reported separately as follow-ups and must not block the change unless the change makes them materially riskier.

8. **Rank by business risk.** Order findings by what could go wrong for the business if a future developer misreads the code, not by count or by how easy they are to fix.

# Business rules

- Scores use exactly 0, 1, 2, 3, 4, N/A and Unknown.
- Status words, where used, come from the AECS vocabulary: Proposed, Observed, Implemented, Tested, Verified, Formally Proved, Blocked, Unknown, Not Applicable.
- A test that exists is not a test that was executed.
- Every score and every finding cites evidence.

# Constraints

- Do not inflate scores to be encouraging. Do not deflate them to look rigorous.
- Do not present an aggregate score without stating its limitations.
- Do not change code during a maturity review. In change-review mode, suggest edits; apply them only if the user asked for fixes.
- Do not post review comments to a pull request or any external system unless the user asked for that; obtain approval first.
- Do not read secrets or real credential files to score security or configuration; inspect templates, ignore rules and the code that loads them.
- Do not run unknown scripts to gather evidence.

# Negative cases

- **Evidence is missing** (you could not see CI, the tests did not run, the document is behind access you do not have). Score Unknown, not 0, and say what evidence would settle it. 0 claims the capability is absent; Unknown claims you could not tell. Confusing them misleads planning.
- **The capability does not apply** (cost controls for a project with no paid services, contract testing for a program with no external interfaces). Score N/A with a one-line reason. Do not score 0 for something the project does not need.
- **Tempted to rename a framework convention.** Leave it. Renaming `handle`, `execute` or `process` where a framework requires or strongly expects that name breaks the framework contract or surprises every reader who knows it.
- **The diff is huge or mixes unrelated changes.** Review what you can, say which parts you did not review, and recommend splitting the change. Do not imply full coverage.
- **The user wants a single number.** Provide it only with the limitation statement from maturity step 6, and still show the table.

# Verification

- Maturity mode: all thirty rows present, every score is one of the seven allowed values, every non-N/A row cites evidence that exists, no row is scored 3 or 4 on the basis of an unexecuted test or an unread document.
- Change-review mode: every finding names a file and line, carries an Introduced or Pre-existing label, and gives a concrete suggestion; no finding asks to rename a framework or standard-library convention.

# Expected output

- Maturity mode: section 4 of the engineering assessment, filled from `templates/engineering-assessment.md`. Write it to `docs/aecs/engineering-assessment.md`, or into the project's existing assessment report if one is already there (for example one started by `/ai-engineering:aecs-bootstrap`). Keep the sentence about aggregate scores.
- Change-review mode: a review with three parts, delivered in the conversation (or written to a file the user names):
  1. Summary: what the change does, in one line, and an overall readability verdict in words, not a number.
  2. Introduced issues, ranked by business risk, each with file, line, problem and suggested fix.
  3. Pre-existing issues noticed, listed as follow-ups.

# Completion criteria

- [ ] The correct mode was chosen and stated.
- [ ] Maturity mode: thirty rows, exact scale, evidence for each, risk-based priorities, no unqualified aggregate.
- [ ] Change-review mode: names, three documentation levels, flow comments and the top-to-bottom test were all checked.
- [ ] Unknown and N/A were used where evidence was missing or the capability did not apply, not 0.
- [ ] Introduced and pre-existing issues are separated.
- [ ] No code changes were made unless the user asked for fixes.
