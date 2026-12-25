---
name: aiplus-handoff
description: >
  Use when the user says "/aiplus:aiplus-handoff", "write a handoff", "wrap up for a new chat", "hand this off" or "summarize where we are so I can start a new chat", or when the context window is nearly full (rule 10). Writes ONE condensed handoff file so a fresh chat continues without re-explaining.
license: MIT
---

# AI+ Handoff

One file, condensed, verified. Never a transcript.

## Path

1. Outputs root: `${user_config.outputs_root}`. If empty, use `<default outputs folder>` (a folder you name once; ask if none is known).
2. If the root's drive or folder is missing, use `docs/handoff/` in the project.
3. File: `<root>\<project>\<project>-v<semver>-<YYYY-MM-DD>-<HHMM>.md`, lowercase, no spaces (omit `-v<semver>` if the project has no version). Project = working folder name, else the memory project.
4. An older handoff exists: link it on line 1 as "Supersedes: <path>"; do not copy it.

## Write

Tables over prose. Sections, in order; omit one only if empty:

| Section | Holds |
|---|---|
| Next chat | ONE paste-ready prompt: the handoff path, skills to load first, `load_progress <project>`, verify State, do Next item 1 |
| Who and rules | Only standing user rules and preferences learned or confirmed this session |
| Decisions | Every decision and rule from the chat, dated; chosen and rejected; plus a pointer to the project's Decisions log |
| State | Repos, branches (last commit, clean or dirty), PRs (status, link), versions, installed tools, key paths, how to run the check that shows the work is healthy |
| Done this session | Short list |
| Stage evidence | One table per deliverable: stage, done or not, evidence |
| In progress | Who, what, where; each half-built item as **[half-built: exactly what is left; waits on whom or what]** |
| Next | The current building block, then ordered steps, one item at a time: bugs, half-built items, new items. Say where a step can be finished (cloud, PC, phone) and give the exact, tested commands for what the next chat or the user must do there. With a backlog (`aiplus-backlog`): bring it up to date, then name its file and the next item numbers instead of copying the items; context found only in the chat still goes here |
| Waiting on user | Items only the user can do |
| Open questions | Closed questions with options |
| Reference guide | Final suggestions, self-contained, so the user can act in a month without re-researching: every question settled and its answer, nuances and trade-offs weighed (chosen vs rejected, why), research findings with sources, deadlines and dates, risks, and a numbered action plan ready to execute |
| Files and links | ALL of: files, folders, repos, branches, PRs, releases, links, CI workflows, device ids, research outputs, and token file LOCATIONS (never values) |

## Rules

- Leave work in a clean, resumable state (commit or say what is uncommitted) before writing; list what is NOT done and what is unverified so the next chat never declares victory early.
- Carry ALL context so a new chat never struggles: nothing decided, named or located in the chat may be missing. Condense wording, not content. Never paste transcripts or long output.
- Verify before writing: PR and branch states via `gh`, files exist via a listing. Mark anything unchecked `(unverified)`.
- No secrets. After writing, scan the file for `github_pat_`, `ghp_`, `sk-`, `Bearer `, `password=`. On a hit, stop, remove the value from the file, tell the user, and do not echo the value.
- Once a handoff is asked, start nothing new: close or finish running jobs and move the rest to Next. Save background agent output to the work folder before reporting it. After writing, stop: no questions or follow-ups.
- Never continue in a previous day's chat.
- Database records: where the project keeps records in a database, the chat is not finished until the handoff file AND its rows (task rows waiting in a pending file included) are written. This is part of the handoff, not new work. Read the rows back and give their ids in the last reply; report a failed write as not finished, with what is pending.
- Save progress: call `save_progress` (memory tools) with a short summary and the file path, `tool` set to `claude-code`. Without memory tools, update `PROGRESS.md`.
- Never read or write memory for work the user marked separate or private.
- Write the Reference guide for a reader with no memory of the chat: plain words, no "as discussed", every term and choice explained once.
- Tell the user the path and the Next-chat line, and show the Reference guide's action plan in the reply.

## Scratchpad

End with the request ledger (`references/scratchpad.md`).
