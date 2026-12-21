# ai-engineering — the AECS plugin

**AECS** is the *AI Engineering Constitution and Project Bootstrap Specification*: a reusable operating model for governing AI-assisted software engineering. This repository is the plugin that applies it.

Point a coding agent at any repository, run one skill, and it will discover the project, understand the business, assess the architecture and engineering maturity, verify the development environment, and generate a project-specific constitution (`AGENTS.md`), project skills, a verification strategy and an evidence-based readiness report. Language, framework, IDE and model agnostic.

> The model may change. The engineering operating model should remain reusable.

Status: v1.0.0, proposed specification. Maintained by Lumos Telos. Licence: Apache 2.0 (see `LICENSE` and `NOTICE`).

## Why

Coding agents write code well. That does not make them good engineers. They forget the business, re-derive the architecture every session, call "implemented" "verified", and spend money or mutate data while "investigating". AECS fixes this by putting the engineering process into the repository, where it survives model changes, new chats and handovers:

| Mechanism | Responsibility |
|-----------|----------------|
| `AGENTS.md` | Persistent instructions and governance (Level 2) |
| Skills | Specialised, loadable procedures (Levels 1 and 3) |
| Plugins | Packaging and distribution (this repo) |
| ADRs, requirements, flows | Decisions and behaviour as repository artefacts |
| Tests, architecture checks, CI | Enforcement and independent evidence |

A written rule is an instruction, not a control. AECS makes the agent say which check enforces each rule, and report status with evidence: *Proposed, Observed, Implemented, Tested, Verified, Formally Proved, Blocked, Unknown, Not Applicable*.

## Install (Claude Code)

```
/plugin marketplace add luxtelos/aecs
/plugin install ai-engineering@aecs
```

Then in any repository:

```
/ai-engineering:aecs-bootstrap
```

Pass an execution profile when you want to set scope (see [spec/execution-profiles.md](spec/execution-profiles.md)). Full install options, pinning and other clients: [docs/installation.md](docs/installation.md). Repository: <https://github.com/luxtelos/aecs>.

## What the plugin contains

```
.claude-plugin/plugin.json      plugin manifest (name: ai-engineering)
.claude-plugin/marketplace.json this repo is also a one-plugin marketplace (name: aecs)
skills/                         13 skills, one folder each
templates/                      8 files the skills copy into target projects
spec/                           AECS v1.0 normative text, overview, execution profiles
docs/                           installation, governance levels, technology priorities
scripts/validate.py             structural validation, run in CI
```

### Skills

| Skill | Spec | Produces in the target project |
|-------|------|--------------------------------|
| `aecs-bootstrap` | §23–25 | Runs all phases below in order; writes the final report `docs/aecs/engineering-assessment.md` |
| `project-discovery` | §3–4 | `docs/aecs/01-project-inventory.md`: capabilities, repository inventory, evidence |
| `business-discovery` | §5 | `docs/aecs/02-business-context.md`: problem, actors, rules, what is confirmed vs inferred |
| `business-flow` | §6 | `docs/business/workflows.md`: shorthand flows and Mermaid diagram |
| `requirements-engineering` | §7 | `docs/business/requirements.md`: requirements, acceptance criteria, traceability matrix |
| `architecture-assessment` | §8 | `docs/architecture/overview.md` and ADRs |
| `engineering-review` | §9, §16 | Maturity scores (0–4) and change review against naming and documentation standards |
| `environment-bootstrap` | §10 | `docs/development/setup.md`: verified tool versions and commands |
| `agent-bootstrap` | §11–13 | The project `AGENTS.md` and project-specific skills |
| `architecture-verification` | §14, §15, §19 | `docs/verification/*.md`: three-pillar verification plans and test strategy |
| `operational-safety` | §2, §13, §17, §18 | Execution plans for paid or irreversible actions; permission boundaries |
| `developer-onboarding` | §24.12 | `docs/development/onboarding.md`: one business flow traced through the code |
| `context-handover` | §20–21 | `docs/HANDOVER.md`: what was done, what must not be repeated, next safe action |

Each skill can be used alone. Invoke as `/ai-engineering:<skill>`.

### Templates

`templates/AGENTS.md`, `templates/SKILL.md`, `templates/functional-requirements.md`, `templates/architecture-decision.md`, `templates/verification-plan.md`, `templates/engineering-assessment.md`, `templates/handover.md`, `templates/execution-plan.md`. Skills fill these; they never invent their own shapes, so every AECS project looks the same to a new developer or agent.

## How it works

```mermaid
flowchart TD
    A[ai-engineering plugin] --> B[Discover project]
    B --> C[Understand business]
    C --> D[Evaluate architecture]
    D --> E[Assess engineering maturity]
    E --> F[Prepare development environment]
    F --> G[Generate project constitution AGENTS.md]
    G --> H[Generate project-specific skills]
    H --> I[Establish verification strategy]
    I --> J[Validate project readiness]
    J --> K[Human developers]
    J --> L[AI coding agents]
    J --> M[Independent quality checks]
```

Business comes first: objective → actors → use cases → decisions → rules → outcomes → interfaces → architecture → implementation → verification. Technology is chosen last and only against requirements.

Three governance levels keep rules where they belong ([docs/governance-levels.md](docs/governance-levels.md)):

1. **Universal constitution** (this plugin): engineering philosophy and safety rules.
2. **Project constitution** (`AGENTS.md` in the target repo): business, stack, architecture, project rules.
3. **Task procedures** (project skills): how to do a specific repeatable thing in that project.

## Safety model

The agent may read, inspect, run offline tests and edit project-local files. It must ask before installing global tools, enabling MCP servers or hooks, running migrations, changing public APIs or schemas, spending credits, deploying, publishing, deleting, or committing unless asked. Paid or irreversible actions follow: evidence → gap → cost estimate → scoped approval → record attempt → execute → preserve response → reconcile cost. Details: Spec §2 and §17, and the `operational-safety` skill.

## Verification stance

Assurance is proportional to risk, native tooling first. Three pillars: structure and effects, business-rule verification, orchestration and execution. Edict, Vera and Boruna are isolated proof-of-concept candidates, never production dependencies without an ADR. Runtime testing is never reported as a static proof. See [docs/technology-priorities.md](docs/technology-priorities.md).

## Read the specification

- [spec/AECS-v1.0-overview.md](spec/AECS-v1.0-overview.md): five-page summary.
- [spec/AECS-v1.0.md](spec/AECS-v1.0.md): the full normative text (25 sections). This is also a complete prompt: paste it into any capable agent that cannot load plugins.
- [spec/execution-profiles.md](spec/execution-profiles.md): autonomous bootstrap, greenfield, deep verification.

Background article: *AECS: My Experiences with Agentic Coding* (LinkedIn, December 2026).

## Contributing and validation

```bash
python3 scripts/validate.py
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for the skill authoring standard. Changes to skills bump `version` in `.claude-plugin/plugin.json` and add a line to [CHANGELOG.md](CHANGELOG.md).
