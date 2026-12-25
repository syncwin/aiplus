# Time goal (recipe)

Agree a timeframe with the user before medium or large work, work to it, and report progress against it (rule 18). No hook or timer runs it.

## Contents

- 1. When
- 2. Estimate
- 3. Time card
- 4. Work to the time
- 5. Progress answer
- 6. When the time is up
- 7. Limits

## 1. When

- Size M or L (rule 11), or whenever the user names a time: use it. Size S or a plain question: no card, just do it.
- One goal per approved scope. Work added later gets its own estimate, and the user says whether the time grows or something moves out.
- If the user already gave a time, do not ask again: check that it fits (section 2) and confirm it in one line.
- If the user asked for no questions, or nobody can answer (a scheduled or unattended run), use the recommended time and say so.

## 2. Estimate

1. List the pieces of the task: reading, building, checks, review, fixes, delivery.
2. Estimate each piece as your own working time with your tools and agents, never as the hours a person would need. Use measured times first (earlier runs, how long the tests or build took); mark the rest as a guess.
3. Pieces that run in parallel count once, at the longest one. Pieces that depend on each other add up.
4. Add a buffer: about 20% for known work, up to 50% for new or unclear work.
5. Leave out time spent waiting for the user or an outside service, and name those waits.
6. If the basis is too thin for a number, do a short look first, then estimate. Never invent precision: round to 5 minutes, or to 15 above one hour.

## 3. Time card

Ask in the same question box as the plan approval, so there is one round of questions. Without a question box, ask one line in chat with the same options.

| Option | Text |
|---|---|
| Recommended (first) | the sufficient time, and what is finished by then |
| Shorter | a time that is really possible, and exactly what is left out |
| Longer (only if useful) | what the extra time adds |
| Custom | the box's own free-text choice ("Other"); say in the question that the user can type their own time |

After a custom time, compare it with the estimate:

- **Enough:** confirm it and start.
- **Too short:** say so before starting, name what fits in that time and what does not, and start with the part that fits unless the user objects. Never promise a time the estimate contradicts.

State the final goal in one line: scope, time, start time, finish time, and what counts as finished. When nothing else is open, start at once.

## 4. Work to the time

1. Read the start time from the system clock (a shell `date`), never from memory. Without a clock, say that elapsed time is an estimate.
2. Do the must-have pieces first and the optional ones last. Run independent pieces in parallel (`factory-workflow.md`, "Parallel work").
3. Read the clock at each milestone and compare time used with % done.
4. If the work will be late, say so as soon as it is clear, with the new finish time and what could be left out.
5. Never save time by skipping tests, review, security checks, approvals or honest reporting. Leave out scope, not quality.
6. Write the goal, start time and % into the progress save and any handoff (rule 10). A new chat continues with the time left.
7. On Claude Code, for long work with a checkable end, offer a ready-to-paste line: `/goal <end state and its proof>, or stop after <time>`. The user types it; it is optional.

## 5. Progress answer

Whenever the user asks for progress, and in every status update of timed work, read the clock and start with this line:

`Progress: <n>% built (<x of y>) | Time: <used> of <goal> | <on track, or late by about n> | Next: <step>`

- With no agreed time, leave out the Time and on-track parts.
- % is built pieces divided by all pieces in the agreed scope, weighted by their estimates when sizes differ a lot. Count only finished pieces; never raise % because time has passed.
- "Built" means the piece is made and its own checks ran. Say apart from it what is reviewed, merged and live.
- Time waiting for the user is shown apart and does not count as used.
- For a backlog, use the block line and tables in rule 8 below that line.

## 6. When the time is up

1. Finish or park the current step at a clean point; never stop halfway through a change.
2. Report: % done, what is finished, what is left, and the time the rest needs.
3. Ask one question: more time (recommended amount first, own time possible) or stop here. Do not run on silently.
4. If the user chose something else for this case in advance (keep going, or stop), do that.

Finished early: deliver at once. Do not fill the time with extra work.

At the end, state planned and actual time in one line. Save a clear miss and its cause with the progress, so the next estimate is better.

## 7. Limits

This is an instruction, not a timer: nothing interrupts Claude at the exact minute, and a long-running command can pass the finish time. Never create a scheduled task, reminder or loop to watch the time without the user's yes (rule 13).

Source for `/goal`, its proof and its time limit: https://code.claude.com/docs/en/goal (read 2026-12-23).
