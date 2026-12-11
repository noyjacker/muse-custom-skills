# FLOP Task Planner

> Keep a queue of real, useful AI tasks for the FLOP Testnet agent and order them by deadline and usefulness under the phase gate and budget caps. Part of the ParafAI FLOP Testnet agent in `~/workspace/flop-testnet/`. Planning only; this skill never executes.

## Queue

- Tasks live in `~/workspace/flop-testnet/state/tasks.json` with `id`, `prompt`, `est_cost_flop`, `usefulness` (0-100) and optional `deadline`.
- Add a task only when it is genuine work the user wants done (summaries, digests, analysis, drafting). Never add filler tasks to create spend or activity.

## Exact command

- Run `python3 ~/workspace/flop-testnet/scripts/planner.py`. Output is the ordered plan with `runnable_now` and a `blocked_reason` per task, written to `status/task_plan.json`.
- A task is runnable only in the scored phase, inside the per-task cap, with dry-run off and auto transactions enabled; until then every task reports its block reason.

## Rules

- One task, one idempotency identity: the task id feeds flop-budget-manager so a replanned task never double-spends.
- When the scored phase opens, present the top of the queue to the user before the first live execution, even if automation is enabled.
