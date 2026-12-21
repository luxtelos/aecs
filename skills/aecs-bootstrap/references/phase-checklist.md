# AECS bootstrap phase checklist

Purpose: the per-phase entry condition, sibling skill, questions, output, exit gate and common mistake for Spec §23 phases 0-9. Read the block for a phase when you start it.

Contents: [Phase 0](#phase-0--capability-discovery) · [Phase 1](#phase-1--project-evaluation) · [Phase 2](#phase-2--business-understanding) · [Phase 3](#phase-3--architecture-assessment) · [Phase 4](#phase-4--baseline-verification) · [Phase 5](#phase-5--bootstrap-plan) · [Phase 6](#phase-6--engineering-setup) · [Phase 7](#phase-7--verification-setup) · [Phase 8](#phase-8--validation) · [Phase 9](#phase-9--handover)

Paths are defaults. Use the documentation locations recorded in the Phase 1 inventory if the repository already has its own.

## Phase 0 — Capability discovery

- **Entry condition:** target repository path known; baseline commit and `git status --porcelain` recorded outside the repository.
- **Sibling skill:** project-discovery (Spec §3).
- **Questions to answer:**
  - Which coding client is running, and does it support skills, subagents, hooks, MCP and file writes?
  - What can be executed: shell, network, package installs? Which of these are denied or need approval?
  - Which language runtimes and build tools are installed, at which versions?
  - Which execution profile applies, and which user constraints narrow it?
- **Output file:** capabilities section of `docs/aecs/01-project-inventory.md`.
- **Exit gate:** each capability is Observed (with the command that showed it) or Unknown; the profile is stated.
- **Common mistake:** assuming tools are available because the manifest mentions them. Check versions with a command.

## Phase 1 — Project evaluation

- **Entry condition:** Phase 0 gate passed.
- **Sibling skill:** project-discovery (Spec §4).
- **Questions to answer:**
  - What is in the repository: languages, manifests, lockfiles, entry points, tests, CI, docs, agent instructions?
  - Is it empty, a single application, or a monorepo? Has AECS been run before?
  - Where does documentation already live, and which docs are current?
  - Which files look sensitive (environment files, credentials, production configs)? Note their paths, never their contents.
- **Output file:** `docs/aecs/01-project-inventory.md`.
- **Exit gate:** every inventory row cites a path or command; the negative case (empty, monorepo, already bootstrapped) is decided and stated.
- **Common mistake:** reading every file. Use targeted search and manifests first (Spec §21); open source files only to answer a specific question.

## Phase 2 — Business understanding

- **Entry condition:** inventory exists.
- **Sibling skills:** business-discovery (Spec §5), then business-flow (Spec §6).
- **Questions to answer:**
  - What business objective does the software serve, and for whom?
  - Who are the actors, human and system?
  - What are the main use cases and the vocabulary the domain uses?
  - Which business rules, decisions and invariants does the code or documentation show?
  - For each primary workflow: `Use case (status): Input → Business action → Observable result`.
  - What is still unknown and must be asked of the user?
- **Output files:** `docs/aecs/02-business-context.md`, `docs/business/workflows.md`.
- **Exit gate:** objective and actors written; primary workflows in shorthand, each marked Observed or Proposed; open questions listed.
- **Common mistake:** describing the technology ("a REST API with a database") instead of the business ("records a payment and notifies the payer"). Technology is an implementation decision.

## Phase 3 — Architecture assessment

- **Entry condition:** Phase 2 gate passed, so components can be named in business terms.
- **Sibling skill:** architecture-assessment (Spec §8).
- **Questions to answer:**
  - What are the major components and their responsibilities?
  - Which way do dependencies point? Does business logic depend on infrastructure?
  - Where are the interfaces: public APIs, events, files, schedulers, external services?
  - Where do side effects happen: writes, payments, messages, external calls?
  - Which ADRs exist, and which material decisions are undocumented?
  - Is there money-moving, data-mutating or regulated logic that warrants Profile 3 later?
- **Output files:** `docs/architecture/overview.md`, `docs/architecture/decisions/ADR-*.md` (from `templates/architecture-decision.md`).
- **Exit gate:** components and dependency direction mapped with file evidence; a diagram exists; issues listed with evidence.
- **Common mistake:** writing ADRs for decisions you are recommending. ADRs record decisions already made (Observed) or explicitly marked Proposed for the user.

## Phase 4 — Baseline verification

- **Entry condition:** Phases 1-3 done, so you know which commands exist and what they should prove.
- **Sibling skills:** environment-bootstrap (Spec §10), then engineering-review mode (a), maturity (Spec §9).
- **Questions to answer:**
  - Which commands set up, build, run, test, format and statically check the project?
  - Do they succeed now, with which output, on which tool versions?
  - Which commands need network, a global install, a live service or an unknown script? Those wait for approval.
  - How mature is each capability in the assessment table, on the 0-4 scale, with evidence?
- **Output files:** `docs/development/setup.md`; section 4 of `docs/aecs/engineering-assessment.md`.
- **Exit gate:** each command is Tested (run, with result) or Blocked (with reason); every maturity row has a score and evidence or Unknown.
- **Common mistake:** scoring tests as present because test files exist. Only executed tests count as Tested.

## Phase 5 — Bootstrap plan

- **Entry condition:** Phase 4 gate passed.
- **Sibling skill:** operational-safety (Spec §2, §17) to classify each planned action.
- **Questions to answer:**
  - What already exists and stays as it is?
  - What is missing?
  - What do you recommend creating, and what changing?
  - What do you leave unchanged, and why?
  - Which actions cross a Spec §2 approval boundary?
  - Which actions can proceed now under the profile?
- **Output:** the plan in chat; copied later into assessment sections 10 and 11.
- **Exit gate:** plan presented. If the approval list is empty, continue immediately. If not, send one grouped approval request with the nine Spec §2 items and continue with independent work while waiting.
- **Common mistake:** stopping here for confirmation of routine, already-authorised work. Spec §23 says not to stop after a plan when the remaining work is authorised and safe.

## Phase 6 — Engineering setup

- **Entry condition:** plan presented; approvals for any dependent item received or the item marked Blocked.
- **Sibling skills:** agent-bootstrap (Spec §11-13), requirements-engineering (Spec §7), developer-onboarding (Spec §24 part 12); operational-safety for the AGENTS.md permissions section.
- **Questions to answer:**
  - What must every agent know before touching this codebase, and what must it never do?
  - Which repeatable tasks deserve a project skill (two to five is typical)?
  - Which requirements are confirmed, and how does each trace to code and tests?
  - How does a new developer go from clone to a verified small change?
- **Output files:** `AGENTS.md` (from `templates/AGENTS.md`), `.claude/skills/<project>-*/SKILL.md` (from `templates/SKILL.md`), `docs/business/requirements.md` (from `templates/functional-requirements.md`), `docs/development/onboarding.md`.
- **Exit gate:** files written; each is project-specific (no generic filler); none duplicates an existing doc; existing instructions merged, not overwritten.
- **Common mistake:** copying constitution text into AGENTS.md. AGENTS.md holds project facts and points to Level 1 rules (`docs/governance-levels.md`).

## Phase 7 — Verification setup

- **Entry condition:** requirements and architecture docs exist, so risks are known.
- **Sibling skills:** architecture-verification (Spec §14, §15, §19); operational-safety for any tool installation.
- **Questions to answer:**
  - Which business risks need which assurance (unit, integration, contract, property, architecture checks, formal methods)?
  - Which mechanisms does the project's own toolchain already provide?
  - Which one or two changes make good worked examples, with positive, negative and boundary cases?
  - Does any proposed mechanism need a new tool? If so, approval first.
- **Output files:** `docs/verification/strategy.md` (from `templates/verification-plan.md`), `docs/verification/<change>.md`.
- **Exit gate:** each pillar marked applicable or Not Applicable with a reason; examples run (Tested) or marked Proposed; no unapproved tool installed.
- **Common mistake:** substituting a weaker check for a required one without saying so (Spec §2).

## Phase 8 — Validation

- **Entry condition:** Phases 6-7 have written everything they will write.
- **Sibling skill:** none; the orchestrator runs this itself (Spec §20).
- **Questions to answer** (the ten Spec §23 Phase 8 checks):
  1. Do all documentation links resolve?
  2. Is skill metadata valid (name equals folder, description under 1024 characters)?
  3. Does every touched configuration file parse?
  4. Do the documented environment commands work as written?
  5. Do the documented build instructions work?
  6. Do the documented test instructions work, with the same results as the baseline?
  7. Do new files follow existing conventions?
  8. Is existing functionality preserved?
  9. Are there no unintended application changes (`git status --porcelain`, `git diff --stat` against the baseline)?
  10. Are there no leaked secrets or private data in written files?
- **Output:** section 9 of the assessment.
- **Exit gate:** every check has a command or evidence and a result; failures fixed or recorded with the remaining gap.
- **Common mistake:** reporting a check as passed because the file "looks right". No command, no pass.

## Phase 9 — Handover

- **Entry condition:** Phase 8 recorded.
- **Sibling skill:** context-handover (Spec §20-21), then the orchestrator writes the report.
- **Questions to answer:**
  - Can a new agent conversation rebuild context from AGENTS.md and the handover alone?
  - What was done, what is blocked, what must not be repeated, and what is the next safe action?
  - Which decisions are genuinely the user's?
  - Which readiness verdict does the evidence support?
  - Is each Spec §25 item ticked with evidence, or recorded as Blocked or Unknown?
- **Output files:** `docs/HANDOVER.md` (from `templates/handover.md`), `docs/aecs/engineering-assessment.md` (from `templates/engineering-assessment.md`, shaped by [report-format.md](report-format.md)).
- **Exit gate:** report complete in all 13 sections; Definition of done checklist filled.
- **Common mistake:** a verdict more optimistic than section 9 supports, or production readiness inferred from local checks.
