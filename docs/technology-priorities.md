# Standards and technologies worth retaining

Priority order for the AI engineering toolkit. The first six provide value independently of specialised agent languages or tooling. Items 9 to 15 are exploration candidates; verify current releases against original repositories before any proof of concept (see `skills/architecture-verification/`).

| Priority | Technology or practice | Recommendation |
|----------|------------------------|----------------|
| 1 | AGENTS.md | Adopt as the primary portable repository constitution where supported. |
| 2 | Agent Skills | Adopt for modular engineering workflows. |
| 3 | Business-flow shorthand | Adopt across all projects. |
| 4 | Functional requirement traceability | Adopt for business-critical behaviour. |
| 5 | Architecture decision records | Adopt for significant architectural decisions. |
| 6 | Native testing and static analysis | Mandatory foundation. |
| 7 | Agent Plugins | Use for portable packaging where compatible. |
| 8 | MCP | Introduce selectively for justified tool integrations. |
| 9 | Vera | Explore for precise, high-value business invariants. |
| 10 | Boruna | Explore for controlled external execution and replay. |
| 11 | Edict | Explore for generated executable structures and effect checking. |
| 12 | Hooks | Introduce selectively after understanding the project's risks. |
| 13 | Multi-agent orchestration | Use for genuinely independent, bounded engineering tasks. |
| 14 | MoonBit | Consider for measured computational bottlenecks or suitable verification experiments. |
| 15 | Pel / Quasar | Retain as research references for constrained agent coordination. |

Versions evaluated during the first AECS pilot (December 2026): Edict 1.23.3, Vera 0.2.11, Boruna 4.2.0. These are historical data points, not pins. Re-verify before use.
