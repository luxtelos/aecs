---
name: <project>-<skill-name>
description: <What this skill accomplishes, then when to use it. Be explicit and a little pushy about triggers: name the phrases, file types and situations that should trigger it, even when the user does not say the skill name.>
---

<!--
AECS skill template (portable Agent Skills format).
Rules: name is lowercase letters, digits and hyphens, 1-64 chars, equals
the folder name. Description max 1024 chars. Keep this file under 500 lines.
Move long material to references/, reusable automation to scripts/, and
synthetic fixtures to assets/. Include only sections that add value.
-->

# Purpose

<One paragraph. What outcome this skill produces and why it matters.>

# When to use this skill

<Situations and trigger phrases. Also say when NOT to use it and which
skill to use instead.>

# Required context

<What the agent must have read or know before starting: AGENTS.md sections,
docs, prior outputs of other skills.>

# Inputs

- <Input 1 and where it comes from>

# Procedure

1. <Step. Say why the step matters when it is not obvious.>
2. <Step>

# Business rules

<Rules this skill must respect or verify. Reference the owning module.>

# Constraints

- <Things this skill must not do, e.g. "never modify production records".>

# Negative cases

<Inputs that must be rejected or escalated, and how.>

# Verification

<How the agent proves the output is correct. Name commands and evidence.>

# Expected output

<Exact artefact: file path, format, template to fill.>

# Completion criteria

- [ ] <Observable condition>
