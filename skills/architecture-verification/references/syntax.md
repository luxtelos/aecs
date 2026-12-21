# Pillar A: syntax, structure and effects

Purpose: decide whether a change carries structural or side-effect risk and check it with the project's native tooling before reaching for anything new (Spec §14, Pillar A).

## What counts as structure or effects risk

The change produces or changes any of:

- Agent-generated executable rules (decision tables, expressions, scripts an agent wrote).
- Machine-readable configuration (deployment manifests, feature flags, pipeline definitions).
- Generated code (client stubs, ORM models, serialisers).
- Structured policies (access policies, routing rules, validation rules stored as data).
- Schema-driven transformations (mapping one data shape to another).
- Typed workflows (step definitions with typed inputs and outputs).
- Declared side effects (a function or step that says it writes, sends, charges or deletes).

If none apply, Pillar A is No. Record the reason and move on.

## Required assurance

Where Pillar A applies, the checks must show:

1. Correct structure.
2. Correct field types.
3. Required fields present.
4. Invalid structures rejected.
5. Side effects explicitly permitted, and undeclared ones refused or flagged.
6. Diagnostics name the offending location: file, line, path or field (for example `orders[3].amount`). A message like "invalid input" is not enough, because an agent or reviewer cannot act on it and will be tempted to guess.

## Native tooling first

Use what the project already has. Escalate only when it cannot express the risk.

| Need | Native mechanism | Ecosystem examples |
|------|------------------|--------------------|
| Code shape and types | Compiler, type checker | `tsc --noEmit`, mypy or pyright, `cargo check`, `javac` |
| Data and config shape | Schema validator | JSON Schema validators, pydantic, zod, serde with strict deserialisation |
| Suspicious patterns, forbidden calls | Static analyser, linter | ESLint rules, Ruff or Pylint, Clippy, ArchUnit-style dependency rules |
| Generated code correctness | Code generation validator, round-trip test | Regenerate and diff; compile generated output in CI |
| Side effects | Effect system or capability boundary | Typed effect or IO types where the language has them; ports and adapters so effects can only happen through injected interfaces; lint rules forbidding direct network or filesystem calls in domain modules |

Where a language has no effect system, approximate one: put effects behind interfaces, inject them, and add a dependency or architecture check that fails when domain code imports an infrastructure module directly. Say in the plan that this is a structural approximation, not a type-level guarantee.

## Writing a positive and a negative case

Every check needs both. A check with only positive cases cannot show it would catch anything.

- **Positive case**: a minimal valid artefact that must be accepted. Keep it small so a failure points at one cause.
- **Negative case**: the same artefact with exactly one defect, which must be rejected with a diagnostic naming the defect's location. Typical single defects:
  - Required field removed.
  - Field present with the wrong type (string where a number is expected).
  - Unknown field added, where the schema forbids extras.
  - Value outside an enumerated set.
  - A step that performs a side effect it did not declare.

Record in the plan: the check, the native tool and its version, the positive case, the negative case, the result, and the limitation. Example limitations:
- "Schema enforces shape, not business meaning; Pillar B still applies."
- "Type checker runs in CI only; local runs may skip it."
- "Effect boundary is enforced by an import rule, which a dynamic import could bypass."

Run the negative case first if you can. If it passes when it should fail, the check is not wired up.

## Specialised candidate: Edict

Edict is a candidate for checking structure, types and declared effects in machine-oriented structured programs, such as rules an agent generates. Treat it as an isolated proof-of-concept candidate only:

- Consider it only after native tooling has been shown not to cover the risk, and record why.
- Version 1.23.3 was evaluated during the first AECS project (December 2026). That is a historical data point, not a pin. Re-verify the current release against the original repository before use.
- Run [tool-evaluation.md](tool-evaluation.md) first and obtain approval before installing.
- Keep it in an isolated location, pinned, with synthetic data, and out of production dependencies.
- Its output is evidence about structure and effects only. It does not establish business correctness.

## Limits of Pillar A

Valid structure does not guarantee correct business meaning. A perfectly typed refund rule can still refund the wrong amount. If the change also contains a decision, Pillar B applies; read [verification.md](verification.md).
