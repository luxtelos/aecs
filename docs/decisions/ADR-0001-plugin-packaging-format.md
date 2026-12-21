# ADR-0001: Package the plugin in the Claude Code layout and keep skills portable

| Field | Value |
|-------|-------|
| Status | Accepted |
| Date | 2026-12-21 |
| Deciders | Repository maintainers |
| Business flows affected | Install plugin; Use skill in another client |
| Requirements affected | Portability outcome (Spec overview §1) |

## Context

The AECS article and the first project used an `.agents/plugin.json` manifest with skills under `.agents/skills/`. When this repository was created, the official Claude Code documentation (fetched 2026-12-21) specified a different layout: manifest at `.claude-plugin/plugin.json`, skills auto-scanned from `skills/<name>/SKILL.md`, and an optional `.claude-plugin/marketplace.json` that lets one repository act as its own marketplace. No official documentation from any vendor could be found that standardises `.agents/` or `.agents/skills/`; only community blogs mention it, and they disagree.

The portable part across clients is the `SKILL.md` format defined at agentskills.io (frontmatter `name` and `description`, optional `references/`, `scripts/`, `assets/`). The manifest location is client-specific.

## Decision

Use the Claude Code layout for packaging (`.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `skills/<name>/SKILL.md`). Keep every `SKILL.md` strictly within the portable Agent Skills specification so the `skills/` folders can be copied unchanged into any compatible client. Do not create `.agents/plugin.json`.

## Options considered

| Option | Benefit | Cost / risk | Evidence |
|--------|---------|-------------|----------|
| A. Claude Code layout, portable SKILL.md (chosen) | Installs with two commands; validated by `claude plugin validate`; skills still copyable elsewhere | Manifest is Claude-specific | code.claude.com/docs/en/plugins/manifest-reference.md |
| B. `.agents/plugin.json` as in the article | Matches first project's habit | No official spec found; will not load in Claude Code | No vendor doc located on 2026-12-21 |
| C. Both layouts | Loads everywhere that reads either | Two manifests to keep in sync; duplicates violate Spec §11 "avoid duplicating instructions" | Spec §11 |

## Consequences

Positive:
- One-step install in Claude Code; CI can validate the manifest.
- Skills remain portable because nothing Claude-specific is required inside `SKILL.md`.

Negative or accepted trade-offs:
- Users of other clients copy `skills/*` manually. `docs/installation.md` says so.
- If a vendor-neutral manifest standard appears, a follow-up ADR should evaluate adopting it.

## Compatibility and migration

No schema, API or data format changes. A project that already used `.agents/skills/` can keep it; the `agent-bootstrap` skill writes project skills to the client's documented location and never deletes existing ones.

## Enforcement

`scripts/validate.py` checks manifest presence and fields, and that every skill folder matches its frontmatter name. CI runs it on every push.

## Verification

Install from a GitHub clone with `/plugin marketplace add` and `/plugin install ai-engineering@aecs`, list skills, invoke `/ai-engineering:aecs-bootstrap` on a sample repository. Status at time of writing: Proposed (not yet executed against a published repository).
