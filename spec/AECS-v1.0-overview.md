# AECS v1.0 — Overview

AI Engineering Constitution and Project Bootstrap Specification.
A reusable operating model for governing AI-assisted software engineering.

Document status: proposed specification. Tool evaluations are identified as such, not treated as universal requirements. The full normative text is in [AECS-v1.0.md](AECS-v1.0.md). This page is the short form.

## Purpose

AECS defines how an AI agent should understand a software project, reason about its architecture, implement approved changes and produce evidence that the result satisfies the requirements. It is independent of programming language, framework, IDE and AI model.

> Core principle: the model may change. The engineering operating model should remain reusable.

## 1. Scope and intended outcomes

| Outcome | Expected result |
|---------|-----------------|
| Contextual understanding | Agents can reconstruct product purpose, actors, workflows, rules and constraints. |
| Continuity | Project knowledge and decisions persist in repository artefacts, not only chat history. |
| Architectural coherence | Implementation follows business-driven boundaries and documented decisions. |
| Modular capabilities | Task-specific knowledge and procedures can be loaded independently. |
| Verification | Changes are checked against explicit acceptance criteria using appropriate assurance. |
| Operational safety | Agent actions are bounded by permissions, approvals and resource limits. |
| Portability | The methodology applies across compatible tools and technology stacks. |

## 2. Business-first engineering sequence

Technology choices are implementation decisions, not business requirements.

```
Business objective → Actors → Use cases → Decisions → Rules and constraints → Outcomes
→ Interfaces → Architecture → Implementation → Verification
```

Unresolved assumptions are surfaced, never silently converted into implementation choices.

## 3. Repository as institutional memory

| Artefact | Responsibility |
|----------|----------------|
| README.md | Product purpose, business flows, setup and usage. |
| AGENTS.md | Persistent engineering instructions, conventions and governance. |
| SKILL.md | Task-specific agent procedures and specialised knowledge. |
| Functional requirements | Observable application behaviour and acceptance criteria. |
| Business rules | Decisions, constraints, conditions and invariants. |
| Architecture Decision Records | Decision, context, alternatives and rationale. |
| Tests | Executable evidence of expected behaviour. |
| Architecture checks | Evidence that structural constraints are respected. |

Each artefact has one responsibility. Do not duplicate a source of truth across prompts, README and skills.

## 4. Modular agent capabilities

Prefer project-local skills and progressive disclosure over one large prompt. A typical first set of project skills covers architecture conventions, external connectors, business workflows, functional requirements and data-ingestion review, named `<project>-<capability>`. Skill, manifest and packaging conventions must be adapted to the selected coding client, not assumed universal.

## 5. Governance: instructions, capabilities and enforcement

A written instruction is not a programmatic control.

| Mechanism | Responsibility |
|-----------|----------------|
| AGENTS.md | Persistent instructions. |
| Skills | Specialised knowledge and workflows. |
| Plugins | Packaging and distribution of capabilities. |
| MCP | Standardised tool interoperability. |
| Hooks | Automatic actions and enforcement points. |
| Subagents | Bounded delegation of work. |
| Structured outputs | Predictable machine-readable results. |
| Permissions | Operational access controls. |
| ADRs | Persistent architectural reasoning. |
| CI/CD | Independent quality gates. |

Governance rule: document expectations, enforce critical constraints programmatically where possible, verify outcomes independently.

## 6. Architectural principles

Pragmatic guidance, not mandates: domain-driven design and business vocabulary; ports and adapters; SOLID and dependency inversion; functional transformations where appropriate; separation of business logic and infrastructure; repository abstraction where justified; explicit composition roots; KISS, YAGNI and fail-safe design. Consult existing ADRs before introducing a new pattern, dependency or boundary.

## 7. Code readability and documentation

| Level | Required information |
|-------|----------------------|
| Module | Business responsibility and boundary. |
| Function | Behaviour, inputs, outputs, relevant side effects. |
| Business flow | Why an operation exists and how it contributes to the workflow. |

## 8. Verification and assurance

Assurance is proportional to risk. No single toolchain is mandated.

| Requirement | Possible assurance |
|-------------|--------------------|
| Function behaviour | Unit tests and type checks. |
| External integration | Integration tests and contract checks. |
| Data transformations | Schema validation and property-based tests. |
| Architectural boundaries | Dependency and architecture checks. |
| Security restrictions | Permission and security tests. |
| Critical business invariants | Formal verification where practical. |
| End-to-end workflows | System and operational verification. |

Experimental tool evaluations (candidates, not dependencies):

| Technology | Version evaluated | Intended assurance |
|------------|-------------------|--------------------|
| Edict | 1.23.3 | Structural, type and declared-effect checks. |
| Vera | 0.2.11 | Formal verification of selected business properties. |
| Boruna | 4.2.0 | Permission checks, execution recording and replay. |

Static proofs do not establish complete production correctness. Successful execution does not guarantee deterministic replay. Valid rule structure does not guarantee correct business meaning.

## 9. Operational and economic safety

Access to investigate is not authority to execute.

```
Discover evidence → Identify missing work → Estimate cost → Obtain scoped approval
→ Enforce limits → Record attempts → Execute → Verify → Reconcile cost
```

## 10. Evidence-based engineering status

| Status | Meaning |
|--------|---------|
| Proposed | Intended design or behaviour. |
| Observed | Found in an existing source or system. |
| Implemented | Code exists. |
| Tested | Relevant test executed. |
| Verified | Evidence satisfies acceptance criteria. |
| Formally proved | A precise property proved under stated assumptions. |
| Blocked | Unable to proceed. |
| Unknown | Insufficient evidence. |
| Not applicable | The check does not apply. |

Implementation, testing and verification are never reported as equivalent states.

## 11. Project bootstrap workflow

1. Read persistent engineering instructions.
2. Establish product purpose and business workflows.
3. Inspect functional requirements, business rules and acceptance criteria.
4. Review architecture and existing ADRs.
5. Identify relevant skills and available tools.
6. Inspect implementation, tests and architecture checks.
7. Identify gaps and unresolved assumptions.
8. Propose scoped work and required permissions.
9. Implement approved changes.
10. Run relevant tests and verification checks.
11. Update affected documentation and decisions.
12. Produce an evidence-based implementation report.

## 12. One methodology, many products

A product built with AECS is the product; AECS is the reusable engineering foundation. The same approach is meant to apply across very different systems, for example integrations, regulated applications, data platforms and enterprise software. Business requirements and technology stacks differ while the engineering governance stays consistent.

## 13. Adoption checklist

| Check | Bootstrap question |
|-------|--------------------|
| Business context | Are objectives, actors, use cases, rules and outcomes documented? |
| Repository context | Are README, AGENTS, requirements and ADRs present and consistent? |
| Agent capabilities | Are task-specific skills available and appropriately scoped? |
| Architecture | Are boundaries and material decisions documented? |
| Quality | Are acceptance criteria and relevant tests defined? |
| Enforcement | Are critical rules backed by automated controls where practical? |
| Permissions | Are external actions, production writes and spending scoped? |
| Evidence | Can the agent report what is implemented, tested and verified? |

## Closing principle

AECS governs how AI participates in software engineering, not merely how quickly it generates code. The model produces an implementation; the engineering constitution defines the context, constraints, controls and evidence governing that implementation.
