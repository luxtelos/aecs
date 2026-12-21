# Contributing to the ai-engineering plugin

This repository is the Level 1 (universal) part of AECS. It ships generic skills and templates that bootstrap any project. It must never contain facts about one specific product. Project facts belong in that project's AGENTS.md and skills.

## Repository layout

```
.claude-plugin/plugin.json       Plugin manifest (Claude Code). Name: ai-engineering
.claude-plugin/marketplace.json  Lets this one repo act as a marketplace
skills/<name>/SKILL.md           One skill per folder; folder name == frontmatter name
skills/<name>/references/        Long material loaded only when needed
templates/                       Files the skills copy and fill in target projects
spec/                            The AECS specification (normative text + overview + profiles)
docs/                            Explanations: installation, governance levels, priorities
scripts/validate.py              Structural validation (run before every commit)
```

## Skill authoring standard

Every skill follows the portable Agent Skills format and these house rules.

Frontmatter:
- `name`: lowercase letters, digits, hyphens; 1 to 64 chars; equals the folder name.
- `description`: under 1024 chars. First sentence says what the skill produces. Then say when to use it, naming concrete trigger phrases and situations, so the agent does not under-trigger. End with when not to use it and which sibling skill to use instead.
- No Claude-only fields unless there is a reason; they are ignored by other clients.

Body:
- Under 500 lines. Over 300 is a smell; move detail to `references/` and point to it with a one-line "read this when ..." note.
- Section headings come from `templates/SKILL.md`. Drop sections that add nothing. Do not add filler to keep a section.
- Imperative voice. Explain why a step matters when it is not obvious. Avoid shouting (ALWAYS, NEVER) unless safety demands it.
- Language and framework agnostic. Give examples in two or three ecosystems when an example is needed, never one.
- Every skill names its inputs (which earlier skill output or repo file), its exact output artefact (path and template) and its completion criteria.
- Use the AECS status vocabulary exactly: Proposed, Observed, Implemented, Tested, Verified, Formally Proved, Blocked, Unknown, Not Applicable.
- Use the maturity scale exactly: 0 Missing, 1 Informal, 2 Defined but incomplete, 3 Implemented and repeatable, 4 Independently verified, N/A, Unknown.
- Business-flow shorthand is always `Use case (status): Input → Business action → Observable result`.
- Never instruct the agent to read secrets, run unknown scripts, install global tools, spend credits or cross any Spec section 2 approval boundary without saying "obtain approval first".
- Reference the spec by section, for example "Spec §14", so readers can find the normative text. Do not paste large spec sections into the skill.
- Reference templates by relative path from the plugin root, for example `templates/handover.md`.
- Plain English. Define a term the first time it appears.

References:
- `references/*.md` files are loaded on demand. Give each a one-line purpose at the top and a table of contents if over 150 lines.

## Validation

```bash
python3 scripts/validate.py
```

Checks: manifests parse, every `skills/*/SKILL.md` has valid frontmatter, name equals folder, description length, body line count, relative links resolve, no secrets patterns. In Claude Code also run `claude plugin validate .`.

## Versioning

`version` in `.claude-plugin/plugin.json` follows semver. Users stay on a version until it changes, so bump it in the same commit as a skill change and add a line to `CHANGELOG.md`.

## Licence and origin of contributions

This project is licensed under Apache 2.0 (see `LICENSE` and `NOTICE`). By opening a pull request you confirm that:

1. The contribution is your own original work, or you have the right to submit it under Apache 2.0 and you say where it came from.
2. You have not pasted text or code from third-party documentation, articles, repositories or models' training outputs that you cannot license this way. Describe methods in your own words; cite sources by name and link in `NOTICE` when a new third-party work is referenced.
3. You grant the licence and patent grant described in Apache 2.0 section 5 (Submission of Contributions) for your contribution.

Add `Signed-off-by: Your Name <email>` to each commit (`git commit -s`) as your statement of the above. Pull requests without it are not merged.

## Commits and pull requests

Small, single-purpose commits. Describe the behavioural effect on an agent that uses the skill, not just the file edited. Run validation before pushing.
