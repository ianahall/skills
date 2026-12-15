# Ian’s skills for Claude and Codex

I made these for two moments I keep running into at work. The copy reads beautifully and could be about anyone. Or the first design looks good enough that we stop looking.

- **[Clear Copy](#clear-copy)** asks the awkward questions before you put words in front of a customer.
- **[Give Me Five](#give-me-five)** builds five ways to do the same thing so you can try them side by side.

[Install for Claude or Codex](#install) · [See where the writing advice comes from](#the-thinking-behind-clear-copy)

## Clear Copy

“We help teams leverage AI to drive operational efficiency.”

Clear Copy might ask, “Pick one team. What changed for them?”

Say a client had an AI pilot sitting unused for months. You rebuilt it around the warehouse team’s morning routine. Now they use it.

There’s your opening line.

> For months, nobody at the warehouse used the AI pilot.

Did the team get faster? You haven’t said. Clear Copy won’t put that in your mouth.

### Try it on a line you’re about to publish

```text
/ian:clear-copy Review this homepage for operations directors who arrive
by referral. We want them to request a demo. Which promise is hardest
to believe, and what would you change first?

[Paste your copy here]
```

In Codex, start with `$clear-copy`.

**Starting from scratch?** It asks one question at a time until you have a brief. If you already know the reader, the goal and the facts, it can go straight to a draft.

**Have a draft?** It looks for the biggest thing getting in the reader’s way. Ask for a sharper headline and it might point out that the next step is a sales call your reader isn’t ready for. If a line works, it can stay. Especially if it sounds like you.

**Designing a page?** With Figma connected, you can ask to see the agreed words in a simple layout before committing to the design.

### The thinking behind Clear Copy

Steven Pinker’s *The Sense of Style* and William Zinsser’s *On Writing Well* pull in useful directions. Zinsser makes me want to cut a sentence. Pinker makes me check whether it was the one example a stranger needed.

The [writing notes](skills/clear-copy/references/principles.md) explain which advice made it in and where I’d depart from it. The [messaging notes](skills/clear-copy/references/messaging.md) draw on Nielsen Norman Group’s reading studies and practitioners including April Dunford, Blair Enns and David C. Baker. They distinguish research from professional opinion. None of them was involved in this project or endorses it.

If you often write about the same company, keep a private [copy-facts.md](skills/clear-copy/references/facts-template.md) in your project. Include your customers’ words, the results you can share and anything that’s off limits. It’s optional.

## Give Me Five

“Remind me tomorrow.” Easy enough. Where do you tap?

And if you do it every day, why do you still have to tap anything?

```text
/ian:give-me-five Explore five ways to help me remember a recurring task.
Hide your pick until I ask.
```

In Codex, start with `$give-me-five`.

Open the HTML preview in a browser. Try each approach on the same task. Put your two favourites side by side, then see whether the recommendation changes your mind.

Paste your feedback into the chat. You can keep the best part of one option, borrow something from another or ask for a closer look at a single direction.

If you only want ideas, ask for concepts in chat. The bundled preview builder runs locally with Python 3 and its standard library.

## Install

Claude bundles both skills in one plugin called `ian`. In Codex you can install either skill on its own.

### Codex

Copy [skills/clear-copy](skills/clear-copy) into `~/.agents/skills/`, including its references. Invoke it with `$clear-copy`.

For Give Me Five, copy [codex/give-me-five](codex/give-me-five) into `~/.agents/skills/` and invoke it with `$give-me-five`. This explicit-only version includes the same offline viewer as the Claude plugin.

### Claude Code

Run these commands in a terminal to install both skills for Claude Code or the Code tab of the Claude desktop app.

```
claude plugin marketplace add ianahall/skills
claude plugin install ian@ianahall-skills
```

Restart the app or start a new session.

**Cowork (untested).** In Customize, open Plugins, add a marketplace, enter `ianahall/skills` and install ian.

**By hand.** To install only Give Me Five, copy the entire `skills/give-me-five` directory to `~/.claude/skills/give-me-five` and use `/give-me-five`. For clear-copy alone, copy `skills/clear-copy` into `~/.claude/skills/`.

I haven’t tested installation on a second machine.

## Updates

For Codex, copy the latest skill folders into the same location. For Claude Code, run these commands to update the plugin manually.

```
claude plugin marketplace update ianahall-skills
claude plugin update ian@ianahall-skills
```

## License

MIT. See [LICENSE](LICENSE).
