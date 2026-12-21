---
name: aecs-bootstrap
description: Produces a complete AECS bootstrap of a repository, ending in an evidence-based engineering assessment at docs/aecs/engineering-assessment.md plus business-flow, requirements, architecture, setup, verification, onboarding and handover docs, AGENTS.md and project-local agent skills, by running Spec §23 phases 0-9 and delegating each phase to the matching ai-engineering skill. Use it when the user says "bootstrap this repo", "run AECS", "set up AGENTS.md", "onboard AI agents to this project", "make this codebase agent-ready", "engineering assessment", "apply the engineering constitution", or opens an unfamiliar or empty repository and wants it ready for AI-assisted work. Not for a single-phase need; load the sibling instead: project-discovery for an inventory, business-flow for workflows, architecture-assessment for ADRs, environment-bootstrap for setup docs, agent-bootstrap to refresh only AGENTS.md, architecture-verification for one change, context-handover for a handover.
---

# Purpose

Take a repository from "an agent has never seen it" to "a new developer or agent can understand, run, test and safely change it", with every claim backed by evidence. This skill is the orchestrator: it runs the ten phases of Spec §23 in order, hands each phase to the sibling skill that owns it, checks the gate between phases, and assembles the Spec §22 minimum deliverables and the Spec §24 final report. It writes little itself; its value is sequencing, gating and refusing to report more than the evidence shows.

# When to use this skill

Use it for a whole-repository bootstrap or re-bootstrap. For one artefact, load the sibling skill directly (see the description); running all ten phases to refresh one file wastes context and risks overwriting reviewed docs.

# Required context

Read before Phase 0, in this order:

1. Any existing agent instructions in the target repository (`AGENTS.md`, client-specific instruction files, existing skills). They outrank this skill on project facts.
2. `spec/AECS-v1.0.md` Spec §1, §2, §22-§25 (plugin root). Load other sections only through the sibling skill that owns them.
3. `spec/execution-profiles.md` for the selected profile.
4. [references/phase-checklist.md](references/phase-checklist.md) — read at the start of each phase for its entry condition, questions and exit gate.
5. [references/report-format.md](references/report-format.md) — read before writing the final report in Phase 9.

# Inputs

- **Target repository path.** Default: the current working directory.
- **Execution profile** (optional). One of the three in `spec/execution-profiles.md`. If none is given, use Profile 1 (autonomous engineering bootstrap) when the repository contains application code, and Profile 2 (greenfield) when it does not. Recommend Profile 3 (architecture and verification) as a follow-up run when Phase 3 finds money-moving, data-mutating or regulated logic; do not switch to it silently.
- **User constraints** (optional). Extra limits such as "no network", "docs only", "do not touch `legacy/`". They narrow the profile; they never widen it.

# Procedure

Terms used below. *Gate*: a condition that must hold before the next phase starts. *Approval boundary*: any action listed under "Request explicit approval before" in Spec §2. *Sibling skill*: another skill in this plugin, loaded by name (in Claude Code, `ai-engineering:<name>`; in other clients, `skills/<name>/SKILL.md` from the plugin root).

Before Phase 0, record a baseline so Phase 8 can tell your changes from the user's: the current commit, and the list of already modified or untracked files (`git status --porcelain`). Keep it in scratch space or in memory, not in the repository. If the directory is not under version control, list files with modification times instead and say so in the report.

## Phase table

| Phase | Sibling skill | Output file | Gate to pass before next phase |
|-------|---------------|-------------|--------------------------------|
| 0 Capability discovery | project-discovery | `docs/aecs/01-project-inventory.md` (capabilities section) | Client, tools, permissions and network access recorded as Observed or Unknown; execution profile chosen and stated. |
| 1 Project evaluation | project-discovery | `docs/aecs/01-project-inventory.md` | Every inventory claim cites a file or command; empty repo, monorepo and existing-AECS cases detected (see Negative cases). |
| 2 Business understanding | business-discovery, then business-flow | `docs/aecs/02-business-context.md`, `docs/business/workflows.md` | Objective, actors and at least the primary workflows written as `Use case (status): Input → Business action → Observable result`; unknowns listed as open questions, not guessed. |
| 3 Architecture assessment | architecture-assessment | `docs/architecture/overview.md`, `docs/architecture/decisions/ADR-*.md` | Components, dependency direction and boundaries mapped with evidence; existing ADRs read before any new one is proposed. |
| 4 Baseline verification | environment-bootstrap, then engineering-review mode (a), maturity | `docs/development/setup.md`; section 4 of the assessment | Build, tests and static checks actually run (or each recorded as Blocked with the reason); maturity scored 0-4 per capability with evidence. |
| 5 Bootstrap plan | (orchestrator) with operational-safety | Plan shown in chat, copied into assessment sections 10-11 | Plan presented. Continue at once unless an item needs approval; then pause only for that item. |
| 6 Engineering setup | agent-bootstrap, requirements-engineering, developer-onboarding | `AGENTS.md`, `.claude/skills/<project>-*/SKILL.md`, `docs/business/requirements.md`, `docs/development/onboarding.md` | Files written, project-specific, no duplication of existing docs; AGENTS.md permissions section filled via operational-safety. |
| 7 Verification setup | architecture-verification, with operational-safety | `docs/verification/strategy.md`, `docs/verification/<change>.md` (examples) | Mechanisms chosen per risk; any new tool install held behind approval; examples run or marked Proposed. |
| 8 Validation | (orchestrator) | Assessment section 9 | All ten Spec §23 Phase 8 checks recorded with command and result (see Verification). |
| 9 Handover | context-handover, then orchestrator | `docs/HANDOVER.md`, `docs/aecs/engineering-assessment.md` | Report complete in the Spec §24 shape; Definition of done ticked with evidence. |

Paths are defaults. If the repository already has a documentation home (for example `doc/`, a wiki folder or an existing `ARCHITECTURE.md`), write there or extend the existing file, and record the mapping in the inventory so later phases and sibling skills use the same locations.

## Phase notes

- **Phases 0-1.** Investigate before asking. Ask the user only what the repository cannot answer (Spec §25 closing note).
- **Phase 2.** Run business-discovery first: business-flow needs its actors and vocabulary. Mark each flow Observed (found in code or docs) or Proposed (inferred, needs confirmation).
- **Phase 4.** environment-bootstrap runs the project's own setup, build, test, format and static-analysis commands. Running a command you have not reviewed, or one that needs a global install, crosses Spec §2; hand it to operational-safety for an approval request instead. Then run engineering-review in mode (a) to fill the maturity table. A test that exists but was not executed is not Tested.
- **Phase 5.** Present a short plan with seven headings: what exists; what is missing; what you recommend creating; what you recommend changing; what you leave unchanged; which actions need approval; which can proceed now. Group every approval request into one message with the nine items Spec §2 requires (intent, reason, what it modifies, reversibility, cost, network and data sharing, risks, safer alternatives, recommendation). This is the only planned pause, and only when that list is non-empty. While waiting, continue with everything that does not depend on the answer.
- **Phase 6.** agent-bootstrap writes the project constitution from `templates/AGENTS.md` and skills from `templates/SKILL.md`; requirements-engineering uses `templates/functional-requirements.md`; developer-onboarding writes the walkthrough that becomes report section 12.
- **Phase 7.** architecture-verification writes the strategy from `templates/verification-plan.md` and one or two worked examples. Installing a verification tool is an approval boundary even under Profile 3.
- **Phase 9.** context-handover writes `docs/HANDOVER.md` from `templates/handover.md`. You then fill `docs/aecs/engineering-assessment.md` from `templates/engineering-assessment.md`, following [references/report-format.md](references/report-format.md).

## Delegation to subagents

Spec §20 allows bounded delegation. When the client supports subagents, Phases 1-3 may run as delegated tasks, each with an objective, scope, allowed output files that do not overlap, prohibited actions (everything behind Spec §2) and expected output. Give no subagent more permission than you hold. You remain responsible for resolving contradictions between their findings, for running Phase 8 yourself, and for the final report. When the client has no subagents, run the phases sequentially. For a small repository (a handful of modules, one runtime) prefer a single agent: coordination costs more than it saves.

# Constraints

These are the Spec §1 principles this skill enforces itself; sibling skills enforce the rest.

- **Understand before changing.** No file is written before Phase 5, except the discovery and assessment docs.
- **Evidence over assumption.** Every statement in an output carries a file, symbol, command or document, or is marked Unknown or Proposed.
- **Never claim verification that was not performed.** Use the status vocabulary exactly: Proposed, Observed, Implemented, Tested, Verified, Formally Proved, Blocked, Unknown, Not Applicable. Implemented, Tested and Verified are different states.
- **Smallest useful setup first.** For a small project, a README, AGENTS.md and two or three skills may be the whole result. Spec §22 is a reference structure, not a required layout.
- **Do not implement product features** unless the user explicitly asks.
- **Do not refactor during bootstrap.** Record improvements as recommendations in report section 10.
- **Do not cross a Spec §2 approval boundary to finish a phase.** Obtain approval first; if it is refused, mark the item Blocked and move on.
- **Continue independent work when blocked.** A blocked build does not stop business discovery or documentation.
- Do not read secret values, run unknown lifecycle scripts, install global tools, enable MCP servers or hooks, spend credits, or create commits, branches or pull requests without approval first.

# Negative cases

- **Empty repository** (no application code). Switch to Profile 2 and say so. Run Phases 0-3 as business discovery, business flows and architecture options compared against requirements, then stop and report. Do not scaffold an application; that waits until the user agrees scope and architecture.
- **Monorepo** (several deployable applications). Pick one application boundary with the user's stated goal or, failing that, the most active one, and record the others as out of scope in the inventory and report. Repeat the run per application rather than producing one blurred assessment.
- **Repository already bootstrapped** (an existing `docs/aecs/engineering-assessment.md` or AECS-shaped AGENTS.md). Run in update mode: diff each existing doc against the current code, update what drifted, mark stale claims, and keep reviewed content. Do not regenerate from scratch; it discards human corrections.
- **Client cannot write files.** Run every phase read-only, produce the report in chat, and list each file you would have written with its intended path and a short summary of its contents.
- **User constraint conflicts with a phase** (for example "no command execution"). Skip the affected checks, mark them Blocked with the constraint as the reason, and lower the readiness verdict accordingly.

# Verification

Phase 8 is yours, not a sibling's. Run each check and record the command and result in report section 9. Commands assume a POSIX shell and git; adapt them to the platform.

| Spec §23 Phase 8 check | How |
|------------------------|-----|
| Documentation links | For each markdown file you wrote, extract relative links and test they exist: `grep -oE '\]\([^)#]+' FILE \| cut -c3- \| grep -vE '^[a-z]+:' \| while read -r p; do [ -e "$(dirname FILE)/$p" ] \|\| echo "broken: $p"; done` |
| Skill metadata | Each new skill folder name equals its frontmatter `name`; `description` present and under 1024 characters; body line count under 500 (`wc -l`). |
| Configuration syntax | Parse every config file you touched with the project's own tooling or a standard parser for its format (for example a JSON or YAML parser, `npm pkg get`, `python -m json.tool`). |
| Environment commands | Re-run the setup commands exactly as written in `docs/development/setup.md`, in a clean shell. |
| Build instructions | Re-run the documented build command; record exit code. |
| Test instructions | Re-run the documented test command; record pass, fail and skipped counts. |
| Compatibility with existing conventions | Compare new docs and skills against existing naming, folder layout and formatter settings; run the project formatter or linter in check mode on changed files where one exists. |
| Preservation of existing functionality | Test results match the Phase 4 baseline; any difference is explained. |
| No unintended application changes | `git status --porcelain` and `git diff --stat` compared with the baseline. Every new or modified path must be a doc, agent instruction or skill you intended; any application source, manifest, lockfile or schema change is reverted or explicitly approved. |
| No leaked secrets | Scan every file you wrote: `grep -rnEi '(api[_-]?key\|secret\|token\|passw(or)?d)[[:space:]]*[:=][[:space:]]*["'"'"']?[A-Za-z0-9/+_.=-]{12,}\|BEGIN [A-Z ]*KEY' <written files>`. Also confirm no `.env`-style file or real hostname, account ID or personal data was copied into docs. Use the project's own secret scanner instead if one is configured. |

A check you could not run is reported as Blocked with the reason, never as passed.

# Expected output

Files in the target repository (default paths; adapt to existing docs folders, never duplicate an existing doc, never create an empty directory):

- `docs/aecs/01-project-inventory.md`, `docs/aecs/02-business-context.md`
- `docs/aecs/engineering-assessment.md` (from `templates/engineering-assessment.md`) — the final report
- `docs/business/workflows.md`, `docs/business/requirements.md`
- `docs/architecture/overview.md`, `docs/architecture/decisions/ADR-*.md`
- `docs/development/setup.md`, `docs/development/onboarding.md`
- `docs/verification/strategy.md`, `docs/verification/<change>.md`
- `AGENTS.md`, `.claude/skills/<project>-*/SKILL.md` (or the client's own skills location)
- `docs/HANDOVER.md`

In chat: the Phase 5 plan, any grouped approval request, and a closing summary of at most ten lines with the readiness verdict and a link to the assessment.

**Readiness verdict.** Use exactly one of: Ready for local development; Ready with documented limitations; Partially ready; Blocked. Assess production readiness separately and never infer it from local checks.

# Completion criteria

The run is done when each Spec §25 item is ticked with evidence in the assessment, or is explicitly recorded as Blocked or Unknown with the reason.

- [ ] 1. Business purpose understood, or remaining unknowns recorded — `02-business-context.md` open questions.
- [ ] 2. Existing behaviour distinguished from planned behaviour — Observed vs Proposed markers in workflows and requirements.
- [ ] 3. Important business workflows documented — `docs/business/workflows.md`.
- [ ] 4. Current architecture understood and mapped — `docs/architecture/overview.md` with diagram.
- [ ] 5. Environment reproducible, or blockers known — `docs/development/setup.md` commands re-run in Phase 8.
- [ ] 6. Baseline verification result exists — Phase 4 command outputs in report section 5.
- [ ] 7. Repository-level AI instructions exist or existing ones validated — `AGENTS.md`.
- [ ] 8. Appropriate project-specific skills available — skill folders pass the metadata check.
- [ ] 9. Relevant verification mechanisms identified — `docs/verification/strategy.md` and report section 7.
- [ ] 10. External side effects and cost boundaries documented — AGENTS.md permissions section.
- [ ] 11. Sensitive information protected — secret scan result in report section 9.
- [ ] 12. Bootstrap changes validated — all Phase 8 rows filled.
- [ ] 13. A new developer can navigate, run, test and modify — `docs/development/onboarding.md` and report section 12.
- [ ] 14. A new agent conversation can reconstruct context — `AGENTS.md` plus `docs/HANDOVER.md`, checked by reading them alone.
- [ ] 15. Remaining risks, approvals and next steps explicit — report sections 10 and 11.
