---
name: agent-bootstrap
description: Produces the project constitution (`AGENTS.md`, filled from `templates/AGENTS.md`) and only the project-specific agent skills the project needs (`.claude/skills/<project>-<capability>/SKILL.md`), merged with any existing CLAUDE.md, AGENTS.md or other client rule files. Use it whenever someone asks to "set up AGENTS.md", "write a CLAUDE.md", "make the repo agent-ready", "create project skills", "teach the agent our conventions", "our AI keeps forgetting the rules", or when a bootstrap reaches the AI engineering setup phase. It also decides where a rule belongs (Level 1, 2 or 3) and recommends, but never enables, MCP servers, hooks and plugins. Do not use it to discover the stack or business (run project-discovery, business-discovery and business-flow first), to set up the toolchain (use environment-bootstrap), or to write the human onboarding guide (use developer-onboarding).
---

# Purpose

Give every future agent session the durable project knowledge it needs, in the smallest number of well-placed files. Two outputs: a short project constitution that any agent reads first, and a few focused skills for repeated project tasks. The aim is continuity: a new conversation should reconstruct the project's rules without the user repeating them (Spec §11, §12, §25 item 14).

Terms used here:
- **Constitution**: the project's `AGENTS.md`, its persistent engineering rules (Level 2).
- **Skill**: a folder with a `SKILL.md` holding a procedure for one repeated task, loaded only when relevant (Level 3).
- **Client**: the AI coding tool in use. Clients differ in which files they read automatically.

# When to use this skill

- No `AGENTS.md` exists, or it is a stub, or rules are scattered across chat history and client-specific files.
- The user wants project skills, or agents keep repeating the same mistakes on a recurring task.
- A bootstrap run reaches the AI engineering setup phase.

Do not use it for:
- Learning the business or architecture: run `project-discovery`, `business-discovery`, `business-flow` and `architecture-assessment` first; this skill summarises their findings, it does not replace them.
- Verified setup commands: `environment-bootstrap` produces them.
- The newcomer guide: `developer-onboarding`.
- Session-to-session notes: `context-handover`.

# Required context

- Outputs of earlier skills where available: `docs/aecs/01-project-inventory.md` (`project-discovery`), `docs/aecs/02-business-context.md` (`business-discovery`: objective, actors, vocabulary), `docs/business/workflows.md` (`business-flow`), `docs/architecture/overview.md` and ADRs (`architecture-assessment`), and `docs/development/setup.md` (`environment-bootstrap`). If the inventory records different documentation locations, use those.
- The permissions and cost boundaries from `operational-safety`, for `AGENTS.md` section 12.
- Every existing instruction file: `AGENTS.md`, `CLAUDE.md`, `.claude/`, `.cursorrules`, `.cursor/rules/`, `.github/copilot-instructions.md`, `CONVENTIONS.md`, `CONTRIBUTING.md`, and similar. Read them fully before writing anything.
- `docs/governance-levels.md` (plugin) for the level rule; Spec §11-§13.

# Inputs

- The files above.
- The project's short identifier for skill names: a lowercase, hyphenated form of the product or repository name (for example `billing`, `field-app`). Ask only if the repository gives no clear name.

# Procedure

## 1. Inventory existing instructions

List each instruction file, which client reads it, and its main rules. Note conflicts between them. Existing user-authored rules are preserved by default; you may suggest consolidation, but do not delete or rewrite them silently.

## 2. Decide where each rule belongs

Use the three governance levels from `docs/governance-levels.md`:

| Level | Holds | Lives in |
|-------|-------|----------|
| 1 Universal | Engineering philosophy and safety rules true for every project ("never print secrets") | This plugin; do not copy into the project |
| 2 Project | Facts and rules true for this project ("SQL lives in `db/queries/`") | Project `AGENTS.md` |
| 3 Task | How to do one recurring task ("how to add a connector") | A project skill |

Place a rule at the highest level where it is always true. Lower levels reference higher ones rather than copying them. A rule that already lives in README, CONTRIBUTING or a docs page stays there; `AGENTS.md` links to it.

## 3. Write or extend the constitution

1. Start from `templates/AGENTS.md` and keep its 16 sections in order. Fill each from evidence gathered by earlier skills; cite paths. If a section has no evidence yet, write one line saying so and what would settle it, using the status vocabulary (for example "Business rule ownership: Unknown; domain module not identified").
2. Aim for about 150 lines. Link to `README.md`, `docs/business/workflows.md`, `docs/development/setup.md` and ADRs rather than repeating them. Long content is a sign it belongs in a doc or a skill.
3. Merge, never overwrite:
   - If `AGENTS.md` exists, update it in place, keeping user-written rules and wording. Mark additions clearly in your report.
   - If `CLAUDE.md` exists, leave its content and add a single line `@AGENTS.md` near the top so Claude Code imports the shared constitution. Claude Code reads `AGENTS.md` natively only when no `CLAUDE.md` exists; when both exist it reads `CLAUDE.md`, so the import line is what connects them. Move rules from `CLAUDE.md` into `AGENTS.md` only with the user's agreement.
   - Other client files (for example `.cursorrules`): preserve them. Where that client supports referencing another file, point it at `AGENTS.md`; otherwise note the duplication as a maintenance risk. Check that client's own documentation for its current behaviour rather than assuming.
4. In section 12 (external operations) and section 14 (skill discovery), reflect the real permission boundaries and the real skill location.
5. Where a rule matters, name the check that enforces it (test, linter rule, CI job, architecture check), or write "not yet enforced". A written rule is an instruction, not a control.

## 4. Decide which project skills to create

Consider the baseline capabilities from Spec §12: business-flow analysis, functional requirement mapping, architecture review, implementation planning, business-rule verification, testing and validation, code review, debugging, security and privacy review, developer onboarding. Then the optional ones it lists, such as data ingestion, database design, API development, user interface, infrastructure, deployment, reconciliation, data analysis, machine learning, external integrations, performance, regulatory compliance.

Create a skill only when both are true:
- the activity repeats in this project, and
- doing it well needs project-specific knowledge that a generic skill does not have (named modules, local rules, house patterns, specific checks).

If the generic `ai-engineering` skill already covers the task and the project adds nothing, do not create a project copy; mention the generic skill in `AGENTS.md` section 14 instead. Never create empty, placeholder or generic skills to fill a directory. Record each capability you considered as Created, Not created (reason), or Deferred (what evidence is missing).

## 5. Write each chosen skill

1. Name it `<project>-<capability>`, for example `billing-connector` or `field-app-flow`. The name is 1-64 characters of lowercase letters, digits and hyphens, and equals the folder name.
2. Copy `templates/SKILL.md` to `.claude/skills/<project>-<capability>/SKILL.md` in the target repository and fill it. Keep only sections that add value.
3. Write the `description` (required, under 1024 characters): what the skill produces, then concrete trigger phrases and situations, then when not to use it. Vague descriptions are the main reason skills fail to load.
4. Keep the body short. Put long background in `references/`, reviewed reusable automation in `scripts/`, and synthetic examples in `assets/`. Never put real customer records, credentials or production exports in any of them.
5. Reference real paths, modules and commands. Every path a skill names must exist.
6. If any client in use cannot load skills automatically, add a line to `AGENTS.md` section 14: "If skills do not load automatically, read `.claude/skills/<name>/SKILL.md` directly before starting that task." For clients other than Claude Code, check the client's documentation for its skill location before adding copies or links; do not assume one.

## 6. Recommend, do not enable, plugins, MCP servers and hooks

Evaluate whether the project would benefit from an MCP server, a hook, a language server integration or packaging its skills as a plugin (Spec §13). For each candidate, record business purpose, existing alternatives, publisher and source, maintenance, permissions, files and network access, data transmitted, credential handling, failure behaviour, cost, and removal steps.

- Prefer existing local CLI tools when they meet the need.
- Recommend only. Enabling an MCP server, installing a hook or adding an executable plugin needs explicit approval first.
- Do not write placeholder or non-functional configuration. Only write configuration the target client supports and validate it against that client's current schema.

# Constraints

- Do not overwrite or delete existing instruction files or user-authored rules.
- Do not copy Level 1 rules or README content into `AGENTS.md`; link instead.
- Do not put secrets, private records or environment values in any instruction or skill file.
- Do not create commits, branches or pull requests unless asked.

# Negative cases

| Situation | What to do |
|-----------|------------|
| Project already has a good `CLAUDE.md` or `AGENTS.md` | Extend it. Fill only missing sections, correct facts that contradict the code (cite the evidence), and add the `@AGENTS.md` import if needed. Report what you changed and what you left alone. |
| Tiny project (a script, a library with one module) | `README.md`, a short `AGENTS.md` and one or two skills at most are enough (Spec §22). Skip sections and skills that would be empty. |
| Proposed rule duplicates README or CONTRIBUTING | Do not repeat it. Link to the existing source of truth. If the existing text is wrong, fix it there. |
| Evidence is missing for a section | Write a one-line Unknown entry naming what would resolve it. Do not invent conventions. |
| Existing client files conflict with each other | Do not pick a winner silently. List the conflict in the report and ask which rule is intended. |
| User wants an MCP server or hook enabled now | Present the evaluation and approval request (Spec §2 format); enable only after explicit approval. |

# Verification

- `AGENTS.md` has the 16 template sections, no unreplaced `<placeholder>` text, and is near 150 lines; every path it cites exists.
- If `CLAUDE.md` exists, it contains the `@AGENTS.md` line and its original content is intact (compare with the previous version via `git diff`).
- For each skill: folder name equals frontmatter `name`; name matches `^[a-z0-9]+(-[a-z0-9]+)*$` and is at most 64 characters; `description` is present and under 1024 characters; body under 500 lines; every referenced file exists.
- No file you created contains secret-like strings.

# Expected output

- `AGENTS.md` at the repository root, from `templates/AGENTS.md`, merged with existing content.
- `CLAUDE.md` with an added `@AGENTS.md` line, only if `CLAUDE.md` already existed.
- `.claude/skills/<project>-<capability>/SKILL.md` for each justified skill, from `templates/SKILL.md`.
- A short report: instruction files found, rules placed per level, capabilities considered with Created / Not created / Deferred and reasons, MCP, hook and plugin recommendations with approval status.

# Completion criteria

- [ ] All existing instruction files are inventoried and preserved.
- [ ] `AGENTS.md` covers all 16 sections with evidence or an explicit Unknown.
- [ ] Each created skill passes the name, description and path checks.
- [ ] Every considered capability has a recorded decision and reason.
- [ ] No MCP server, hook or plugin was enabled without approval, and no placeholder configuration was written.
