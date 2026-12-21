# Three levels of AI engineering governance

AECS separates durable engineering philosophy from project facts from task procedures. Each level lives in a different place and changes at a different speed.

| Level | Responsibility | Location | Changes when |
|-------|----------------|----------|--------------|
| Level 1 — Universal engineering constitution | Engineering philosophy, developer-experience expectations, safety rules, decision-making principles | This plugin (`spec/`, `skills/`, `templates/`) and personal agent instructions | The organisation's engineering philosophy changes |
| Level 2 — Project constitution | Business requirements, technology choices, architecture, constraints, project-specific development rules | The project's `AGENTS.md` (generated from `templates/AGENTS.md`) | The product, stack or architecture changes |
| Level 3 — Task-specific engineering procedures | Detailed instructions for implementing, reviewing, debugging and verifying particular capabilities | The project's own skills directory (for example `.claude/skills/<project>-*/SKILL.md`) | A repeatable task's procedure changes |

How the levels relate:

```mermaid
flowchart TD
    L1[Level 1: ai-engineering plugin<br/>spec, generic skills, templates] -->|aecs-bootstrap run| L2[Level 2: project AGENTS.md]
    L1 -->|agent-bootstrap skill| L3[Level 3: project skills]
    L2 --> H[Human developers]
    L2 --> A[AI coding agents]
    L3 --> A
    L2 --> Q[Independent quality checks: tests, architecture checks, CI]
```

Rules that keep the levels clean:

- A rule belongs at the highest level where it is always true. "Never print secrets" is Level 1. "SQL lives in `db/queries/`" is Level 2. "How to add a connector" is Level 3.
- Lower levels reference higher ones; they do not copy them.
- A rule that matters is backed by a check (test, linter, CI job, hook). Writing it down is not enforcing it.
