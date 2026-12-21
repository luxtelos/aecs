# Execution plan — <operation>

<!--
AECS execution plan (Spec §17). Fill before any operation that spends money,
consumes credits or tokens, changes external or persistent state, publishes,
sends messages, creates infrastructure or exposes private information.
A written limit is an instruction, not a control: enforce maximum count,
cost ceiling, target allow-list and dry-run default in code or configuration
where practical.
-->

Status: Proposed

| # | Field | Value |
|---|-------|-------|
| 1 | Business purpose | |
| 2 | Requested scope | |
| 3 | Approved targets | <exact list or query; nothing else> |
| 4 | Existing completed work | <with evidence source> |
| 5 | Missing work | |
| 6 | Estimated number of operations | |
| 7 | Maximum number of attempts | |
| 8 | Maximum financial cost | <with pricing source and its evidence kind> |
| 9 | Rate limits | |
| 10 | Protected balance or operating reserve | |
| 11 | Retry policy | <which errors are safe to retry, and how> |
| 12 | Stop conditions | <cost reached, error rate, reserve, divergence> |
| 13 | Expected outputs | |
| 14 | Required evidence | <what is preserved per attempt> |
| 15 | Recovery procedure | |

Approval: <who, when, exact scope approved>
Attempt log: <path to append-only record>
Reconciliation: <actual operations, actual cost, differences>

Sequence: existing evidence → identify missing operations → estimate maximum cost → obtain scoped approval → validate prerequisites → record attempt → perform operation → preserve response → validate outcome → reconcile actual cost → publish confirmed results.

A timeout never means the operation did not occur. Never auto-retry an uncertain paid or irreversible action without a verified safe mechanism.
