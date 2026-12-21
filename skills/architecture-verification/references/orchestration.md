# Pillar C: orchestration and execution

Purpose: show that multi-step and external actions stay safe under denial, missing prerequisites, retries, failure, replay and recovery (Spec §14, Pillar C).

## What counts as orchestration risk

The change involves any of: multiple dependent steps, paid external actions, database mutations, retries, recovery, side effects, approvals, audit trails, deterministic replay, or long-running workflows. If none apply, Pillar C is No.

Running these checks must never itself perform a real paid or external action. Use synthetic data and fake or recorded transports. Anything that would touch a live system goes through `/ai-engineering:operational-safety` and needs approval first.

## The nine required assurances

Each needs a positive case (correct behaviour happens) and a negative case (the unsafe path is shown to be blocked or detected).

| # | Assurance | Example negative case |
|---|-----------|-----------------------|
| 1 | Denied actions remain blocked | An action whose approval was refused is retried by a later step; it must still be refused |
| 2 | Missing prerequisites prevent execution | Step 3 runs without step 2's output; it must stop with a clear error, not proceed with defaults |
| 3 | Completed actions are not repeated unnecessarily | Rerunning a finished workflow performs no second charge, send or write |
| 4 | A retry does not accidentally duplicate an external action | The transport fails after the provider accepted the request; the retry must not create a second external effect |
| 5 | Failed actions remain observable | A failed step leaves a record with its error, not a silent gap |
| 6 | Recorded results are distinguishable from new execution | A result read from a recording or cache is labelled as such, never reported as a fresh run |
| 7 | Replay performs no unintended external operations | Replaying a recorded run against a transport that fails on any call completes without calling it |
| 8 | Divergence is detected | Replay with a changed input or changed code path reports a mismatch instead of continuing quietly |
| 9 | Recovery preserves prior evidence | Resuming after a crash keeps earlier attempt records and responses; it does not overwrite them |

Never assume a timeout means the operation did not occur. A timeout means the outcome is unknown. Test this explicitly: simulate a provider that applies the action and then times out, and check that the workflow marks the step uncertain and reconciles (for example by querying the provider with the idempotency key) rather than blindly retrying.

## Native mechanisms

Prefer what the project already uses. Escalate only when it cannot express the risk.

| Mechanism | Use it for | Notes |
|-----------|-----------|-------|
| Mock or fake transports | Assurances 1 to 5: inject failures, timeouts, duplicate responses, slow responses | Make the fake record every call so tests can assert call counts |
| Recorded fixtures (VCR-style cassettes) | Assurances 6 to 8: replay real-shaped responses offline | Strip secrets and personal data from recordings; configure playback to fail on any unrecorded request so replay cannot reach the network |
| State-machine tests | Assurances 1 to 3 and 8: every state and event pair, including illegal transitions | Small state sets can be tested exhaustively; larger ones suit property-based state-machine testing |
| Transactional outbox | Assurances 3 and 4: the database write and the intent to send commit together, a separate relay sends once | Test that a crash between commit and send leads to exactly one send after recovery |
| Idempotency keys | Assurances 3 and 4: the same key sent twice yields one external effect | Derive the key from the business operation, not from a random value per attempt; test that two attempts reuse the same key |
| Existing workflow engines | Durable steps, retries and history the project already runs | Test with the engine's own test harness or local mode; do not introduce a new engine to satisfy a check |
| Append-only attempt log | Assurances 5 and 9 | Test that recovery appends rather than rewrites |

Ecosystem examples for fakes and recordings: an HTTP mocking library with request recording (several exist for Python, JavaScript and the JVM), an in-memory implementation of the port interface, or a local emulator the provider ships.

## Writing the cases

For each assurance in the plan, record mechanism, positive case, negative case and result (Passed, Failed, Blocked, Not applicable, Unproved). Mark an assurance Not applicable only with a reason, for example "single-step, no external call".

Check that the fake can fail. If the test still passes when the fake is told to duplicate or drop a call, the test is not observing the risk.

## Specialised candidate: Boruna

Boruna is a candidate for permission checks, execution recording and replay of controlled external execution. Treat it as an isolated proof-of-concept candidate only:

- Consider it after native fakes, recordings and state-machine tests have been judged insufficient, and record why.
- Version 4.2.0 was evaluated during the first AECS project (December 2026). That is a historical data point, not a pin. Re-verify against the original repository before use.
- Run [tool-evaluation.md](tool-evaluation.md) first and obtain approval before installing.
- Keep it isolated, pinned, on synthetic data, out of production dependencies, and never connected to live paid services during evaluation.

## Limits

Successful execution does not guarantee deterministic replay. A green run with mocks shows the orchestration logic handles the simulated cases; it does not show the real provider behaves like the fake. Name that gap in the plan's remaining limitations.
