---
name: architecture-assessment
description: Produces docs/architecture/overview.md, an evidence-based assessment of a project's current architecture, dependency direction, strengths, weaknesses, a justified target architecture with prioritised changes and a Mermaid diagram, plus Proposed ADRs in docs/architecture/decisions/. Use it when someone asks to "review the architecture", "map the modules", "is this layered correctly", "where does business logic live", "should we use ports and adapters / DDD / microservices", "what should we refactor first", "draw the architecture", or when an agent meets an unfamiliar codebase and must understand its boundaries before planning structural work. Use it before any substantial refactor is proposed. Do not use it to perform the refactor, to plan proof for one specific change (use architecture-verification), to write requirements (use requirements-engineering), to score the whole repository (use engineering-review), or to explore an unknown repository's layout from scratch (use project-discovery first).
---

# Purpose

Describe the architecture the project actually has, judge it against the business it serves, and recommend only the structural changes that evidence justifies. The output gives future contributors a map of boundaries and dependency direction, and gives decision-makers a short, prioritised list of changes with their migration and compatibility cost. This matters because architectural advice without evidence tends to import a favourite pattern rather than fix a real problem. See Spec §8 and the overview §6 for the principles applied.

# When to use this skill

Use it when:

- The project has no architecture description, or the description no longer matches the code.
- Someone asks whether the structure is sound, which pattern fits, or what to refactor first.
- A planned change crosses module boundaries and nobody can say which way dependencies should point.
- An agent is about to propose a new dependency, layer or service and needs the existing decisions first.

Do not use it when:

- The repository itself is still unknown. Run `/ai-engineering:project-discovery` first.
- You need to decide how one specific change will be proved before it is coded. Use `/ai-engineering:architecture-verification`.
- You need requirements or acceptance criteria. Use `/ai-engineering:requirements-engineering`.
- You need a maturity score or a diff review. Use `/ai-engineering:engineering-review`.

# Required context

- The project's `AGENTS.md`, if present, and any existing ADRs (Architecture Decision Records: short documents recording one decision, its context, the options and the rationale). Read existing ADRs before proposing anything; a pattern that looks odd may be a deliberate, recorded choice.
- `docs/business/workflows.md` and `docs/aecs/02-business-context.md`, so boundaries can be judged against business capabilities rather than technical taste.
- `docs/business/requirements.md`, if present, so ADRs can cite affected requirement IDs.

Terms used here:

- **Boundary**: a line in the code across which callers must use a defined interface.
- **Dependency direction**: which module imports or calls which. The usual goal is that business logic does not depend on infrastructure.
- **Composition root**: the one place where the application creates its concrete dependencies and wires them together.

# Inputs

- Source tree, dependency manifests and lockfiles, build files, configuration templates, read only.
- Existing architecture documents, diagrams and ADRs.
- Business flows and requirements from the sibling skills.
- Existing architecture checks or import rules, if any.

# Procedure

The assessment is read-only. Do not refactor, move files, rename symbols or add abstractions during the assessment, even small ones. Why: a refactor mixed into an assessment changes the thing being assessed, hides the evidence for the recommendation and skips the approval that Spec §2 requires for substantial architecture changes.

1. **Read the decisions that already exist.** List every ADR and architecture note with its status. Note which decisions are enforced by a check and which are documented only.

2. **Map the current architecture.** Identify each of the following and record where it lives (path and symbol) or that it is absent:
   1. Business capability boundaries
   2. Application boundaries
   3. Domain models
   4. Business services
   5. Application use cases
   6. Public interfaces (APIs, CLIs, events, file formats)
   7. External integrations
   8. Persistence boundaries
   9. Data transformation logic (parsing, cleaning, normalisation, validation, conversion)
   10. Dependency direction
   11. Configuration ownership
   12. Application bootstrap
   13. Error handling
   14. Retry behaviour
   15. Transaction boundaries
   16. External side effects
   17. Testing boundaries

   Trace at least one primary business flow from its entry point to its final side effect. Following a real flow exposes the true layering faster than reading folder names, which often promise a structure the code does not have.

3. **Evaluate dependency direction.** Build the import or call graph between top-level modules using the language's own tools where they are already installed, or a text search for import statements otherwise. Do not install new analysis tools without approval. Then answer:
   - Does business logic import database drivers, HTTP clients, framework request objects or SDKs?
   - Do adapters depend on the domain, or the other way round?
   - Are there cycles between modules?
   - Is there one composition root, or are dependencies created inside business code?
   Record each answer with the file and line that shows it.

4. **Classify code into layers.** Sort the main modules into domain, application, ports, adapters, transformations and bootstrap where those distinctions are meaningful. Read `references/anti-patterns.md` when classifying: it defines each layer and gives the test "can this be unit-tested without a database, API account or network?".

5. **Evaluate pattern suitability.** For each of the patterns in Spec §8 (domain-driven design, functional programming, SOLID, ports and adapters, repository, dependency inversion, separation of concerns, modular architecture, explicit configuration, deterministic business logic, idempotent operations, immutable data), decide whether it is present, whether it fits, and whether introducing it would pay for itself here. Read `references/patterns.md` when a pattern looks worth recommending: it states when each one is justified and when it is not. "Not needed" is a valid and frequent answer.

6. **Check for anti-patterns.** Read `references/anti-patterns.md` and run its detection searches. Record each hit with evidence. A smell is a lead, not a verdict; confirm it by reading the code.

7. **Write the ten deliverables** into `docs/architecture/overview.md`, in this order:
   1. Current architecture: components, responsibilities and boundaries as they are today.
   2. Current dependency flow: which module depends on which, including any cycles.
   3. Architectural strengths: what is sound and should be kept. Name these explicitly so later work does not undo them.
   4. Architectural weaknesses supported by evidence: each with file and symbol, the business risk it creates, and the flow or requirement it affects. Leave out weaknesses you cannot evidence.
   5. Proposed target architecture: the smallest structure that removes the evidenced weaknesses. Not an ideal architecture.
   6. Recommended changes in priority order: ranked by business risk reduced and developer value, with rough effort.
   7. Changes that are unnecessary: patterns or rewrites someone might expect but that the evidence does not justify, and why. This section prevents churn.
   8. Migration implications: order of steps, what can be done incrementally, and what must be done at once.
   9. Compatibility implications: effects on public APIs, schemas, events, file formats, identifiers and stored data. Any of these needs approval before change, per Spec §2.
   10. A Mermaid diagram of the proposed architecture, and of the current one when they differ materially.

   Example diagram shape:

   ```mermaid
   flowchart LR
     Entry[Entry points] --> App[Application use cases]
     App --> Domain[Domain rules]
     App --> Ports[Ports]
     Adapters[Adapters: database, APIs, files] -.implements.-> Ports
     Boot[Composition root] --> Entry
     Boot --> Adapters
   ```

8. **Propose ADRs.** For each recommended change that is material (crosses a boundary, adds or removes a dependency, changes a public contract or sets a lasting convention), write one ADR from `templates/architecture-decision.md` into `docs/architecture/decisions/ADR-<nnn>-<slug>.md`. Continue the existing numbering if ADRs already exist; otherwise start at `001`. Use a short kebab-case slug, for example `ADR-004-keep-sql-in-named-query-files.md`. Set Status to Proposed. Always include the "do nothing" option, and fill the Enforcement section honestly: "Not enforced; documented only" is better than implying a control that does not exist.

9. **Hand off.** List the decisions that need a human (anything touching public APIs, schemas, dependencies or substantial restructuring) and point to `/ai-engineering:architecture-verification` for planning how each approved change will be proved.

# Business rules

- Boundaries follow business capabilities first and technical layers second.
- Every weakness cites evidence; every recommendation traces to a weakness or a requirement.
- Patterns are recommended only with a stated justification for this project. Spec §8 forbids mandating a pattern without one.
- Existing ADRs stand until a new ADR supersedes them. Do not contradict an accepted ADR silently.
- Status words for findings use the AECS vocabulary: an architecture you saw in code is Observed; a target is Proposed.

# Constraints

- Do not refactor, move, rename or delete code during the assessment.
- Do not add dependencies, analysis tools or hooks. Obtain approval first if one is genuinely needed.
- Do not propose microservices where a modular application is sufficient.
- Do not recommend an interface for every function or a wrapper that only renames an operation.
- Do not read secrets to understand configuration; read templates and the code that loads configuration.
- Do not run unknown scripts or build steps to "see what happens". Reading is enough for an assessment.

# Negative cases

- **No evidence for a suspected weakness.** Leave it out of the weaknesses list, or record it as an open question with status Unknown. Do not pad the list.
- **The project is small and its structure is fine.** Say so. A short overview with a strengths list and an empty recommended-changes list is a correct outcome.
- **An accepted ADR conflicts with your recommendation.** Keep the ADR, explain the conflict, and propose a superseding ADR only if the evidence is strong. The humans who accepted it may know something the code does not show.
- **The user asks you to "just fix it" mid-assessment.** Finish the assessment first, then treat the fix as a separate, approved change with its own verification plan.
- **The architecture is genuinely functional (pipelines of transformations) rather than object-oriented.** Assess it on its own terms. Do not recommend classes, repositories or domain objects to make it look conventional.

# Verification

- Every one of the seventeen identification items has a location or an explicit "absent".
- Every weakness and dependency claim cites a file and symbol that exist (check with a search).
- Every recommended change traces to an evidenced weakness or a requirement ID.
- The Mermaid diagram renders: matching brackets, one node per component, arrows in the dependency direction.
- Every proposed ADR file exists at `docs/architecture/decisions/ADR-<nnn>-<slug>.md`, uses the template headings and is marked Proposed.
- `git status` (or the equivalent) shows changes only under `docs/architecture/`.

# Expected output

- `docs/architecture/overview.md` with the ten deliverables in order, the layer classification and the anti-pattern findings.
- Zero or more `docs/architecture/decisions/ADR-<nnn>-<slug>.md` files from `templates/architecture-decision.md`, each Proposed.
- If the project keeps architecture documents elsewhere, write there and keep the same content.

# Completion criteria

- [ ] The current architecture and dependency flow are described with evidence.
- [ ] Strengths, evidenced weaknesses, target, prioritised changes, unnecessary changes, migration and compatibility are all present.
- [ ] A Mermaid diagram is included where it adds understanding.
- [ ] Each material recommendation has a Proposed ADR with a do-nothing option and an honest Enforcement section.
- [ ] No source code was changed.
- [ ] Decisions needing human approval are listed.
