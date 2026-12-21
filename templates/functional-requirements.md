# Functional Requirements

<!--
AECS functional requirement record. One block per requirement.
Preserve existing IDs. If none exist, use a short stable scheme such as
FR-<capability>-<nn>. Status uses the AECS vocabulary: Proposed, Observed,
Implemented, Tested, Verified, Formally Proved, Blocked, Unknown, N/A.
"Tested" means a test was executed in this assessment, not that one exists.
-->

## Requirement index

| ID | Business capability | Short name | Implementation status | Verification status |
|----|--------------------|------------|-----------------------|---------------------|
| FR-<cap>-01 | <capability> | <short name> | <status> | <status> |

---

## FR-<cap>-01 — <Short name>

| Field | Value |
|-------|-------|
| Business capability | <capability> |
| Actor | <who initiates> |
| Starting condition | <state before> |
| Input | <business input> |
| Expected decision | <the rule applied> |
| Expected result | <observable outcome> |
| Rejection conditions | <when the input must be refused> |
| Failure behaviour | <what happens on error> |
| Retry behaviour | <safe to retry? idempotent?> |
| Data that must remain unchanged | <invariants> |
| Relevant code path | `<file:symbol>` |
| Supporting tests | `<test file::test name>` |
| Implementation status | <status> |
| Verification status | <status> |
| Remaining gap | <what is missing> |

### Acceptance criteria

```
Given:    <precondition>
When:     <action>
Then:     <observable result>
Must not: <forbidden side effect or outcome>
```

### Source of truth

<Confirmed by stakeholder | Inferred from implementation | Planned | Unverified assumption>
Evidence: <file, document, issue, conversation>

---

## Traceability matrix

| Requirement | Business flow | Implementation | Test | Status | Gap |
|-------------|---------------|----------------|------|--------|-----|
| FR-<cap>-01 | <flow name> | `<path>` | `<test>` | <status> | <gap> |

## Non-functional requirements

| Area | Requirement | Evidence | Status |
|------|-------------|----------|--------|
| Performance | | | |
| Reliability | | | |
| Security | | | |
| Privacy | | | |
| Availability | | | |
| Cost | | | |
| Auditability | | | |
| Accessibility | | | |
| Maintainability | | | |
| Recoverability | | | |
| Data integrity | | | |
| Scalability | | | |
| Interoperability | | | |
| Regulatory obligations | | | |
