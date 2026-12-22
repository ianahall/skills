# Clear Copy and Give Me Five

**Delegate the creative work. Bring your judgment.**

I built these two skills so I could brief Claude the way I’d brief a talented writer or designer. A good collaborator doesn’t just take the order. They ask the question you hadn’t thought of, tell you when the brief is off and come back with ideas you wouldn’t have had.

- **[Clear Copy](#clear-copy)** works out what to say before polishing how to say it, then drafts or reviews copy for the reader you want to reach.
- **[Give Me Five](#give-me-five)** explores five genuinely different ways to solve one design problem and builds prototypes you can compare.

Both explain what they recommend and why. You make the final call.

**First time using a skill?** It’s a way of working you call up with one command. [Install both](#install), then try one of the prompts below.

## Clear Copy

You want someone to reply and ask for a sample checklist. You ask AI for a punchier subject line. But the email ends with “Book a call.” Clear Copy spots that mismatch and suggests fixing the last line first.

> Want to see a sample checklist? I can send one over.

What it does that a quick prompt won’t:

- **Asks the one question only you can answer, then waits.** For a services page aimed at founders: “Have they decided to hire an agency, or are they still figuring out whether design is holding them back?” The first reader needs help choosing a partner. The second needs help naming the problem.
- **Plays your point back to you.** Before it recommends a direction, it says what it thinks you’re trying to say, to whom and what you want them to do. It’s specific enough to be wrong, so you can correct it in a sentence.
- **Tells you when the goal is weak.** If the objective is vague or tries to do three jobs, it proposes a better one and explains why. You choose, and it works to your choice.
- **Won’t let a claim outrun the proof.** “Three teams use it daily” doesn’t become “saves two hours a day”. It gives you the strongest wording you can support and says what evidence would justify more. When it shortens a line, “in a two-week pilot” survives.
- **Reads like a stranger.** Reviews start where your reader starts. Where would they get lost? What would they think you’re claiming? Which paragraph would they skip? For long pieces, it can hand the piece to a fresh Claude that hasn’t seen the brief, so nothing fills the gaps for you.
- **Keeps your voice.** It tries several versions of the lines that matter, keeps the strongest and leaves good original lines alone. Edits that only sound different get reverted.

![Clear Copy shows the original meeting request alongside a suggested invitation to reply for a sample.](docs/images/clear-copy.png)

Use it for landing pages, sales emails, proposals, case studies and LinkedIn posts. The HTML review panel lets you accept, edit or flag each suggestion. Say “copy only” to skip the strategy discussion or “no questions” to go straight to the work.

**Try it** with a draft, URL or Figma frame.

> `/ian:clear-copy` Review this page for someone who clicked our ad. We want them to book a call. Can they tell what they’ll get out of those 30 minutes?

> `/ian:clear-copy` Tighten these employee spotlight answers. Keep the questions as written. Does this still sound like the person we interviewed?

> `/ian:clear-copy` Review this case study frame in Figma. We want a small-business owner to picture what they could build. Does the page show that, or mostly how we work?

## Give Me Five

I asked AI for five ideas for our services page. So much changed between versions that comparing them was a design project in itself. Give Me Five fixes that.

What it does that a quick prompt won’t:

- **Asks the question that changes the answer.** “Get us more bookings” could mean too many empty slots or too many calls with people you can’t help. A mistyped postcode and one outside your delivery area need different fixes.
- **Changes one thing at a time.** Each round focuses on one decision and holds everything else steady, using your design system and code where it can. You compare ideas, not noise.
- **Pitches before it builds.** You see five one-line ideas first. Swap one, change the approach or approve the set.
- **Guarantees at least one surprise.** It names the obvious answer and its obvious opposite, then pushes past both. Designing a daily reminder? Maybe nobody has to set it. Finishing today’s task could set up tomorrow’s.
- **Checks the ideas really differ.** Strip away the styling and animation. If two options help people in the same way, one gets replaced before you see it.
- **Recommends without deciding for you.** Try working prototypes side by side. Unfold the recommendation to see where the top two differ and what would change the pick, or ask for a blind review and judge first.

![Give Me Five compares two ways to recognise a book, by its cover or the last passage you read.](docs/images/give-me-five.png)

**Take your pick back to chat.** In the HTML viewer, click **Choose** on a design and add a note like “Keep the excerpt from C, but bring back the cover from A.” Click **Copy reply** and paste it into your chat. Choosing a design leaves your project untouched.

**Try it** on a single interaction or a whole experience.

> `/ian:give-me-five` Show me five ways to help someone fix a mistyped postcode at checkout. Keep the rest of the form as it is.

> `/ian:give-me-five` We make variable fonts. How could visitors discover what our typeface can do by playing with the homepage? Keep the download button easy to find.

## Choose your output

Say where you want to review the work, or choose from the available formats. Give Me Five combines that choice with approving the ideas.

| | Clear Copy | Give Me Five |
|---|---|---|
| **Figma** | Editable drafts or original and proposed copy side by side | Editable designs with prototype links where supported |
| **HTML** | A responsive draft or a review panel where you can accept, edit or flag suggestions | A browser preview to try the interactions and compare two favourites |
| **Both** | The same copy in each, with the same questions still to answer | Matching design options, including key frames for browser-only effects |

Creating editable frames requires a connected Figma tool that can write native layers and edit access to the destination. A link or read-only connection lets you supply context. Pick a file and page or request a new draft. New frames go in a separate section. Edits don’t sync between formats.

**Working with client material?** The skills keep drafts in private folders outside source control by default. The HTML builders run locally. Each file contains the supplied review text or full prototype code and embedded assets. Check what’s inside before forwarding it. Your choices and notes stay in the viewer until reload. Use **Copy decisions** in Clear Copy or **Copy reply** in Give Me Five to take them back to chat. Neither viewer sends anything automatically.

Ask for “copy only” or “ideas only” to stay in chat. Say “no questions” to skip the interview.

## How I built them

Each skill is a set of instructions for the AI, with examples, test prompts and a small tool for building HTML previews.

Already using [Corey Haines’s marketing skills](https://github.com/coreyhaines31/marketingskills)? Both skills can use your existing `.agents/product-marketing.md` or the `product-marketing.md` in the named client’s folder. No setup required.

**Clear Copy** draws on [Steven Pinker and William Zinsser](skills/clear-copy/references/principles.md), on [reading research and advice on positioning](skills/clear-copy/references/messaging.md), and on [Felix Rieseberg’s advice](https://felixrieseberg.com/the-slop-machine-is-a-great-editor/) to play ideas back and read like a first reader. One [test](tests/clear-copy.md) checks whether a shorter headline still makes it clear that a result came from a pilot.

**Give Me Five** takes inspiration from [gstack’s Design Shotgun](https://github.com/garrytan/gstack) and borrows anti-default checks from [antialgorithm](https://github.com/mankidev/antialgorithm). I turned the problems I ran into on the services page into [tests for keeping the ideas focused and easy to compare](tests/give-me-five.md).

## Install

| Skill | Claude plugin | Codex |
|---|---|---|
| Clear Copy | `/ian:clear-copy` | `$clear-copy` |
| Give Me Five | `/ian:give-me-five` | `$give-me-five` |

Once installed, type the command followed by your request. The HTML review and comparison tools use Python 3. The screenshots above use fictional examples.

### Claude Cowork

1. If you see separate Chat and Cowork tabs, select Cowork first. Open **Customize → Plugins**.
2. Choose **Add → Add marketplace → Add from a repository** and enter `ianahall/skills`.
3. In **Discover**, select **ian** and click **Add**. This installs both skills.

These steps follow [Anthropic’s plugin guide](https://support.claude.com/en/articles/13837440-use-plugins-in-claude). Your organisation may restrict marketplaces. I haven’t verified a fresh install in Cowork or on a second machine.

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

</details>

## Updates

For Codex, replace the installed folders with the latest copies. For Claude Code, run these commands in a terminal and start a new session.

```sh
claude plugin marketplace update ianahall-skills
claude plugin update ian@ianahall-skills
```

### Maintaining the two versions

Edit `skills/give-me-five` first. Clear Copy uses one folder for both hosts. Its `scripts/_preview.py` is the source for the shared export helper. From the repository root run `python3 scripts/sync_skills.py --write` to regenerate copies, then `python3 scripts/sync_skills.py` to check parity. Codex keeps its own invocation metadata. Run `python3 -m unittest discover -s tests` for automated checks. The Markdown walkthroughs are manual tests.

Shared as is. Open an issue for bugs or ideas. I don’t take sales or partnership enquiries about these.

[MIT license](LICENSE)
