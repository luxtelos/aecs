---
name: environment-bootstrap
description: Produces a verified, reproducible local development environment and the record `docs/development/setup.md`, with a tool-version table and a command table where only commands actually executed are marked Verified. Use it whenever someone asks to "set up the project", "get it running locally", "install dependencies", "make the tests run", "what commands build and test this", "why does the build fail on my machine", or when a bootstrap reaches the environment phase, a new contributor joins, or setup docs look stale. It reads manifests, lockfiles, version files, task runners and CI, restores locked dependencies without upgrading, and runs a bounded, non-destructive baseline. Do not use it to choose a technology stack for a new project (use requirements-engineering and architecture-assessment), to write the onboarding guide (use developer-onboarding), or to plan anything that touches production, paid services or deployment (use operational-safety).
---

# Purpose

Turn "it works on someone's machine" into a written, evidence-backed setup that any developer or agent can repeat. The output records which tools the project needs, which are installed, what was done, and which commands were actually run and succeeded. Guessing a command and writing it down as if it works is the failure this skill exists to prevent (Spec §10).

# When to use this skill

- The user wants the project running, built or tested locally.
- `docs/development/setup.md` is missing, or its commands are not known to work.
- A bootstrap run (`/ai-engineering:aecs-bootstrap`) reaches the environment phase.
- A CI job passes but local runs fail, or the reverse.

Do not use it for:
- Picking a language or framework for a greenfield project: use `requirements-engineering`, then `architecture-assessment`.
- Explaining the codebase to a newcomer: use `developer-onboarding` (it consumes this skill's output).
- Anything that spends money, touches shared infrastructure or deploys: use `operational-safety`.

# Required context

- The project's `AGENTS.md` and `README.md`, if present. They may already name the commands; your job is to confirm them, not to invent new ones.
- The repository inventory from `project-discovery` (`docs/aecs/01-project-inventory.md`), if it has run. It saves you re-reading the tree.
- Spec §2 (what needs approval) and Spec §10 (this procedure).

# Inputs

- Manifests, lockfiles, version files, task runners, container and CI definitions in the repository.
- The local machine's installed tool versions, read with `--version` style commands.
- Any existing `docs/development/setup.md`, `CONTRIBUTING.md` or setup section in `README.md`.

# Procedure

## Part A. Discover the native ecosystem (read only)

1. Find the ecosystem markers. A project can have several (for example a backend and a frontend). Record each one with its path.

   | Ecosystem family | Look for |
   |------------------|----------|
   | Python | `pyproject.toml`, `uv.lock`, `poetry.lock`, `Pipfile.lock`, `requirements*.txt`, `.python-version`, `tox.ini`, `noxfile.py` |
   | Node / JavaScript | `package.json` (`engines`, `packageManager`, `scripts`), `package-lock.json`, `pnpm-lock.yaml`, `yarn.lock`, `bun.lockb`, `.nvmrc`, `.node-version` |
   | JVM | `pom.xml`, `mvnw`, `build.gradle(.kts)`, `gradlew`, `gradle/libs.versions.toml`, `.sdkmanrc`, `.java-version` |
   | Go | `go.mod` (`go` and `toolchain` lines), `go.sum`, `go.work` |
   | Rust | `Cargo.toml`, `Cargo.lock`, `rust-toolchain(.toml)` |
   | .NET | `*.sln`, `*.csproj`, `global.json`, `Directory.Packages.props`, `packages.lock.json` |
   | Ruby | `Gemfile`, `Gemfile.lock`, `.ruby-version` |
   | Cross-cutting | `Makefile`, `justfile`, `Taskfile.yml`, `.tool-versions` (asdf), `mise.toml`, `.devcontainer/`, `flake.nix`, `shell.nix`, `docker-compose*.yml`, `Dockerfile`, `.env.example`, CI workflow files |

   Read file names and non-secret config only. Never open `.env`, credential files or key stores; `.env.example` and similar templates are fine.

2. From those files, determine the thirteen items in Spec §10: runtime versions, compiler versions, environment managers, dependency managers, lockfile conventions, and the build, test, format, static analysis, type-check and local run commands, plus required supporting services (databases, queues, caches) and configuration requirements (which variables must exist, not their values).

3. Prefer the project's own entry points. If a task runner or CI file defines `test`, use that rather than calling the underlying tool directly, because the task often sets flags, paths or environment the raw tool lacks. CI files are the best evidence of what actually runs.

4. Inspect every command before running it. Open the task-runner target, script or lifecycle hook and read what it does. Mark a command as unsafe to run without approval when it:
   - writes outside the project directory, or installs globally;
   - uses `sudo` or elevated rights;
   - contacts a network service other than the package registry for a locked restore (for example it calls an API, sends mail, uploads, or pulls and runs a remote script);
   - starts cloud resources, containers that bind shared ports for a long time, or background daemons;
   - migrates, seeds or deletes a database other than a disposable local one;
   - needs real credentials.

   Why: a "setup" script is ordinary code. Running it unread is the same as running an unknown script, which Spec §2 puts behind approval.

## Part B. Prepare the environment (authorised, in order)

Run each step with a time limit you state up front (for example five minutes for a restore, ten for a full test suite). Record the command, its exit status and a short excerpt of relevant output.

1. **Validate installed tool versions.** Compare each required version to the installed one. A mismatch is a finding, not something to fix by installing globally.
2. **Create an isolated project-local environment where appropriate.** Examples: a virtual environment inside the project, a project-local `node_modules`, a version manager pinned by the project's own version file. Do not change the user's global defaults.
3. **Restore locked dependencies without upgrading them.** Use the frozen or locked mode of the project's own manager (for example a "frozen lockfile", "locked", or "ci" install). If the only available command would rewrite the lockfile, stop and report.
4. **Preserve existing developer tools and configuration.** Do not remove, downgrade or reconfigure anything already installed.
5. **Validate dependency consistency.** Use the manager's own check (lock-versus-manifest check, dependency verify, or audit in offline mode) when one exists.
6. **Check application startup using safe local configuration.** Copy the example configuration to a local, git-ignored file only if the project documents that step, and fill it with obviously fake local values. Start the app with a timeout, confirm it reaches a ready state, then stop it.
7. **Run an initial non-destructive test baseline.** Run only tests that need no live external system. Record passed, failed and skipped counts. Pre-existing failures are a baseline, not something to fix now.
8. **Run applicable static analysis** with the project's configured linter.
9. **Run applicable type checks** with the project's configured checker.
10. **Identify environment-specific issues**: OS-specific paths, missing system libraries, architecture-specific binaries, clock or locale assumptions.
11. **Document the verified setup commands** in the output file.

Steps 1-11 are pre-authorised for project-local, reversible work (Spec §2). Anything outside that needs approval first; group such requests and keep doing the independent steps meanwhile.

## Part C. When a command times out or fails

- Report the timeout with the limit used. Do not immediately rerun it.
- Investigate first: read the partial output, check whether the command waits for input, a network resource, a lock or a service. Only rerun after you can say what will be different.
- A failure that existed before you touched anything is labelled pre-existing. Do not "fix" it by upgrading dependencies.

# Constraints

- Do not install software globally, use elevated privileges, or add a new package manager without approval.
- Do not regenerate or rewrite a lockfile, and do not upgrade dependency versions, as part of bootstrap. If the lockfile must change, explain why and obtain approval first.
- Do not remove or replace developer tools.
- Do not require or request production credentials for basic build and test.
- Do not start cloud services or modify any shared or production infrastructure.
- Do not leave background processes running. Stop anything you started.
- Do not copy secret values into the setup document. Name the variable and where a developer obtains it.

# Negative cases

| Situation | What to do |
|-----------|------------|
| Lockfile missing | Mark the environment as not reproducible. Do not generate one silently. Record the manifest's version ranges, propose generating a lockfile as a separate, approved change, and note that any install now resolves fresh versions. |
| Lockfile and manifest disagree | Run the manager's consistency check to confirm. Record which packages differ. Do not resolve by regenerating; report it as a finding with both versions and ask which is intended. |
| Test suite needs a live service (database, broker, external API) | Run the subset that does not. Record the rest as Blocked with the missing service named. If the project offers a local container or in-memory substitute, propose using it; starting containers that persist is an approval item. Never point tests at a shared or production service. |
| Install or postinstall script fetches and runs remote code | Stop before running it. Record the script path and what it fetches. Offer a safer alternative (install with lifecycle scripts disabled, then run reviewed steps manually) and obtain approval first. |
| Required runtime version not installed | Record the mismatch. Propose the project's own version manager or a project-local install; a global install needs approval. Try with the installed version only if the user agrees and label results accordingly. |
| Command needs secrets to even build | Record it as Blocked, name the variable, and suggest a documented fake or local value if the project provides one. |

# Verification

- Every row marked Verified in the command table has an execution you can point to: the command, the exit status, and a timestamp or commit.
- Every tool row shows both required and installed versions, each with its source (file path or command).
- `git status` after the run shows no unexpected changes to tracked files, in particular no lockfile changes.
- No processes you started are still running.

# Expected output

Create or update `docs/development/setup.md`. Keep existing human-written content; add or correct sections rather than replacing the file. If `AGENTS.md` exists, update its development-environment command table to point here (do not duplicate the detail).

Required content:

```markdown
# Development setup

Last verified: <YYYY-MM-DD> on <OS / architecture> at commit <sha>

## Tools

| Tool | Required version | Installed version | Status | Action taken |
|------|------------------|-------------------|--------|--------------|
| <runtime> | <from version file> | <from --version> | <OK / Mismatch / Missing> | <none / created local env / needs approval> |

## Commands

| Purpose | Command | Status | Evidence |
|---------|---------|--------|----------|
| Setup | `<cmd>` | Verified | exit 0, <duration> |
| Build | `<cmd>` | Verified | ... |
| Run | `<cmd>` | Verified / Observed / Blocked | ... |
| Test | `<cmd>` | Verified | <passed/failed/skipped counts> |
| Format | `<cmd>` | Observed | defined in <file>, not executed |
| Static analysis | `<cmd>` | ... | ... |

## Supporting services and configuration

## Known issues and blockers
```

Status meanings in the command table: Verified means you executed it and it met its purpose; Observed means it is defined in the repository but you did not run it; Blocked means it could not run, with the reason. Do not mark a command Verified because it appears in a README or CI file.

# Completion criteria

- [ ] All ecosystems in the repository are identified with their marker files.
- [ ] The tool table lists every required runtime, compiler and manager with both versions.
- [ ] The command table covers Setup, Build, Run, Test, Format and Static analysis, each with an honest status and evidence.
- [ ] The test baseline is recorded with counts, and pre-existing failures are labelled as such.
- [ ] No lockfile, global tool or production resource was changed; anything needing approval is listed with the reason.
- [ ] Every timeout is reported with the limit used and what was learned.
