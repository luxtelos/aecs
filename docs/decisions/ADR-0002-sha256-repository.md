# ADR-0002: Publish from a SHA-256 git repository

| Field | Value |
|-------|-------|
| Status | Accepted |
| Date | 2026-12-21 |
| Deciders | Repository maintainers |
| Business flows affected | Install plugin; Contribute change; CI validation |
| Requirements affected | Portability outcome (Spec overview §1) |

## Context

The GitHub repository `luxtelos/aecs` was created with the SHA-256 object format rather than GitHub's default SHA-1. Git supports both, but a client cannot push between formats, and several ecosystem tools still assume 40-character SHA-1 commit ids. During first publication, `actions/checkout@v4` failed to fetch the 64-character commit and both CI jobs failed.

## Decision

Keep the repository as SHA-256. Accept the compatibility cost and work around it where it appears, starting with CI.

## Options considered

| Option | Benefit | Cost / risk | Evidence |
|--------|---------|-------------|----------|
| A. Keep SHA-256 (chosen) | Stronger hash; no repository recreation; history already pushed | Some tools fail or need workarounds; contributors need git 2.29 or newer | first CI run failed at checkout; fixed by the format-aware checkout step |
| B. Recreate as SHA-1 | Works with every tool today | Delete and recreate the public repository; re-push history; links to first commits change | GitHub default |

## Consequences

Positive:
- No disruption to the published repository or its URL.

Negative or accepted trade-offs:
- CI uses a format-aware manual checkout instead of `actions/checkout` (`.github/workflows/validate.yml`).
- Contributors and installers need git 2.29 or newer; `docs/installation.md` says so.
- Any future tool that breaks on 64-character commit ids is handled case by case; if the cost grows, revisit with a new ADR.

## Compatibility and migration

No change to plugin files, schemas or formats. Only git transport is affected.

## Enforcement

CI runs on every push; a checkout failure is visible as a red run. Not enforced beyond that.

## Verification

Both CI jobs succeeded on the SHA-256 repository. Fresh-machine install via `/plugin marketplace add luxtelos/aecs` is Proposed, not yet executed.
