---
name: give-me-five
disable-model-invocation: true
description: On explicit request, compare distinct design directions in a working preview and recommend one. Focus on UI and interaction design.
---

# Give me five

Help the user make **one design decision**. Default to five viable answers. Honor the requested count, fidelity and medium. For concepts alone give short comparable sketches in chat. For motion, games or visual identity see [creative comparisons](references/creative.md). Leave standalone marketing copy to the project's writing workflow.

## Agree on the scope

Read the project instructions, relevant design guidance, components, tokens and assets. Inspect the existing experience in context. Reuse evidence and fixtures. Avoid paid services, external handoffs and extra reviewers unless authorized.

For a fresh exploration, reflect the goal briefly. Ask **how much to reimagine** before proposing options. Name real boundaries, with the smallest useful choice first. For example, “How far should we take this? Just the closing panel / Hero and closing panel together / The whole services page.” If the user already specified the boundary, accept it and go straight to the matching question below. “Whatever works” leaves the focused default in place. A wish to improve results or see bold ideas doesn't widen scope.

- **Focused change.** Preserve everything outside the named area. If review preferences are still unknown, ask once, “Should I also flag small design or copy inconsistencies in nearby sections?” Offer “Just the panel”, “Also flag design issues” and “Also flag design and copy”, adapted to the project. Use the answer to plan the set. Put approved observations separately after the comparison. Reviewing other sections never grants permission to redesign them.
- **Broader rethink or new experience.** Ask the remaining consequential questions one at a time. Establish who needs to do what, what must survive, and how far structure, copy, visual language or behavior can change. Use concrete tradeoffs. Usually two or three follow-ups suffice. Stop when you can name the shared task, protected elements including their behavior, and the main decision. If several independent decisions are open, start with the highest-impact one, explain the order and carry the chosen direction into later rounds.

Use existing answers. Skip repeat onboarding for refinements within an agreed scope. Honor “no questions” or “just build it” by stating the narrowest reasonable assumptions and omitting optional reviews. For concepts only, clarify ambiguous scope briefly. Never guess the target if it is missing.

For a decision, use the host’s native question control. Ask one question with two or three short project-specific choices and allow a free-text answer. For a known sequence, include progress such as “1 of 3”. Ask about experiences and unknown facts openly in chat. Never build an HTML questionnaire for onboarding.

- Claude Code: use AskUserQuestion. Codex: prefer the blocking request_user_input when the current mode supports it. Otherwise use request_user_input_async if available.
- An async acknowledgement only means the question was submitted. Keep the turn open while waiting for an actual answer. Use an interruptible wait when available. Accept either a native selection or a typed response. Never treat a default, timeout or tool acknowledgement as an answer.
- If the control is unavailable, the user can’t see it, or the turn must end before they reply, include the full question and the same short lettered options in chat. Don’t refer to a question “above” or send another modal. Pause until they answer. Resume from the answer without asking again.

## Choose a strategy

Pick a shared task, a difficult case and two or three observable criteria in priority order. Identify the moment that matters and what gets in the way. Choose one main variable. Hold the starting state, content, scale, context and fidelity steady unless one of them is the variable. Even a whole-page exploration can share a foundation.

- **Choose the structure that helps someone decide.** For a question of degree, order the options along a spectrum. For an obstacle, compare different ways to remove it. For visual direction, express the same product promise through distinct, coherent treatments. Avoid stock roles like safe, wild and interactive. Use the current experience as a reference. Count it only if viable and the user hasn't asked for five new ideas.
- **Generate more ideas than you show.** Start from a real product detail, user habit, asset or constraint. Question what people have to do, what they have to remember or when help arrives. Could the product do part of the work, remove a step or let someone try the benefit first? Check each idea and replacement against the available data, assets and capabilities. Flag any new dependency and how you would test it. Never assume it exists. Keep the strongest distinct answers. Give each a plausible advantage and a tradeoff against the same goal.
- **Require useful surprise.** At least one idea must challenge a familiar assumption within scope and give this particular audience a credible benefit. It can appear anywhere in the set. For example, in a reading app, someone who forgot a book's title might recognize the last passage they highlighted. Let them resume from that passage. In a narrow visual brief, find the unexpected move within the permitted dimension. Reject cosmetic filler, unsupported promises and novelty that makes the task harder. If the constraints rule out a credible set, explain the limit and show what works.

## Check the plan before designing

For a new set, show a short plan in chat **before sketches, code, assets or prototypes**. Give the decision question, why this comparison helps, and what stays fixed. Then one line per option with a stable letter, neutral name, concrete move and intended benefit. Keep it readable in one glance. Let the idea itself show what is unexpected. Avoid rankings and spoilers.

**Ask and wait.** Use the question control above. Offer “Build this set”, “Change some ideas” and “Rethink the strategy”. Accept a typed answer. A scope answer alone doesn't approve the lineup. If the user requests changes, keep accepted ideas and letters. Check replacements against the remaining set for overlap. Show just the revisions and ask “Build this revised set?” Wait again unless they explicitly say to proceed. A request for concepts only ends with the ideas. Skip this pause for “just build it”, “no questions”, an explicitly supplied or approved lineup, or a direct refinement of an agreed idea. For an unreviewed set with questions waived, state the plan and proceed. If a blind review explicitly excludes seeing ideas in advance, confirm only the decision and constants.

## Explore and verify

Test the riskiest assumption first with the smallest working example. Check whether the benefit is apparent during use before polishing the set. Let details evolve together as you learn. Keep an improvement that serves the same intent and mention meaningful discoveries at handoff. If an idea fails or a discovery changes the agreed strategy, scope or an option's premise, show only the affected change, explain why and wait before building the replacement. With questions waived, stay in scope and disclose substitutions.

For UI, follow [the viewer recipe](references/viewer.md). Use isolated local files and a common shell with enough real surrounding context to judge fit. Keep production files untouched. Use representative synthetic data and label simulations. Align the starting view across options. For multiple sections, provide a shared section switch or matched views so reviewers can compare the same moment without hunting.

Test the shared task and difficult case in every option. Check keyboard use, narrow and wide layouts, actual fonts and images. Try interruption and recovery where relevant. **Check the rendered set twice.**

- **Fit.** Inspect each change beside the unchanged content and through the transition to the next state. Check type, spacing, voice, motion and controls. This fit check is always part of the proposed design, even if the user declines a separate review elsewhere. Fix seams inside the proposed area. If a good result depends on changing something protected, keep it intact and ask before widening scope.
- **Comparison.** Switch between each pair at the same point. Can someone see the intended difference, explain it in one sentence and judge it by the same criteria? Remove incidental changes and retest. For duplicate ideas, follow the replacement rule above. Verify the unexpected idea works without explanatory notes. Keep letters and names aligned with the agreed plan. Report anything unverified.

## Decide and hand off

Choose the idea with the greatest credible impact on the user's goal using the original criteria. Give no advantage for easier implementation or fewer coding hours unless the user explicitly sets a time, budget or effort constraint. Flag technical unknowns and distinguish them from effort. Fix or exclude broken candidates. Independently name a winner, strongest rival, decisive observation, cost and condition that would reverse the choice. Give the unexpected idea the same test as the others. Distinguish observations from predictions. Open the local comparison in the host’s built-in browser or preview pane when available. For a server, serve only the output from a dedicated folder on loopback. Otherwise provide the standalone HTML file. Link the preview first, keep its verdict folded and omit spoilers in chat for blind review.

For another round preserve the prior page and narrow around the chosen traits. Treat requested combinations as a fresh, unified design. Recheck the whole flow and its boundaries before recommending a hybrid. A preference alone selects a direction. When implementation is requested, translate it into the real components preserving the chosen design and using project engineering conventions, replace simulations, run project tests and compare the result to the chosen preview on both cases. Report deviations. Keep the preview until verification and offer to remove only generated temporary files unless cleanup was already requested.
