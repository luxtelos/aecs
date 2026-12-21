# Pillar B: business rule verification

Purpose: express a business decision as a small independent model, choose the weakest mechanism that gives enough assurance, and report exactly what that mechanism establishes (Spec §14, Pillar B).

## Contents

- What counts as a business decision
- Write the independent model
- Mechanisms, native first
- The assurance ladder
- Specialised candidate: Vera
- Reporting

## What counts as a business decision

Precise decisions such as eligibility, approval, rejection, identity matching, spending limits, transaction constraints, state transitions, data consistency requirements and access restrictions. If the change has none, Pillar B is No.

## Write the independent model

Write the rule separately from the implementation, in a few lines of plain notation or pseudo-code in the plan. Independence matters: a model derived by reading the code inherits the code's mistakes.

```
Inputs:         request amount, account daily total, account status
Preconditions:  amount > 0; status is known
Postconditions: approved implies daily total + amount <= daily limit
Invariants:     a closed account is never approved
```

Then list:

- **Valid examples**: inputs that must be accepted.
- **Invalid examples**: inputs that must be rejected.
- **Boundary examples**: values exactly at, just below and just above each limit; empty, zero, maximum, missing.
- **Deliberately wrong implementations**: small plausible mistakes the checks must catch, in the style of mutation testing. For example `<` instead of `<=`, ignoring the account status, using the per-request limit as the daily limit, rounding before instead of after summing. Run each one against your checks; every one must fail at least one check. A surviving wrong implementation shows a gap in the checks, not a correct rule.

Use synthetic data for every example.

## Mechanisms, native first

Pick the smallest mechanism that covers the risk. Escalate only when the risk justifies the cost.

| Mechanism | What it is | Ecosystem examples |
|-----------|-----------|--------------------|
| Example-based tests | Hand-picked inputs with expected outputs | The project's existing unit test framework |
| Contracts and assertions | Pre/postconditions checked at runtime | Language assertions, design-by-contract libraries, guard clauses with typed errors |
| Property-based testing | A stated property checked against many generated inputs, with shrinking to a minimal counterexample | Hypothesis (Python), fast-check (JavaScript/TypeScript), proptest (Rust), jqwik (Java), QuickCheck (Haskell and ports) |
| Exhaustive finite-domain testing | Enumerate every input when the domain is small (for example every pair of states and events) | A parameterised test over the full cross product |
| Model checking | Explore every reachable state of a small model | TLA+ with its model checker, Alloy |
| Constraint solvers | Ask a solver for an input that violates the rule; none found within the encoding means the property holds for that encoding | Z3 and similar SMT solvers |
| Static verification and formal specification languages | Prove a property of code or a specification for all inputs | Verification-aware languages and provers the team already knows |

Guidance:
- Most rules are well served by example tests plus a property-based test for the invariant. Reach for model checking when the risk is in interleavings or sequences of state transitions; reach for a solver or prover when the rule is arithmetic or logical and the cost of being wrong is high (money, access, legal).
- Installing a new tool needs approval first; read [tool-evaluation.md](tool-evaluation.md).
- A formal model is a second artefact that can drift from the code. If you use one, also run the model's examples against the native code after implementation.

## The assurance ladder

Strongest first. State the level achieved in the plan; never round up.

| Level | Establishes | Does not establish |
|-------|-------------|--------------------|
| Static proof | The stated property holds for all inputs, under the stated assumptions and encoding | That the assumptions match production, that the property is the right one, or that the deployed code matches the proved artefact |
| Exhaustive finite-domain test | Correct behaviour for every input in the enumerated domain | Anything outside that domain, including values the enumeration missed |
| Property-based test | No counterexample was found among the generated inputs | That none exists; generators can miss regions of the input space |
| Runtime validation | Violating inputs or states are detected or rejected when they occur in a running system | Anything in advance; it shows only that a guard exists, and failures surface in production |
| Example-based test | The listed cases behave as expected | Behaviour for any unlisted case |
| Unproved | Nothing; an assumption is recorded | Anything |

Runtime validation and testing answer different questions: tests give evidence before release, runtime validation limits damage after. A critical rule often needs both. Use the ladder to describe strength of evidence, not to choose one mechanism and drop the others.

Never represent runtime testing as a static proof. Report Formally Proved only for a static proof, and list its assumptions.

## Specialised candidate: Vera

Vera is a candidate for formally verifying selected, precise, high-value business properties. Treat it as an isolated proof-of-concept candidate only:

- Consider it after native contracts and property-based tests have been judged insufficient for the risk, and record why.
- Version 0.2.11 was evaluated during the first AECS project (December 2026). That is a historical data point, not a pin. Re-verify against the original repository before use.
- Run [tool-evaluation.md](tool-evaluation.md) first and obtain approval before installing.
- Keep it isolated, pinned, on synthetic data, out of production dependencies.
- A proof applies to the rule as modelled. A baseline demonstration on one rule is not verification of later rules.

## Reporting

For each rule, one summary row in the plan: business flow, rule, tool, version, positive case, negative case, result (Passed, Failed, Blocked, Not applicable, Unproved), remaining limitations, plus the assurance level achieved.
