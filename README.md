# Clear Copy and Give Me Five

Two skills for Claude Code and Codex. I made them for the moments when it’s easy to start polishing too soon.

- **[Clear Copy](#clear-copy)** helps you decide what to say to prospective customers and how to say it.
- **[Give Me Five](#give-me-five)** lets you try five ways to solve the same design problem before you commit to one.

[Install the skills](#install) · [Choose Figma, HTML or both](#choose-your-output) · [How I built them](#how-i-built-them)

## Clear Copy

You want someone to reply and ask for a sample report. You ask AI for a punchier subject line. But the email ends with “Book a call.”

Clear Copy looks for that kind of mismatch. It might suggest changing the last line first.

> Want to see a sample report? I can send one over.

Use it to plan, draft or review a landing page, sales email, proposal or case study. It asks about the reader and the goal, checks which claims you can support and suggests what to change or keep.

**Try it** with a draft, URL or Figma frame.

> Review this page for someone who clicked our ad. We want them to book a call. Can they tell what they’ll get out of those 30 minutes?

> Review this case study frame in Figma. We want a small-business owner to picture what they could build. Does the page show that, or mostly how we work?

## Give Me Five

I asked for five ideas for our services page. So much changed between versions that comparing them was a design project in itself.

Now each round focuses on one decision. You agree on what can change. Give Me Five can use your design system and code to keep everything else consistent.

**You see the five ideas before it builds anything.** You can swap an idea or change the whole approach. At least one idea should challenge an assumption. If you’re designing a daily reminder, the assumption might be that someone has to set it. Could finishing today’s task set up tomorrow’s automatically?

For tasks like booking a call, it checks what makes each idea useful. Take away the animation and the artwork. Can you still tell how each option helps someone decide or act?

Once you approve the set, try the prototypes side by side. Ask the AI to hide its recommendation until you’ve made your own pick. Then compare the trade-offs, borrow an idea from another option or refine the one you like.

**Try it** on a single interaction or a whole experience.

> Show me five ways to help someone fix a mistyped postcode at checkout. Keep the rest of the form as it is.

> We make variable fonts. How could visitors discover what our typeface can do by playing with the homepage? Keep the download button easy to find.

## Choose your output

For visual work, both skills ask where you want to review it. You can also say up front.

| | Clear Copy | Give Me Five |
|---|---|---|
| **Figma** | Editable drafts or original and proposed copy side by side | Editable designs with prototype links where supported |
| **HTML** | A responsive draft or a review panel where you can accept, edit or flag suggestions | A browser preview to try the interactions and compare two favourites |
| **Both** | The same copy in each, with the same questions still to answer | Matching design options, including key frames for browser-only effects |

To create frames, connect Figma with write access. Pick a file and page or request a new draft. New frames go in a separate section. HTML previews run locally. Edits don’t sync between formats.

Ask for “copy only” or “ideas only” to stay in chat. Say “no questions” to skip the interview.

## How I built them

Each skill is a set of instructions for the AI, with examples, test prompts and a small tool for building HTML previews.

**Clear Copy** draws on [Steven Pinker and William Zinsser](skills/clear-copy/references/principles.md), and on [reading research and advice on positioning](skills/clear-copy/references/messaging.md). One [test](tests/clear-copy.md) checks whether a shorter headline still makes it clear that a result came from a pilot.

**Give Me Five** takes inspiration from [gstack’s Design Shotgun](https://github.com/garrytan/gstack). I turned the problems I ran into on the services page into [tests for keeping the ideas focused and easy to compare](tests/give-me-five.md).

## Install

| Skill | Claude Code | Codex |
|---|---|---|
| Clear Copy | `/ian:clear-copy` | `$clear-copy` |
| Give Me Five | `/ian:give-me-five` | `$give-me-five` |

Once installed, type the command followed by your request. The HTML review and comparison tools use Python 3.

### Claude Code

Run these [plugin commands](https://code.claude.com/docs/en/discover-plugins) in a terminal to install both skills, then start a new session.

```sh
claude plugin marketplace add ianahall/skills
claude plugin install ian@ianahall-skills
```

### Codex

[Download the ZIP](https://github.com/ianahall/skills/archive/refs/heads/main.zip) and unzip it. Copy either or both of these folders into `~/.agents/skills/`. Keep everything inside each folder. Give Me Five has its own Codex version, so its folder is under `codex/`.

- [skills/clear-copy](skills/clear-copy)
- [codex/give-me-five](codex/give-me-five)

Or paste this into [Codex](https://developers.openai.com/codex/skills/).

> Install `skills/clear-copy` and `codex/give-me-five` from `https://github.com/ianahall/skills` as personal Codex skills.

Restart Codex if the skills don’t appear.

<details>
<summary>Other ways to install</summary>

For a manual Claude Code install, copy [skills/clear-copy](skills/clear-copy) or [skills/give-me-five](skills/give-me-five) into `~/.claude/skills/`. Use `/clear-copy` or `/give-me-five` for these standalone copies.

I haven’t tested Cowork or installation on a second machine.

</details>

## Updates

For Codex, replace the installed folders with the latest copies. For Claude Code, run these commands in a terminal and start a new session.

```sh
claude plugin marketplace update ianahall-skills
claude plugin update ian@ianahall-skills
```

Shared as is. Open an issue for bugs or ideas. I don’t take sales or partnership enquiries about these.

[MIT license](LICENSE)
