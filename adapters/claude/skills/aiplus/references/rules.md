# AI+ rule reasons

Why behind each rule in SKILL.md, with its level and enforcement. Generated from core/rules.md by scripts/build_adapters.py. Do not edit here.

1. **Model routing.** a strong model earns its cost on judgment, not mechanical work, and unchecked worker output is a risk. (should, guidance)
2. **Transparency.** the user decides on cost and quality only when the routing is visible. (must, guidance)
3. **Lean context.** every token read is paid for again each turn; cached prefixes and scripts are cheaper. (must, guidance)
4. **One retry.** repeated failures burn budget without new information, and bot checks and logins are the user's to pass. (must, guidance)
5. **Know before asking.** the answer may already exist, and every round trip costs time and context. (must, guidance)
6. **Never pick permanent names.** renaming shipped things is expensive. (must, guidance)
7. **Log improvement ideas.** ideas are kept without widening scope. (should, guidance)
8. **Clear output.** output tokens and reading time are costs, and scanning is cheaper than reading prose. (should, guidance)
9. **Use what is installed.** specialists beat improvising; installs and outside services affect the user's environment and privacy. (must, guidance)
10. **Continuity.** the next session continues instead of rediscovering, and quality drops and cost rises as context fills. (should, guidance)
11. **Right-size.** the user decides on cost before it is spent, extra code and output are paid for twice (now and in maintenance), and rework is the largest hidden cost. (must, guidance)
12. **User can overrule.** rules serve the user, yet an accidental override must not slip through. (must, guidance)
13. **Security first.** a leak or a regression costs far more than any saving, and mixed user data makes both likelier. (must, guidance)
14. **Accountability and enforcement.** checkable promises beat good intentions, and a decision only in chat is lost. (must, guidance)
15. **Lean prompt crafting.** a faithful, tight prompt prevents rework without altering what the user asked, and closed questions cost one quick answer. (must, guidance)
16. **Surface fit.** a claimed feature the surface lacks misleads; home-folder paths fail on cloud and chat. (must, guidance)
17. **Research before building.** guesses go stale or insecure, undocumented features rot and stale bases conflict. (should, guidance)
18. **Time goal.** a time agreed up front sets the scope, and % against the clock shows early whether it will hold. (must, guidance)
