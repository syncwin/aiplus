# Model routing by role

Pick the cheapest tier that does the job. Tiers, not model names: models change fast, so this file names none. If the user runs a router (for example OmniRoute), send cheap and bulk work through it.

| Role | Tier | Example (not fixed) |
|---|---|---|
| Summarise, classify, extract, transcribe, embed, lint, translate, format | Cheapest: local or free model | a small local model via the router |
| Search, reading, surveys, mechanical edits | Cheap | a small hosted model |
| Coding, tests, multi-step execution | Mid-tier | a mid-size hosted model |
| Planning, architecture, review, hard decisions | Brain (lead) | the model agreed under "Model choice" |

## Model choice (M or L work, before any worker starts)

1. **See what is available now.** Use the live list only: the model options of the Agent tool, the session's own model, the model picker or router if you can read it. Never list a model from memory; if you cannot see the list, say so and ask the user what they have.
2. **Match it to the task.** Brain: the best fit for planning, hard decisions and review of this task. Workers: the cheapest model that can do each kind of work with the tools it needs. Consider difficulty, risk, context size, speed, remaining usage limits and cost.
3. **Ask once, in the same question box as the plan and the time card (rule 18).** Recommended set first (brain, workers, one-line reason), then one other real option (cheaper, or stronger), and the user's own choice as free text. For parallel lanes, the same answer confirms the lanes and the model of each.
4. **Brain is not the current model?** Claude cannot switch the chat's own model. Before work starts, ask the user to pick it in the model picker of a new chat and give the paste-ready prompt (rule 10), or go on with the current model if they prefer.
5. **Keep the answer for this task only.** An earlier choice may be recommended again, never assumed for new work. Ask again when a chosen model is unavailable or reaches its limit, or the task turns out clearly harder; never swap silently.
6. No answer possible (unattended run): use your recommendation and say which models ran. Never start lanes this way; they need the user's yes. Size S work needs no question.

## Working rules

- Escalate one tier only after a clear failure, never by default (rule 4: one retry).
- Do one or two tool calls inline instead of delegating (rule 1).
- State the model and effort on every delegation line (rule 2).

## Tool calls behind an approval

- Put the tool's own input limits in the worker's brief, so a call is not refused after the user approved it. Example: a Novamira `call_id` has 8 to 64 characters. Read the limit in the tool's schema; do not guess it.
- If a tool queues calls behind one approval, send only independent writes together; they may run in order and stop at the first failure.

## Prompt files and queues

For prompts written for another chat, worker or session:

- Save each prompt to a dated file (name pattern: rule 6). The reply names only the file and the section, except the one paste-ready prompt of a handoff or a planning session.
- Before editing a prompt queue, read every log row and handoff added since the last edit, then remove or update prompts that are already done.
- Copy the shape of the last saved prompt file: same headings and order, no invented headings.
