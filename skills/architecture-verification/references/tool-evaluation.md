# Tool evaluation

Purpose: decide whether a new verification tool, language, framework or agent integration earns its place, using primary evidence and a pre-agreed proof of concept (Spec §15, §14, §2).

## Default position

Retain the existing native solution unless a candidate shows demonstrable benefit against it. Do not adopt a technology because it is AI-oriented, new or recommended by a catalogue. Installing a new third-party verification tool requires approval first.

## Comparison criteria

Score only the criteria that apply. For each, record the evidence kind (see below) and its source.

| # | Criterion | Question to answer |
|---|-----------|--------------------|
| 1 | Formal verification | What can it prove, under which assumptions? |
| 2 | Business rule enforcement | Can it express and enforce the project's actual rules? |
| 3 | Type safety | What errors does it catch before runtime? |
| 4 | Token efficiency | Does it reduce or increase what an agent must read and write? |
| 5 | Runtime performance | Measured cost in the project's workload, if any |
| 6 | MCP integration | Does it need or offer a tool integration, and with what permissions? |
| 7 | Production maturity | Release history, stability, known users |
| 8 | Debugging capabilities | Quality of diagnostics; do they name the offending location? |
| 9 | Interoperability | Fit with the existing languages, build and CI |
| 10 | Community and maintenance | Recent releases, open issue handling, number of maintainers |
| 11 | Security model | What it can read, execute and reach on the network |
| 12 | Licensing | Compatible with the project's licence and distribution |
| 13 | Installation complexity | Steps, privileges and lifecycle scripts required |
| 14 | Operational overhead | Ongoing upkeep, CI time, upgrades |
| 15 | Vendor lock-in | Cost of leaving; are artefacts portable? |
| 16 | Developer experience | Learning curve for humans and agents |
| 17 | Migration cost | Work to adopt and to reverse |
| 18 | Total cost of ownership | All of the above over the expected lifetime |

## Sources

Primary sources, which can support an implementation decision:
- The original source repository.
- Official documentation.
- Release notes and tagged releases.
- The package registry entry for the exact package name.

Discovery sources, which only point you at candidates: third-party catalogues, blogs, comparison articles, research papers, and model memory. Confirm every claim from a discovery source against a primary source before relying on it.

## Kinds of evidence

Label every claim with one of these, and never upgrade a claim's label without new evidence:

| Kind | Meaning |
|------|---------|
| Measured | You ran it in this project's context and recorded the command and result |
| Documented | The official documentation states it |
| Theoretical | Follows from the design but has not been demonstrated here |
| Observed limitation | A shortcoming you saw while running it |
| Unverified | Claimed somewhere, not yet checked |

Do not invent benchmark results. If you have not measured performance, say "not measured".

## Verify before install

Complete every line before asking for approval. Record the results in the plan's "Specialised tool candidates" table.

- [ ] Original repository identified and confirmed (owner, not a fork or mirror, unless the fork is the maintained line).
- [ ] Official documentation located and read for the feature you need.
- [ ] Release verified: a tagged release exists for the version you will use; release notes read.
- [ ] Package identity confirmed: the registry package name and publisher match the repository; watch for look-alike names.
- [ ] Maintenance status checked: date of last release, issue activity.
- [ ] Compatibility inspected: language and runtime versions, operating systems, the project's other dependencies.
- [ ] Version pinned exactly, with a lockfile or checksum where the ecosystem supports it.
- [ ] Isolated from production dependencies: separate directory, environment or dev-only dependency group.
- [ ] Only synthetic data will be used.
- [ ] Installation or lifecycle scripts reviewed; none run before approval.
- [ ] Approval obtained, using the request format in `/ai-engineering:operational-safety`.

If the tool cannot be verified or approval is refused, mark it Blocked, describe the native alternative and what it cannot establish, and continue with the native approach.

## Proof of concept

1. **Define acceptance criteria before introducing the candidate.** Make them measurable, for example "detects all four deliberately wrong implementations of rule X that the current property tests miss" or "diagnostics name the offending field in every negative case". Criteria written after the run tend to describe whatever happened.
2. **Run the same cases with the native solution** so the comparison is direct.
3. **Use the real proposed rule**, not a toy, but with synthetic data.
4. **Record results** against each criterion with its evidence kind.
5. **Decide**: adopt only if the candidate meets the criteria and beats the native solution on something that matters for this project's risk. Otherwise keep the simpler solution and record why in an ADR.

A successful proof of concept on one rule is a baseline demonstration, not verification of every future change. Each later change still needs its own checks.

## Historical data points

Versions evaluated during the first AECS project (December 2026): Edict 1.23.3, Vera 0.2.11, Boruna 4.2.0. These are not pins. Re-run the checklist above before any use.
