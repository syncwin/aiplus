# Model routing by role

Pick the cheapest tier that does the job. Tiers, not model names: names change, and any model named here is an example only. If the user runs a router (for example OmniRoute), send cheap and bulk work through it.

| Role | Tier | Example (not fixed) |
|---|---|---|
| Summarise, classify, extract, transcribe, embed, lint, translate, format | Cheapest: local or free model | a small local model via the router |
| Search, reading, surveys, mechanical edits | Cheap | a small hosted model |
| Coding, tests, multi-step execution | Mid-tier | a mid-size hosted model |
| Planning, architecture, review, hard decisions | Lead | the best value-for-cost top model (rule 1) |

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
