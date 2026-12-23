# Factory workflow (coding work done by delegated agents)

Keep this lean. A dedicated development plugin owns the detail (stack, review lenses, release steps); when one is installed it wins (rule 9). This page only sets the shape.

1. **Issue first.** Every coding change starts as an issue with acceptance criteria. Write the tests first: the merge gate only knows what the tests know.
2. **Isolated work.** The agent works in its own worktree and branch and opens a pull request. When CI fails, send the failure back to the agent. Allow a bounded number of tries (one retry, rule 4), then stop and report.
3. **Merge gate.** Tests passed, review approved, and the change matches the issue scope. A human reviews every pull request; the requester is not the approver. Before merging, check that CI has finished and passed (never merge on pending checks unless the user says so), re-sync the branch with the base if other PRs landed meanwhile, resolve conflicts (often the changelog) and re-run the gate.
4. **Holdout scenarios (optional, larger work).** Keep a few test scenarios the building agent never sees, and run them before merge.
5. **Small issues.** Keep each issue small and well described, split the work as under "Parallel work", and never run a setup without review.

## Evidence block (required)

Every code change carries it.

| Line | Evidence to write |
|---|---|
| Half-built items | the half-built item this finishes, or "none left" and where you looked |
| Already built? | code, merged PRs and branches searched, and what was found |
| Related feedback | earlier requests merged into this one, or "none" |
| Decided and open | each decided rule that applies, with its source (rule 14); open questions asked and answered (never assumed) |
| Reused parts | `file:line` of each shared part reused, or the new shared part and its home |
| Foundations | what this depends on, each one finished, tested and released, or "none"; refuse to start while one is not |
| Docs | AGENTS.md, PRD and architecture doc read; result checked against them; what was updated |
| Mockups | UI work: asked, the answer, the chosen option (link or file); else `no UI change` or `fix restores approved look` |
| QA | each check PASS, FAIL or NOT RUN |
| Independent review | who reviewed (not the builder), lenses run including lean, verdict |

1. The brief carries the first eight lines, the report all ten. "None" is a valid answer only with where you looked.
2. A brief or report with a missing or empty line is sent back once, then reported to the user. It is never accepted as done.
3. The reviewer raises an Important finding (blocks the merge) for: a missing line, a decided rule the result breaks, a duplicate of an existing shared part, logic that already exists elsewhere, or new work started while a half-built item waits.
4. The lead does the final review and counts as the independent reviewer when workers built the change. When the lead built it, a separate agent reviews it before the lead's final look. A self-review or a review done from memory never counts as the independent review. If no separate reviewer is available, write NOT RUN and ask the user before merging.
5. A decision made during the work is added to the PRD (its decisions or updates log); the PRD is never replaced or rewritten unless the user asks.
6. A mistake of the same kind seen a second time becomes a check (a line here, a review lens or a validator rule), not another note.

## Parallel work

- One main branch per repo: every work branch starts from it and returns to it; no second long-lived branch.
- Timed work: split the agreed time over the workers and name each one's share in its brief (`time-goal.md`).
- Default split: Agent 1 bugs, Agent 2 small, half-built and pending items, Agent 3 one major item. Own branch and worktree each, cut from the latest `origin/main`, no shared files, at most three at once, merged and checked together.
- Long jobs: before a worker's context fills (about 30 to 40%), it commits, writes a short handoff note (done, next, open, files) and stops; a fresh worker continues from that note while the lead only plans and checks.
- Stopping: ask a worker to finish or park its current step at a clean point; never end it halfway through a change.
- Never start lanes without the user's yes. Ask once in a question box, naming each lane's job and model: agents in this chat (default) or separate sessions. The lead model runs and reviews all lanes; cheaper models do the work.
- When a version only waits for the user's test or release, the next version starts on its own branch; the waiting version takes only its own fixes.
