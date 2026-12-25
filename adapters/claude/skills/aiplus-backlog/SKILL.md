---
name: aiplus-backlog
description: >
  Use when the user says "/aiplus:aiplus-backlog", "show the backlog", "what is left on this project", "add this to the backlog", "queue this", "update the backlog", "start a backlog for ..." or "continue the backlog". Keeps one backlog per project or task group: building blocks in build order, each with bugfixes, small and major items (status, percent, next step, context), so a new chat continues from it. Not for handoff files (aiplus-handoff), personal to-dos or shopping lists, or a progress question about the task in hand (rule 18).
license: MIT
---

# AI+ Backlog

One list per project or task group, kept current, with enough context that nothing is explained twice.

## One source

1. First look for a queue file, issue tracker or project database. If one exists, use it and its format; never create a second list. The rules below on numbers, context, updates and continuing still apply.
2. Several backlog files for the project: use the one of the group the user named; unclear: ask.
3. None: create one.

## Path

- Outputs root: `${user_config.outputs_root}`. If empty, use `<default outputs folder>` (named once by the user; ask if none is known). If its drive or folder is missing, use `docs/backlog/` in the project.
- File: `<root>/<project>/<project>-backlog[-<group>]-<YYYY-MM-DD>.md`, lowercase with hyphens. Project = working folder name, else the memory project.
- The date is the day the file was made; never rename it, so links keep working.
- Leave out `-<group>` when the file covers the whole project. The group name comes from the user: propose, never decide (rule 6).
- A project that keeps its docs in the repo may keep the backlog there. In a public repo: no client names, private data or secrets.

## Layout

```
# <Project>: <group> backlog
Goal: <one or two lines>
Decided rules: <rules, or a link to them>
Updated: <YYYY-MM-DD>
Progress: block <n> of <m>; <x of y built, %>; usable today: <what the user can do>

## Block 1: Foundation (<x of y built, %>)
Usable when finished: <one line>
Depends on: <blocks, or none>
### Bugfixes
| No | Item | Status | % | Next step | Context and links |
|---|---|---|---|---|---|
### Small items
<same table>
### Major items
<same table>

## Block 2: <name> (<x of y built, %>)
<same parts>

## Waiting on the user
- <No>: <exactly what is needed>

## Done or dropped
| No | Item | Status | Date | Proof or reason |
|---|---|---|---|---|
```

## Blocks

- The blocks come from the PRD, in build order: Foundation, most crucial, next most crucial, less crucial (`aiplus/references/factory-workflow.md`, "Building blocks and order of work"). No PRD: propose the blocks and let the user confirm them.
- A small job or a task group that is not an app is one block: no `## Block` heading and no "block <n> of <m>" in Progress; the three group headings sit directly under the header.
- An older backlog without blocks: propose which item goes in which block, change the file only after the user's yes, and keep every number.
- A bug goes in the block of the part it breaks. Leave out an empty group.

## Items

- **Type:** bug, small or major; the group shows it. A list in another format keeps its type column.
- **Half-built:** a started item with build, tests, review, docs or joining missing starts its Item cell with **[half-built: <exactly what is left>; waits on <who or what, or nothing>]** and comes first in its group, what most other items wait on at the top. Never "done" with a part missing. Only a user check, a merge yes or a release left: built, no label.
- **Status** (rule 8 words): not started, queued, being built, in final checks, merged, live, waiting on user, dropped. Queued = approved and next in line; not started = not approved or planned yet.
- **Percent:** what is built of that item, judged from code, files or checks, never from time spent. A started item with nothing to show stays at 0. The total counts built items (rule 8): x of y and %, dropped items left out.
- **Numbers** are fixed: never reused or renumbered. A related request is merged into the existing item; note the date and what was added.
- **Dependencies:** an item that needs another names its number.
- **Context:** enough that a new chat needs no re-explaining: why, decisions, limits, file, branch and PR links, next step. Long context goes in a brief that the item links to.
- An item moves to "Done or dropped" when it is live (merged, where nothing is deployed) or dropped, with proof or reason and date; until then it stays in its block. Never delete it.

## Update

- When a request arrives, a status changes or a decision is made, after each finished batch of work, and before the chat ends. Tell the user the number of a new or merged item.
- Only the lead writes the file; workers return text.
- Re-read it right before writing: another chat may have changed it.

## Continue in a new chat

1. Read the backlog.
2. Check open items against the code and merged PRs; fix stale rows first.
3. Show the known bugs and half-built items first and propose the work from them. When the user already said to continue, start with the first one.
4. Order, always: (1) known bugs in anything already built, whatever the block, half-built fixes first; (2) other half-built items, what most others wait on first; (3) new items of the current block that wait on neither the user nor another item. A new item starts only when every bug and half-built item is done, or waits on the user or something out of reach (name it), or another agreed lane is already working on it.
5. Name what is left of anything you cannot finish, and label it. The next block starts when the current one is built, tested and reviewed.

## Show

Only the scope asked, in the format of rule 8: blocks in build order, half-built items first. Showing never creates a file: with no list, say so and offer to start one.

## Scratchpad

End with the request ledger (`references/scratchpad.md`).
