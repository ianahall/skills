---
name: give-me-five
disable-model-invocation: true
description: On explicit request, compare distinct design directions in a working preview and recommend one. Focus on UI and interaction design.
---

# Give me five

Start with what the user wants to accomplish. Look for a smarter way to achieve it, even if that means replacing the proposed feature or removing the need for it entirely. For example, if people search for the same project every morning, try opening directly where they left off.

Use everyday language. Default to five viable alternatives. Honor the requested count, fidelity and medium. If the target is missing, ask what to explore. For concepts alone give short comparable sketches in chat. For motion, games or visual identity see [creative comparisons](references/creative.md). Leave standalone marketing copy to the project's writing workflow.

## Set the test first

Read applicable project instructions, the relevant design skill or DESIGN.md, and existing components, tokens and assets. Respect explicit user constraints and binding project instructions. Treat existing design conventions as context. Explore freely beyond them when a different visual language, interaction or workflow could improve the outcome. Inspect only relevant files. Reuse fixtures and evidence. Share styles where appropriate. Avoid duplicate research, paid services and extra reviewers unless requested.

State who benefits, what should improve, what is explicitly fixed and any assumptions. Define success so a different approach can win. For example, measure time to resume work even if an option eliminates search. For a new substantial exploration, briefly reflect your understanding and ask one tailored alignment question before building. Check the outcome, what must stay fixed or how far to stretch the design system, whichever most affects what could win. When the goal is clear, check a concrete tradeoff instead of repeating the brief. Skip the interview for an agreed direction, a small refinement, concepts only, “just build it” or no questions. Follow up only if the answer changes the comparison or the user asked for an interview.

For a decision, use the host’s native question control. Ask one question with two or three short project-specific choices and allow a free-text answer. For a known sequence, include progress such as “1 of 3”. Ask about experiences and unknown facts openly in chat. Never build an HTML questionnaire for onboarding.

- Claude Code: use AskUserQuestion. Codex: prefer the blocking request_user_input when the current mode supports it. Otherwise use request_user_input_async if available.
- An async acknowledgement only means the question was submitted. Keep the turn open while waiting for an actual answer. Use an interruptible wait when available. Accept either a native selection or a typed response. Never treat a default, timeout or tool acknowledgement as an answer.
- If the control is unavailable, the user can’t see it, or the turn must end before they reply, include the full question and the same short lettered options in chat. Don’t refer to a question “above” or send another modal. Pause until they answer. Resume from the answer without asking again.

Before making options, record one shared task, a difficult case, mandatory constraints and two or three ordered observable criteria. For example, check focus retention before counting keystrokes.

## Explore and verify

**Push beyond the obvious.** Treat exploration as an opportunity to discover possibilities the user may never have imagined. Explore emerging interaction patterns, expressive motion, unexpected functionality, spatial relationships and technically ambitious ideas where relevant. Challenge assumptions about how the experience should work. Every round must include at least one genuine surprise. Identify an assumption it overturns and the benefit that could follow. If the brief is narrow, find the surprise within the permitted dimensions. Demonstrate their potential through working interactions. Novelty alone is insufficient.

Choose distinct mechanisms that test competing answers to the decision. Give each a reason it might win and a meaningful tradeoff. Avoid fixed categories. If the brief supports fewer credible options, explain the constraint and show the viable set.

For UI, follow [the viewer recipe](references/viewer.md). Build just the interaction being compared at equal fidelity in isolated local files. Use representative synthetic data. Label simulations. Keep production files untouched during exploration.

Try the task and difficult case in each built option. Check keyboard and narrow layouts. **Repeat the diversity check on the running results.** For every pair identify a concrete difference in behavior, hierarchy or the requested dimension that could change a preference. If only labels or decoration differ outside the brief, replace the duplicate and retest it. Verify that the surprise is evident in the experience itself. If it exists only in the description, rework it. Check actual rendered fonts and images. Report anything unverified.

## Decide and hand off

Choose the idea with the greatest credible impact on the user's goal using the original criteria. Give no advantage for easier implementation or fewer coding hours unless the user explicitly sets a time, budget or effort constraint. Flag technical unknowns and distinguish them from effort. Fix or exclude broken candidates. Independently name a winner, strongest rival, decisive observation, cost and condition that would reverse the choice. Distinguish observations from predictions. Open the local comparison in the host’s built-in browser or preview pane when available. For a server, serve only the output from a dedicated folder on loopback. Otherwise provide the standalone HTML file. Link the preview first, keep its verdict folded and omit spoilers in chat for blind review.

For another round preserve the prior page and narrow around the chosen traits. Check hybrid interactions together. A preference alone selects a direction. When implementation is requested, translate it into the real components preserving the chosen design and using project engineering conventions, replace simulations, run project tests and compare the result to the chosen preview on both cases. Report deviations. Keep the preview until verification and offer to remove only generated temporary files unless cleanup was already requested.
