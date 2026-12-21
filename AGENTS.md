# AGENTS.md — constitution for this repository

This repository is the `ai-engineering` plugin: the Level 1 (universal) half of AECS. Agents working *on this repo* follow these rules. Agents *using* the plugin in another repo follow that repo's AGENTS.md, which the plugin generates.

## Objective

Ship generic, language-agnostic skills and templates that let any coding agent bootstrap any project into a governed AI-assisted engineering environment, as defined in `spec/AECS-v1.0.md`.

## Scope

In scope: skills under `skills/`, templates under `templates/`, the spec text under `spec/`, explanatory docs under `docs/`, the validator and CI.
Out of scope: anything about one specific product or company system. Project facts belong in that project's own AGENTS.md. Application code of any kind.

## Terminology

| Term | Meaning |
|------|---------|
| AECS | AI Engineering Constitution and Project Bootstrap Specification, the methodology in `spec/`. |
| Constitution | A durable rule set for agents. Level 1 is this plugin; Level 2 is a project's AGENTS.md. |
| Skill | A folder with `SKILL.md` (portable Agent Skills format) describing one repeatable procedure. |
| Template | A markdown file in `templates/` that skills copy and fill in a target project. |
| Pillar A / B / C | Structure-and-effects, business-rule, orchestration verification (Spec §14). |
| Status vocabulary | Proposed, Observed, Implemented, Tested, Verified, Formally Proved, Blocked, Unknown, Not Applicable. |

## Workflows this repo supports

- Author skill (implemented): need for repeatable procedure → write SKILL.md per CONTRIBUTING.md → validated skill
- Change template (implemented): output-shape change → edit template + every skill that fills it → consistent outputs
- Release (implemented): validated main → bump version + CHANGELOG → tagged release users can pin

## Stack

Markdown, JSON, Python 3 standard library (validator only), GitHub Actions. No runtime dependencies. Do not add a package manager, build step or dependency without an ADR in `docs/decisions/` (see ADR-0001 for the packaging decision).

## Structure and dependency direction

```
skills/*  →  templates/*  (skills reference templates; templates reference nothing)
skills/*  →  spec/*       (skills cite spec sections; spec references nothing)
docs/*    →  anything     (explanatory only)
```

A skill never depends on another skill's *content*, only on its named output file. Keep it that way so skills can be used alone.

## Conventions

- Follow `CONTRIBUTING.md` for every SKILL.md: frontmatter rules, under 300 lines, imperative voice, explain why, status vocabulary exact, spec cited as "Spec §n".
- Plain English, Indian or British spelling consistent within a file ("organisation", "licence" as noun).
- Templates use `<angle-bracket>` placeholders and HTML comments for guidance that should be deleted when filled.
- No em-dashes in prose; use commas or full stops.

## Testing and verification

Before any commit:

```bash
python3 scripts/validate.py
```

In Claude Code also run `claude plugin validate . --strict`. A skill change is "Tested" only when the validator ran; it is "Verified" only when the skill was exercised against a real or synthetic repository and the output matched its Expected output section.

## Security and privacy

Never commit secrets, tokens, customer data or real project exports, even as examples. Synthetic examples only. The validator's secret scan must stay enabled.

## Permissions

Allowed: edit files in this repo, run the validator, run read-only git commands.
Ask first: push, tag, release, change CI permissions, add external actions to workflows, add dependencies.

## Completion criteria for a change

1. Validator passes.
2. Affected skill's Expected output still matches the template it fills.
3. CHANGELOG line added; version bumped if a skill or template changed.
4. No product-specific content introduced.

## Handover

For multi-session work write `docs/HANDOVER.md` from `templates/handover.md`.
