# AECS final report format

Purpose: guidance for each of the 13 sections of the Spec §24 report, saying what counts as evidence and which phrases are not allowed. The skeleton is `templates/engineering-assessment.md`; write to `docs/aecs/engineering-assessment.md`.

## Rules for the whole report

- **Evidence** means one of: a file path (with line or symbol where useful), a command with its result, a test name with its run result, or a document. Anything else is an opinion and is labelled Proposed or Unknown.
- **Status words** are exactly: Proposed, Observed, Implemented, Tested, Verified, Formally Proved, Blocked, Unknown, Not Applicable. Implemented is not Tested; Tested is not Verified; a formal proof of a model is not a proof of the production code.
- **Maturity scores** are exactly: 0 Missing, 1 Informal, 2 Defined but incomplete, 3 Implemented and repeatable, 4 Independently verified, N/A, Unknown. No aggregate score.
- **Forbidden without evidence:** "verified", "tested", "works", "passes", "secure", "production-ready", "fully covered", "compliant". Each needs a command, test run or document beside it.
- **Forbidden always:** "should work", "probably fine", "looks good", "seems to", "best practice" as a justification, "all tests pass" without counts, and any secret value, credential, personal data or private hostname.
- Keep it concise. Point to the detailed docs instead of repeating them.

## Section guidance

**1. Executive summary.** One line on what the project does in business terms; stage (prototype, MVP, production, maintenance) with the evidence that shows it; two or three strengths and risks, each traceable to a later section; the readiness verdict from section 13. Forbidden: a verdict that section 9 does not support.

**2. Business understanding.** Objective, actors, capabilities, rules; flows in `Use case (status): Input → Business action → Observable result` form, or a link to `docs/business/workflows.md`. Confirmed and unresolved requirements listed separately. Evidence: code paths, docs, or the user's statement. Forbidden: presenting an inferred rule as confirmed.

**3. Current architecture.** Components, dependency direction, interfaces, infrastructure, a Mermaid diagram, issues with file evidence. Forbidden: architecture described from the README alone when the code says otherwise; "clean architecture" or similar labels without the dependency evidence.

**4. Engineering maturity.** Table columns: capability, score, evidence, gap, recommendation, priority. Evidence is a path or command per row. Forbidden: scores above 2 without an executed check; test files counted as testing without a run.

**5. Development environment.** Tool table with required and installed versions and the command that read each version. Verified commands for setup, build, local run, test, format, static analysis, each with the date run. A command not run is Blocked or Proposed, not listed as verified. Forbidden: commands copied from docs and reported as working.

**6. AI engineering setup.** Existing instructions found; constitution created or updated; skills created or updated (paths); plugin compatibility; MCP and hook recommendations marked Proposed unless approved and enabled; tool permission boundaries with a pointer to the AGENTS.md section. Forbidden: claiming a written rule is enforced when no check, hook or CI job backs it.

**7. Architecture verification.** One row per pillar: applicable or Not Applicable with reason, selected mechanism, evidence, status, limitations. Forbidden: Verified or Formally Proved without the command and the stated assumptions; omitting the limitation that a static proof does not establish production correctness.

**8. Changes performed.** Every file created or modified, its purpose, the change, and its behavioural impact (for docs and skills normally "none on the application"). Must match `git status` against the baseline. Forbidden: omitting a file the diff shows.

**9. Validation results.** One row per Spec §23 Phase 8 check: command or evidence, result, remaining gap. Forbidden: a check marked passed without a command; a skipped check left out instead of marked Blocked.

**10. Recommended next steps.** Prioritised rows with business value, effort and risk. Include refactors and features deferred during bootstrap. Forbidden: recommendations with no link to a gap in sections 3, 4 or 7.

**11. Decisions required from the user.** Only decisions the evidence cannot settle. Each with a recommendation, alternatives, and why it cannot be decided from evidence. Forbidden: asking what the repository already answers; padding with routine confirmations.

**12. Developer onboarding.** Where to start reading, how to run, one business flow traced through named files, how to make and verify a safe change, how to use the project skills. Link `docs/development/onboarding.md`. Forbidden: steps that were not run during Phase 4 or 8 presented as known to work.

**13. Readiness verdict.** Exactly one of: Ready for local development; Ready with documented limitations; Partially ready; Blocked. Add one line on why. Production readiness on a separate line, assessed on its own evidence or marked Unknown. Forbidden: inferring production readiness from local checks.

## Definition of done

After section 13, add the Spec §25 checklist from the skill's Completion criteria, each item ticked with its evidence or marked Blocked or Unknown with the reason.
