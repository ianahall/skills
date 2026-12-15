# Skills

Skills I've built for Claude and use at work. They install together as one plugin named `ian`, so each skill shows up as `ian:<name>`.

| Skill | What it's for |
|---|---|
| [clear-copy](#clear-copy) | Plan, write and review marketing copy that fits its purpose, using writing advice from Steven Pinker and William Zinsser |
| [give-me-five](#give-me-five) | Try five ways to solve one design problem, compare two finalists and see which one Claude recommends |

## give-me-five

Try this in Claude Code after [installing](#install).

```text
/ian:give-me-five Explore five ways to set a task reminder. Keep the layout and hide your pick until I ask.
```

Open the resulting HTML file in a browser. Switch between A–E, try the same task in each, or compare two side by side. Choose a direction and copy your feedback into chat before closing the page. In blind mode, the recommendation stays folded away until you open it.

Invoke the skill explicitly. Ask in plain language for a short interview, concepts only, or a closer look at your favourite. The test brief records assumptions, a difficult case and ordered criteria. Use Expand for tall pages. Phone mode fits laptop screens.

The skill checks the finished designs for duplicates. When you ask to implement a pick, it checks the result against the preview before offering cleanup.

The bundled viewer builder uses Python 3 and its standard library. It runs locally when building previews. No APIs or extra packages are required by the builder. The skill can also assemble the page directly. clear-copy is Markdown only.

## clear-copy

Ask an AI for landing page copy and you get tidy sentences that could be about any company. The grammar is fine. The page is aimed at nobody in particular, promises what every competitor promises, and makes up for missing proof with adjectives.

The model isn't the problem. It doesn't know who your reader is, what you want them to do, or what you actually did for your last client. You know all of that, and you know it so well that you can't see what a stranger is missing.

clear-copy closes that gap by asking before it writes.

### What it does

| You bring | It does |
|---|---|
| An idea or a blank page | **Brief.** About six questions, one at a time, ending in a one-page message brief: the reader, the promise, the proof, the ask, and the page's content in priority order |
| An agreed brief | **Draft.** Copy as a plain document, with a word budget per section and two or three options for the lines that carry it |
| Existing copy: text, a file or a Figma frame | **Review.** Findings in order of importance: fit to purpose, message, order, clarity, cuts |

### What's different about it

- **It asks for the instance.** Say "we help teams align on strategy" and it asks what happened, for whom, and what the client would have seen. The answer is usually the copy.
- **It asks what this piece is for, every time.** It reads your company's own files for background (objectives, positioning, a facts file), but those never say what this page or email is meant to do. So before it writes or reviews, it asks: what are you trying to accomplish with this copy, specifically? A page whose proof supports a different promise gets caught here, before anyone polishes a sentence.
- **It keeps the truth through the edit.** No made-up numbers, clients or quotes, and no rewrite that says more than the facts do: a two-week pilot stays a two-week pilot. Where a fact is missing it leaves a marked gap and a question: `[proof: what changed for the client, as a number?]`.
- **It shows the copy before the design.** With Figma connected, it can put the agreed words into a plain grey-box frame, so you see the message at its real length and order before a designer starts. Changing your mind then costs ten minutes, not a redesign.
- **It reasons from sources and says so.** The writing advice is paraphrased from Steven Pinker and William Zinsser. The messaging advice comes from Nielsen Norman Group's reading studies and from practitioners. Each point is marked with where it came from and how well supported it is, and Claude is told to use its own judgment and say when it departs from them.
- **It gives you a reader test.** Once you've briefed it, it shares your blind spots. For a substantial piece it suggests showing the copy to one person like your reader and asking a single neutral question, such as "What would you expect to pay?"

### The advice inside

The skill carries the working advice of people who have thought hard about clear writing and honest selling, paraphrased and credited point by point. A sample:

**Steven Pinker** (*The Sense of Style*)
- The main cause of unclear writing is the curse of knowledge: once you know something, you can't easily imagine not knowing it. You can't feel it from the inside, so a real outsider has to read the draft.
- Understanding is made of images, not words. Nobody can picture a framework or a process. Name what a person would see.
- Give an example for every general claim, and a point for every example.
- Start a sentence with what the reader already has, and end on the news.

**William Zinsser** (*On Writing Well*)
- Can you say the same thing in fewer words? Bracket every word that does no work, then read it without them.
- Organisations sound alike because the people have been written out. Say who did what.
- "Due to the fact that" is "because". "At this point in time" is "now".

**Nielsen Norman Group** (reading studies)
- People scan web pages; by one estimate they have time to read about a fifth of the words. Headings have to make sense read alone.
- In their test, neutral wording beat promotional wording. Readers spend effort discounting hype.

**April Dunford, Jakob Nielsen and others** (positioning and messaging)
- Start from what the reader would do without you, not from what you offer.
- Test a headline two ways: could a competitor say it, and would anyone claim the opposite?

Where these disagree, the skill says so and picks a side. Pinker would stop Zinsser from cutting a needed example. Clear writing wins over marketing habit when a benefit turns generic.

### An example

A made-up exchange.

> **You:** I need a LinkedIn post about our AI work for operations leaders. We help them leverage AI to drive operational efficiency.
>
> **Claude:** Any firm selling AI could say that, and an operations leader can't picture it. Pick one client. What was going wrong before you arrived, and what did you do?
>
> **You:** One had a pilot that sat unused for months. We rebuilt it around what the warehouse team did each morning, and now they use it.
>
> **Claude:** That story is the post. What would you like another operations leader to do after reading it?
>
> **You:** Tell us where their own pilots stalled.
>
> **Claude:**
>
> Our AI pilot sat unused for months.
>
> We rebuilt it around what the warehouse team did each morning. Now they use it.
>
> If your team tried a pilot and went back to the old routine, where did the pilot get in the way?

The post doesn't claim the team got faster, because nobody said they did.

### Your company's facts

The skill works with no setup: it asks for what it needs. To save re-explaining, it also reads what your project folder already holds, such as project instructions, positioning or voice notes, and a file named `copy-facts.md` with your audiences, offers and real results. There's a template in `skills/clear-copy/references/facts-template.md`. Keep yours private, in your own project. This repo holds none, and the skill uses only the facts of the project it's working in.

### Sources

- Steven Pinker: *The Sense of Style*, his essays and lectures on writing, and a 2025 interview with David Perell.
- William Zinsser: *On Writing Well* and his talks.
- Nielsen Norman Group's studies of how people read on the web.
- April Dunford on positioning; Blair Enns and David C. Baker on selling expertise.

Their advice is paraphrased and credited. None of them had any part in this project or endorses it.

## Install

**Codex.** Copy [codex/give-me-five](codex/give-me-five) into `~/.agents/skills/` and invoke it with `$give-me-five`. This explicit-only version includes the same offline viewer as the Claude plugin.

Not yet tested on a second machine or in Cowork.

**Claude Code, or the Code tab of the Claude desktop app.** In a terminal:

```
claude plugin marketplace add ianahall/skills
claude plugin install ian@ianahall-skills
```

Restart the app or start a new session.

**Cowork.** In Customize, open Plugins, add a marketplace, enter `ianahall/skills` and install ian.

**By hand.** To install only Give Me Five, copy the entire `skills/give-me-five` directory to `~/.claude/skills/give-me-five` and use `/give-me-five`. For clear-copy alone, copy `skills/clear-copy` into `~/.claude/skills/`.

## Updates

Claude doesn't update third-party plugins by itself unless you turn auto-update on for this marketplace. By hand:

```
claude plugin marketplace update ianahall-skills
claude plugin update ian@ianahall-skills
```

## License

MIT. See [LICENSE](LICENSE).
