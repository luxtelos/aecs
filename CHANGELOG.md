# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.0.0] - 2026-12-21

### Added

- Initial release of the `ai-engineering` plugin (AECS, the AI Engineering Constitution and Project Bootstrap Specification).
- 13 skills: `project-discovery`, `business-discovery`, `business-flow`, `requirements-engineering`, `architecture-assessment`, `architecture-verification`, `environment-bootstrap`, `agent-bootstrap`, `engineering-review`, `operational-safety`, `developer-onboarding`, `context-handover`, and the orchestrator `aecs-bootstrap`.
- 8 templates: `AGENTS.md`, `SKILL.md`, `functional-requirements.md`, `architecture-decision.md`, `verification-plan.md`, `engineering-assessment.md`, `handover.md`, `execution-plan.md`.
- Specification v1.0: normative text, overview and execution profiles.
- Apache 2.0 licence, `NOTICE` and contribution origin rule.
- ADR-0001 (plugin packaging layout) and ADR-0002 (SHA-256 repository, with a format-aware CI checkout).
- `scripts/validate.py`: structural validator for manifests, skills, links, secrets and templates.
- GitHub Actions CI that runs the validator and, best effort, `claude plugin validate`.
