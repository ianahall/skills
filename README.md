# Ian’s skills for Claude and Codex

I made these for two moments I keep running into at work. The copy reads beautifully and asks people to do the wrong thing. Or the first design looks good enough that we stop looking.

- **[Clear Copy](#clear-copy)** helps you decide what to say to prospective customers based on what you want to happen next.
- **[Give Me Five](#give-me-five)** builds five ways to do the same thing so you can try them side by side.

[Install for Claude or Codex](#install) · [See where the writing advice comes from](#the-thinking-behind-clear-copy)

For a new project, both skills start by checking they’ve understood you. Pick an answer in Claude or Codex, or write your own. If your app doesn’t offer choices, you’ll get the question in chat. Say “no questions” to dive straight in.

## Choose your output

For visual work, tell either skill which format you want or pick one when it asks. Giving it a Figma link lets it read the design if it has access. You can still choose HTML and leave Figma alone.

| Output | Clear Copy | Give Me Five |
|---|---|---|
| **Figma** | Editable copy layouts, or original and proposed wording side by side | Editable directions in a labeled section, with prototype connections where supported |
| **HTML** | A responsive draft or interactive review panel | A local comparison page with working interactions and a hidden verdict |
| **Both** | The same words and open questions in both places | The same lettered options in Figma and the browser |

For Figma, connect a Figma integration with write access in Claude or Codex and specify a destination file and page, or request a new draft. The skills put new work in a separate section and preserve the originals. If an effect depends on browser code, choose Both to see editable key states in Figma and try the motion in HTML. Edits in one place don’t automatically update the other.

Try “Review this page for first-time visitors. Put the revised copy in a new section on the Explorations page in Figma.” Or “Give me five ways to simplify checkout. Use both formats and put the Figma work in a new draft.”

You can still ask for just the words or just the ideas in chat.

## Clear Copy

You ask for a punchier subject line. Clear Copy asks what you want the email to achieve.

“Get a few operations directors to reply and ask for a sample report.”

Fair enough. So why does the email end with a link to book a call?

I built Clear Copy to catch that sort of thing. It looks at who you’re writing to, what they need to know and whether the next step makes sense for them. In this case, I’d keep the subject line for now and try a different ending.

> Want to see a sample report? I can send one over.

### Try it on something you’re about to publish

```text
/ian:clear-copy Review this homepage for operations directors who arrive
by referral. We want them to request a demo. What might stop them,
and what would you change first?

[Paste your copy here]
```

In Codex, start with `$clear-copy`.

**Even for one headline?** Yes. Clear Copy asks one question and waits before drafting or reviewing, even with a detailed brief. If you’re starting from scratch, it helps you build the brief one answer at a time. If you’ve already agreed on a direction in this conversation, it gets to work. You can also say “no questions” or ask for “copy only”.

**Want a second opinion?** Clear Copy reads the piece first. It might share something that caught its eye, then it asks one question and waits for your take. Once you agree on what the piece should achieve, it suggests the changes that matter most.

**Reviewing a whole page?** Choose HTML or Both for a local review panel. Start with the questions your reader needs answered in **Strategy**, work through suggestions in **Review**, then read your choices together in **Preview**. Flag anything that needs checking. Copy your decisions back into chat before closing. Your source file stays untouched.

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

First, decide how much can change. For a focused edit, you can also ask for design or copy notes on surrounding sections. They stay untouched. For a bigger rethink, the skill asks about the goal and what to preserve.

**You get to steer before anything gets built.** You'll see the decision, what stays fixed and one line about each idea. Go ahead, swap a few ideas or change the whole approach. Say “just build it” to skip the pause.

Each round answers one question. The five might range from subtle to prominent, or show five ways to address the same hesitation. At least one should make you think, “I hadn't thought of doing it that way.” For example, a reminder app could offer to set the next reminder the moment you finish today's task.

The brief sets the kind of exploration. For a brand launch, each direction can tell a different story through layout, motion and interaction. For checkout, you might compare five ways to correct an address without losing progress. If one page does both jobs, test it with someone who wants to explore and someone who came to buy.

Ideas can improve as you try them. If a prototype exposes a problem that changes the idea, you'll get a chance to redirect that part before the rest gets polished.

In Figma, compare the labeled frames and try the linked flows. For HTML, use the in-app preview or open the file in a browser. Try each approach on the same task. Put your two favourites side by side, then see whether the recommendation changes your mind.

Paste your feedback into the chat. You can keep the best part of one option, borrow something from another or ask for a closer look at a single direction.

If you only want ideas, ask for concepts in chat. The bundled preview builder runs locally with Python 3 and its standard library.

## Install

Claude bundles both skills in one plugin called `ian`. In Codex you can install either skill on its own.

The standalone HTML panel builders use Python 3 and its standard library. Figma delivery uses your host’s connected Figma tools. Keep the entire skill folder together, including scripts and assets.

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
