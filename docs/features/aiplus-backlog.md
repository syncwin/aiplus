# aiplus-backlog

## What

One backlog per project or task group: numbered items with type, status, percent, next step and context, plus what waits on the user and what is done or dropped.

## Why

Rule 14 already kept one queue file, but nothing said what it looks like, how a task group gets its own, or that a new chat continues from it. Open items had to be explained again.

## How

- Triggers: `/aiplus:aiplus-backlog`, "show the backlog", "what is left on this project", "add this to the backlog", "queue this", "update the backlog", "start a backlog for ...", "continue the backlog".
- An existing queue file, issue tracker or database is used; no second list.
- File: `<outputs root>/<project>/<project>-backlog[-<group>]-<YYYY-MM-DD>.md`; never renamed.
- Numbers are never reused; related requests are merged.
- Updated on a new request, a status change, a decision and before the chat ends; only the lead writes.
- The handoff names the file and the next item numbers.

## Limits

- An instruction, not a hook: the list is only as current as the last update.
- A new chat must check it against the code and merged PRs.

## Tests

`skills/aiplus-backlog/evals/evals.json`, router cases in `evals/router/cases.json`, and `tests/test_recipes.py` (status words, handoff pointer).

## History

| Version | Date | Change |
|---|---|---|
| 0.12.0 | 2026-12-24 | Added |
