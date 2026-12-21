# Verification Plan — <change or capability name>

<!--
AECS pre-implementation verification (Spec section 14). Fill before changing
behaviour. A change may need zero, one, two or three pillars. Select the
smallest mechanism that covers the risk. Never report runtime testing as a
static proof.
-->

## Change summary

| Field | Value |
|-------|-------|
| Business flow | <Input → action → result> |
| Requirement IDs | <FR-...> |
| Change type | <new rule / changed rule / integration / orchestration / refactor> |
| Risk if wrong | <money, data loss, privacy, legal, reputation, none> |

## Pillar classification

| Pillar | Applicable? | Why |
|--------|-------------|-----|
| A. Syntax, structure and effects | Yes / No | <generated code, config, schema, declared side effects?> |
| B. Business rule verification | Yes / No | <eligibility, approval, limits, state transition, identity?> |
| C. Orchestration and execution | Yes / No | <multi-step, paid actions, retries, replay, audit?> |

## Pillar A — Structure and effects

| Check | Native tool | Positive case | Negative case | Result | Limitation |
|-------|-------------|---------------|---------------|--------|------------|
| Required fields present | <schema validator / type checker> | | | | |
| Invalid structure rejected | | | | | |
| Side effects declared and permitted | | | | | |

## Pillar B — Business rule model

Rule as an independent model:

```
Inputs:         <...>
Preconditions:  <...>
Postconditions: <...>
Invariants:     <...>
```

| Example | Kind | Expected | Mechanism | Result |
|---------|------|----------|-----------|--------|
| <case> | valid | accept | <example test / property test / contract / solver> | |
| <case> | invalid | reject | | |
| <case> | boundary | <accept/reject> | | |
| <case> | deliberately wrong implementation | detected | | |

Assurance level achieved: Static proof / Runtime validation / Exhaustive finite test / Property-based / Example-based / Unproved

## Pillar C — Orchestration

| Property | Mechanism | Positive case | Negative case | Result |
|----------|-----------|---------------|---------------|--------|
| Denied action stays blocked | | | | |
| Missing prerequisite prevents execution | | | | |
| Completed action not repeated | | | | |
| Retry does not duplicate external action | | | | |
| Failed action stays observable | | | | |
| Recorded result distinguishable from new execution | | | | |
| Replay performs no unintended external operation | | | | |
| Divergence detected | | | | |
| Recovery preserves prior evidence | | | | |

## Specialised tool candidates (only if native tooling is insufficient)

| Tool | Pillar | Repo verified | Release verified | Pinned version | Isolated from prod deps | Approval obtained |
|------|--------|---------------|------------------|----------------|-------------------------|-------------------|
| <Edict / Vera / Boruna / other> | | | | | | |

## Summary

Business flow | Rule | Tool | Version | Positive case | Negative case | Result | Remaining limitations
--- | --- | --- | --- | --- | --- | --- | ---
| | | | | | | |

Status values: Passed, Failed, Blocked, Not applicable, Unproved.

## Post-implementation

<Equivalent examples run against the native application code and its tests. Command, scope, result.>
