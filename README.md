# clear-copy

A skill for Claude that helps you plan, write and review marketing and outreach copy. It is for people who know their work well and find it hard to write about: product people, designers, founders.

AI writes clean sentences. It doesn't know who your reader is, what you want them to do, or what you have actually done for clients. So this skill asks before it writes, and judges copy against its purpose before its wording.

## What it does

| You bring | It does |
|---|---|
| An idea or a blank page | **Brief.** A short interview, about six questions, that ends in a one-page message brief: the reader, the promise, the proof, the ask, and the page's content in priority order |
| An agreed brief | **Draft.** Copy as a plain document, with a word budget per section and two or three options for the lines that matter |
| Existing copy (text, a file or a Figma frame) | **Review.** Findings in order of importance: fit to purpose, message, order, clarity, cuts |

It never invents proof. Where it lacks a number or a client name, it leaves a marked gap and asks.

## Your company's facts

The skill looks for a file named `copy-facts.md` in the folder you are working in. That file holds your audiences, offers and real results. There is a template in `skills/clear-copy/references/facts-template.md`. Keep your own copy private; this repo holds none.

## Where the advice comes from

- **Clear writing:** Steven Pinker (*The Sense of Style*, essays, lectures and a 2025 interview) and William Zinsser (*On Writing Well*), paraphrased, with each point marked by source.
- **Messaging and formats:** Nielsen Norman Group's studies of how people read on the web, and practitioners including April Dunford, Blair Enns and David C. Baker. Each point is marked as evidence, practice or vendor data.

The skill treats these as reasons to think with, not rules. Claude gives its own recommendation and says which is which.

## Install

Nothing here is tested on a second machine yet.

**Claude Code, or the Code tab of the Claude desktop app.** In a terminal, replacing `OWNER` with the GitHub account that hosts this repo:

```
claude plugin marketplace add OWNER/clear-copy
claude plugin install clear-copy@clear-copy
```

Restart the app or start a new session.

**Cowork.** In Customize, open Plugins, add a marketplace and enter `OWNER/clear-copy`, then install clear-copy.

**By hand.** Copy the `skills/clear-copy` folder into `~/.claude/skills/`.

## Updates

Claude does not update third-party plugins by itself unless you turn auto-update on for this marketplace. To update by hand:

```
claude plugin marketplace update clear-copy
claude plugin update clear-copy@clear-copy
```

## Changing the skill

Bump `version` in `.claude-plugin/plugin.json` with every change. A change without a new version reaches nobody.
