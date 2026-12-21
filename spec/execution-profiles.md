# AECS Execution Profiles

An execution profile is a short block you append to the AECS prompt (or pass to the `ai-engineering:aecs-bootstrap` skill) to set the scope and autonomy for a run. Pick one. Add project-specific limits below it if needed.

## Profile 1 — Autonomous engineering bootstrap (recommended default for existing projects)

```
EXECUTION PROFILE: AUTONOMOUS ENGINEERING BOOTSTRAP

You are authorised to perform safe, reversible, project-local setup.

Create or improve:

- AGENTS.md.
- Project-specific agent skills.
- Developer onboarding documentation.
- Architecture documentation.
- Business-flow documentation.
- Functional requirement traceability.
- Local verification guidance.
- Reproducible development setup using approved dependencies.

Preserve existing application behaviour and technology choices.

Do not perform substantial application refactoring.

Do not install global tools, enable MCP servers, enable automatic hooks,
change canonical schemas, spend external credits or deploy anything
without explicit approval.

Proceed without waiting for confirmation on routine authorised tasks.
```

## Profile 2 — Greenfield project

```
EXECUTION PROFILE: GREENFIELD PROJECT

This is a new project.

Begin with business discovery rather than selecting a programming language.

Help me establish:

- Business objectives.
- Actors.
- Business terminology.
- Use cases.
- Business rules.
- Functional requirements.
- Non-functional requirements.
- Acceptance criteria.
- Architecture options.
- Technology selection criteria.
- Development environment.
- Testing strategy.
- AI engineering constitution.
- Project-specific agent skills.
- Verification mechanisms.

Compare technology options against actual requirements.

Propose a minimal viable architecture.

Do not scaffold the full application until the business scope and
architecture have been agreed.

Avoid prematurely introducing distributed systems, complex frameworks,
multiple services or unnecessary abstraction layers.
```

## Profile 3 — Deep architecture and verification setup

```
EXECUTION PROFILE: ARCHITECTURE AND VERIFICATION

Perform a detailed architecture assessment.

Pay particular attention to:

- Business-oriented interfaces.
- Domain behaviour.
- Functional transformations.
- Ports and adapters.
- Repository boundaries.
- Dependency inversion.
- External side effects.
- Workflow orchestration.
- Transaction boundaries.
- Recovery and idempotency.
- Cost governance.
- Formal business-rule verification.

Evaluate the project's native verification capabilities first.

Additionally evaluate Edict, Vera and Boruna as isolated proof-of-concept
candidates where applicable.

Verify their current releases against original repositories and official
documentation.

Do not assume that previously tested versions remain the best choices.

Prepare project-specific synthetic verification examples containing
positive, negative and boundary cases.

Obtain approval before installing specialised external tools.

Do not introduce these tools as production dependencies without a
separate architecture decision.
```

## Choosing a profile

| Situation | Profile |
|-----------|---------|
| Existing repository, want AGENTS.md, skills, docs, verified setup | 1 |
| Empty repository or idea stage | 2 |
| Existing repository with money-moving, data-mutating or regulated logic | 3 (after 1) |
