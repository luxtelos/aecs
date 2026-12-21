---
name: requirements-engineering
description: Produces docs/business/requirements.md, a set of traceable functional requirements with Given/When/Then/Must-not acceptance criteria, a traceability matrix linking each requirement to its business flow, code path and tests, and a non-functional requirements table. Use it after the business flows exist and someone asks to "write the requirements", "document what the system must do", "build a traceability matrix", "which requirements are tested", "what is verified", "turn these flows into acceptance criteria", "audit our FRD or PRD", or before planning a change that needs explicit acceptance criteria. Use it also when requirement documents exist but nobody knows which ones the code satisfies. Do not use it to discover business flows (use business-flow or business-discovery first), to judge structure (use architecture-assessment), to plan how a change will be proved before coding (use architecture-verification), or to score the whole repository (use engineering-review).
---

# Purpose

Turn the documented business flows into requirements that an agent or a reviewer can check one at a time. Each requirement says who acts, what goes in, what decision the system makes, what comes out, what must never happen, and where the code and tests for it live. The traceability matrix then shows, row by row, how far each requirement has actually travelled from intent to evidence. This matters because "the feature works" is usually a claim about one happy path; a requirement record makes the rejection, failure and retry paths visible, and makes untested behaviour obvious. See Spec §7.

# When to use this skill

Use it when:

- `docs/business/workflows.md` exists and the project has no requirement records, or has records that are not linked to code and tests.
- The user asks for requirements, acceptance criteria, an FRD (functional requirements document), a traceability matrix, or "what is actually verified".
- A change is about to be planned and its acceptance criteria are not written down.
- Requirement documents and code disagree and someone needs to see where.

Do not use it when:

- There are no business flows yet. Run `/ai-engineering:business-discovery` and `/ai-engineering:business-flow` first; requirements written without flows drift into technical task lists.
- The question is about structure, layering or dependencies. Use `/ai-engineering:architecture-assessment`.
- The question is how to prove a specific change before it is coded. Use `/ai-engineering:architecture-verification`.
- The user wants a score for the whole repository or a review of a diff. Use `/ai-engineering:engineering-review`.

# Required context

- The project's `AGENTS.md`, if present, for naming conventions and where documentation lives.
- `docs/business/workflows.md`, produced by the business-flow skill. Each flow line has the form `Use case (status): Input → Business action → Observable result`.
- `docs/aecs/02-business-context.md`, produced by the business-discovery skill: objective, actors, rules, constraints and open assumptions.
- Any existing requirement documents (FRD, PRD, specification, issue tracker exports, user stories, README feature lists).

Terms used here:

- A **requirement** is one observable behaviour the system must show, stated in business language.
- A **business capability** is a group of related requirements that delivers one business outcome, such as "invoice settlement".
- **Traceability** means you can follow a link from a requirement to the flow it serves, the code that implements it and the test that checks it.
- A **non-functional requirement** (NFR) is a quality the system must have, such as performance or auditability, rather than a behaviour.

# Inputs

- `docs/business/workflows.md` (from business-flow).
- `docs/aecs/02-business-context.md` (from business-discovery).
- Existing requirement documents anywhere in the repository or linked from it.
- Source code and test files, read only.
- Test run output, only if tests were run in this session under the project's approved commands. Running existing isolated, offline tests is within Spec §2 autonomy; anything that touches live systems, spends credits or needs new tools requires you to obtain approval first.

# Procedure

1. **Inventory existing requirements.** Search for requirement documents and for identifier patterns already in use (for example `REQ-`, `FR-`, `US-`, numbered headings, ticket keys). Record every identifier you find and where it lives. Why: identifiers are referenced from tickets, commits and conversations outside the repository; changing them breaks those links silently.

2. **Choose the identification scheme.** Preserve existing identifiers exactly, including their gaps and odd numbering. Only when the project has no identifiers at all, propose `FR-<capability>-<nn>`, where `<capability>` is a short business noun from the flows (for example `FR-settlement-03`). Mark the scheme itself as Proposed in the document header so a human can reject it. Never renumber to make the list look tidy.

3. **Derive candidate requirements from the flows.** Walk `docs/business/workflows.md` line by line. Each primary path usually yields one requirement; each rejection, failure, retry or skip path that changes the outcome yields its own requirement or its own acceptance criterion. Cross-check against existing documents so you merge rather than duplicate.

4. **Fill the per-requirement record.** Copy one block per requirement from `templates/functional-requirements.md` and fill all sixteen fields:
   1. Requirement ID
   2. Business capability
   3. Actor
   4. Starting condition
   5. Input
   6. Expected decision
   7. Expected result
   8. Rejection conditions
   9. Failure behaviour
   10. Retry behaviour
   11. Data that must remain unchanged
   12. Relevant code path
   13. Supporting tests
   14. Implementation status
   15. Verification status
   16. Remaining gap

   Write "Unknown" in a field you cannot fill from evidence, and say what evidence is missing in the remaining gap. An honest Unknown is useful; a guessed value is a defect that someone will later trust.

5. **Locate the code path.** For each requirement, find the entry point and the function or module where the expected decision is made. Record it as `path/to/file:symbol`. Search by business nouns from the flow first, then by the observable result (a status value, a record type, a message). If several code paths compete, list them and flag the ambiguity rather than choosing one.

6. **Locate the supporting tests.** Find tests that assert the expected result or the rejection condition, not tests that merely call the same function. Record them as `test/file::test name`. Record whether each was executed in this session and what the outcome was.

7. **Write acceptance criteria.** Use exactly this shape for each criterion:

   ```
   Given:    <starting condition in business terms>
   When:     <the actor's input or the triggering event>
   Then:     <the observable result>
   Must not: <the forbidden side effect or outcome>
   ```

   The Must-not line is mandatory. It captures the damage a wrong implementation would do (a duplicate charge, an overwritten record, a message sent twice) and it is usually the line that a happy-path test never checks. Write one criterion per meaningful path, not one per requirement.

8. **Assign statuses from evidence.** Use the AECS status vocabulary exactly: Proposed, Observed, Implemented, Tested, Verified, Formally Proved, Blocked, Unknown, Not Applicable. Apply these two rules without exception:
   - A test that exists is not a test that was executed. A requirement reaches Tested only when the relevant test ran in this assessment and you saw the result. A test file you only read leaves the status at Implemented, with "test exists, not executed" in the gap.
   - One successful example does not verify a capability. Verified means the evidence covers the acceptance criteria, including rejection and failure paths. A single passing happy-path test, a manual demo or one good production record supports Tested at most, for that path only.

   Keep implementation status and verification status in separate fields. They answer different questions.

9. **Record the source of truth.** For each requirement, state whether it was confirmed by a stakeholder, inferred from the implementation, planned, or an unverified assumption, and cite the evidence. Requirements inferred from code describe what the system does, not necessarily what the business wants; say so.

10. **Build the traceability matrix.** One row per requirement with the columns `Requirement | Business flow | Implementation | Test | Status | Gap`. Use the flow name exactly as written in `docs/business/workflows.md` so the link can be searched. The matrix is the summary a reviewer reads first; keep it consistent with the detailed records.

11. **Evaluate non-functional requirements.** Fill the NFR table from the template for the fourteen areas: performance, reliability, security, privacy, availability, cost, auditability, accessibility, maintainability, recoverability, data integrity, scalability, interoperability and regulatory obligations. For each, record the stated requirement (or "none stated"), the evidence, and a status. Mark an area Not Applicable only with a one-line reason; for example, accessibility for a headless batch job.

12. **Surface open questions.** Collect every requirement marked Unknown, every conflict between documents and code, and every assumption that only a stakeholder can resolve. List them at the end of the document as decisions for the user. Do not resolve business ambiguity by picking the interpretation the code happens to implement.

# Business rules

- Preserve existing requirement identifiers and their meaning. Propose `FR-<capability>-<nn>` only when no scheme exists.
- Requirements describe observable business behaviour. Implementation detail goes in the code-path field, not in the requirement text.
- Every requirement traces to at least one business flow, or it is flagged (see Negative cases).
- Status words come only from the AECS vocabulary, with the meanings in Spec §7 and the overview §10. Implemented, Tested and Verified are never treated as equivalent.

# Constraints

- Do not change source code, tests or existing requirement documents in place. Write the new record to the output path and reference the originals.
- Do not delete or rename an existing requirement because it looks obsolete. Mark it and ask.
- Do not run tests that need live services, credentials, paid APIs or unknown scripts. Obtain approval first, per Spec §2. Reading test files is always allowed.
- Do not read secrets or environment files with real values to "check" a requirement.
- Do not raise a status to make the matrix look complete.

# Negative cases

- **A requirement that cannot be traced to any flow.** Keep it, set its business flow to "None found", and add it to the open questions. It is one of three things: a missing flow (send it back to the business-flow skill), a technical task dressed as a requirement (move it out), or dead scope (ask before removing). Do not invent a flow to make the row look complete.
- **A requirement contradicted by the code.** Record both: the requirement text as documented and the behaviour the code shows, with file and symbol. Set implementation status to Observed (for the conflicting behaviour) or Unknown, never Implemented, and raise it as a user decision. Do not edit the requirement to match the code, and do not edit the code to match the requirement; either could be the bug.
- **A requirement with no observable output.** For example "the system shall be robust" or "data is processed correctly". Rewrite it as a Proposed requirement with an observable result and a Must-not line, keep the original wording beside it, and ask the user to confirm. If no observable result can be named, move it to the NFR table or mark it Blocked with the reason.
- **No business flows exist.** Stop and run the business-flow skill first. Requirements built straight from code only restate the implementation.
- **Tests cannot be executed** (missing tool, needs approval, needs a live system). Record the tests as existing, leave the status at Implemented, and say why execution was blocked. Do not substitute a weaker check silently.

# Verification

- Every requirement block has all sixteen fields, with "Unknown" rather than blanks.
- Every acceptance criterion has a Given, When, Then and Must-not line.
- Every row in the traceability matrix matches its detailed block (same ID, flow, code path, test, status).
- Every flow name in the matrix appears verbatim in `docs/business/workflows.md`, or the row is flagged "None found".
- Every code path and test reference points to a file and symbol that exist. Check with a search, not from memory.
- No requirement is Tested without a recorded execution in this session; no requirement is Verified on the strength of a single example.
- Pre-existing identifiers in the original documents still appear unchanged.

# Expected output

`docs/business/requirements.md`, filled from `templates/functional-requirements.md`, containing:

1. A header stating the identifier scheme (preserved or Proposed) and the date and commit assessed.
2. The requirement index.
3. One detailed block per important requirement, with acceptance criteria and source of truth.
4. The traceability matrix.
5. The non-functional requirements table.
6. Open questions and decisions required from the user.

If the project already keeps requirements elsewhere, write the record there instead and adapt the layout, keeping the same fields.

# Completion criteria

- [ ] `docs/business/requirements.md` exists and follows `templates/functional-requirements.md`.
- [ ] Existing identifiers are preserved; any new scheme is marked Proposed.
- [ ] Each important requirement has all sixteen fields and at least one Given/When/Then/Must-not criterion.
- [ ] The traceability matrix covers every requirement and every primary flow.
- [ ] Statuses use the AECS vocabulary, and the tested-versus-existing and one-example rules are applied.
- [ ] The NFR table covers all fourteen areas, with reasons for each Not Applicable.
- [ ] Untraceable, contradicted and unobservable requirements are listed as open questions for the user.
