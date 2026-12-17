---
name: give-me-five
disable-model-invocation: true
description: On explicit request, plan and compare design directions for interactive brand experiences, task flows and UI details in Figma, HTML or both. Recommend one.
---

# Give me five

Help the user make **one design decision**. Default to five viable answers. Honor the requested count, fidelity and medium. For concepts alone give short comparable sketches in chat. For motion, games or identity, also consult [creative comparisons](references/creative.md). Leave standalone marketing copy to the project's writing workflow.

## Agree on the scope

Read the project instructions, relevant design guidance, components, tokens and assets. A Figma link or selection supplies context. It doesn't choose an output or authorize edits. Inspect the relevant frames, text, dimensions, variants and rendered layout with the connected Figma tools when accessible. Say what you could inspect. Keep source files read-only. Inspect the existing experience in context. Reuse evidence and fixtures. Avoid paid services, external handoffs and extra reviewers unless authorized.

For a fresh exploration, reflect the goal briefly. Ask **how much to reimagine** before proposing options. Name real boundaries, with the smallest useful choice first. For example, “How far should we take this? Just the closing panel / Hero and closing panel together / The whole services page.” If the user already specified the boundary, accept it and go straight to the matching question below. “Whatever works” leaves the focused default in place. A wish to improve results or see bold ideas doesn't widen scope.

- **Focused change.** Preserve everything outside the named area. If review preferences are still unknown, ask once, “Should I also flag small design or copy inconsistencies in nearby sections?” Offer “Just the panel”, “Also flag design issues” and “Also flag design and copy”, adapted to the project. Use the answer to plan the set. Put approved observations separately after the comparison. Reviewing other sections never grants permission to redesign them.
- **Broader rethink or new experience.** Ask the remaining consequential questions one at a time. Establish who needs to do what, what must survive, and how far structure, copy, visual language or behavior can change. Use concrete tradeoffs. Usually two or three follow-ups suffice. Stop when you can name the shared task, protected elements including their behavior, and the main decision. If several independent decisions are open, start with the highest-impact one, explain the order and carry the chosen direction into later rounds.

Resolve ambiguity that would make the options solve different problems before pitching. For example, a mistyped postcode and a valid postcode outside the delivery area need different recovery paths. Check the product first, then ask one specific question if still unclear. With questions waived, pick one case and state it. Use existing answers. Skip repeat onboarding for refinements within an agreed scope. Honor “no questions” or “just build it” by stating the narrowest reasonable assumptions and omitting optional reviews. For concepts only, clarify ambiguous scope briefly. Never guess the target if it is missing.

Use the host’s native question control for every intake and follow-up question. Ask one question at a time. For decisions, offer two or three short, project-specific choices and allow a typed alternative. For experiences or unknown facts, use a free-text question without suggested answers when supported. Show progress such as “1 of 3” for a known sequence. Never build an HTML questionnaire for onboarding.

- In Codex, use the native choice picker. Use `request_user_input` when available, otherwise `request_user_input_async`. In Claude Code, use AskUserQuestion.
- After submitting an async question, keep it pending and wait for a selection or typed reply. Use an interruptible wait such as `clock.sleep` when available. If the wait expires, wait again. An acknowledgement, preselected option or elapsed time never counts as an answer. Do not proceed on an assumption, repeat the choices in chat or open a second picker.
- If the turn must end with a picker pending, leave the question there. Resume from the answer without asking again. Only fall back to asking in chat if the control is unavailable, submission fails, the user says they cannot see it or they prefer chat.

## Choose a strategy

Start with what a person should understand, feel or accomplish. Pick a shared scenario, a difficult case and two or three observable criteria in priority order. **One decision can involve several coordinated design choices.** Infer the approach from the outcome, without another menu. Scope controls where changes are allowed. The approach controls how to explore inside it.

- **Expressive.** For a campaign, identity, story or immersive interaction, compare original concepts that make the same promise tangible. Read [creative comparisons](references/creative.md) before pitching. Keep the audience, brand commitments, core facts, action and fidelity comparable. Let composition, narrative, typography, motion and technology work together where permitted.
- **Functional.** For a task like checkout, isolate the specific friction. Hold unrelated variables still, including data, prices, language, states and controls. Explore meaningful details such as when a cost appears, where focus returns or what survives an error. A surprising solution may remove work entirely. Preserve familiar conventions for consequential actions. Test the same successful path and failure recovery, including retained input, keyboard, mobile and clear consequences. Treat conversion impact as a hypothesis until measured.
- **Hybrid.** When both matter, identify where expression should give way to action. Read [creative comparisons](references/creative.md). Keep the direct route available from the start. Test both the curious visitor and someone ready to act immediately. Eliminate concepts that force the latter through the story.

- **Choose the structure that helps someone decide.** For a question of degree, order the options along a spectrum. For an obstacle, compare different ways to remove it. For visual direction, express the same product promise through distinct, coherent treatments. Avoid stock roles like safe, wild and interactive. Use the current experience as a reference. Count it only if viable and the user hasn't asked for five new ideas.
- **Generate more ideas than you show.** Start from a real product detail, user habit, asset or constraint. Question what people have to do, what they have to remember or when help arrives. Could the product do part of the work, remove a step or let someone try the benefit first? Check each idea and replacement against the available data, assets and capabilities. Flag any new dependency and how you would test it. Never assume it exists. Keep the strongest distinct answers. Give each a plausible advantage and a tradeoff against the same goal.
- **Require useful surprise.** At least one idea must challenge a familiar assumption within scope and give this particular audience a credible benefit. It can appear anywhere in the set. For example, in a reading app, someone who forgot a book's title might recognize the last passage they highlighted. Let them resume from that passage. In a narrow visual brief, find the unexpected move within the permitted dimension. Reject cosmetic filler, unsupported promises and novelty that makes the task harder. If the constraints rule out a credible set, explain the limit and show what works.

### Check what each option does

For functional work and hybrid briefs where someone needs to decide or act, run this test **before pitching** and on every replacement. If approval is waived, run it before building. A motion reference can set the standard for craft while booking, checkout or signup remains the goal.

**If you took away the styling, illustration and animation, would people still have distinct ways to solve the same problem?** Describe each option in plain words without naming the visual device. What obstacle does it address? What can someone now understand, decide or do that helps them reach the goal? Compare the answers in pairs. If two collapse to the same answer, keep the stronger one and replace the other before showing the set. Changing what someone plays with counts only if the result helps with their actual task.

For example, moving a fictional appointment teaches a visitor little about booking their own call. Picking an available time that carries into booking saves a step. Motion can make that handoff clear. In the pitch, lead with the visitor benefit and show how the interaction delivers it.

When the requested decision itself is visual, expressive or about motion, judge the perceptual differences within that brief. Keep the task fixed and avoid inventing features to pass this test.

## Check the plan before designing

For a new set, show a short plan in chat **before sketches, code, assets or prototypes**. Give the decision question, why this comparison helps, and what stays fixed. Then one line per option with a stable letter, neutral name, concrete move and intended benefit. For expressive and hybrid ideas, describe the moment the audience experiences and what it reveals. Check every line against the same scenario and fixed elements. Drop ideas that depend on changing protected fields or copy. Mention dependencies where they matter (for example, address lookup needs a data source). Keep it readable in one glance. Let the idea itself show what is unexpected. Avoid rankings and spoilers.

**Ask and wait.** Use the question control above. Offer “Build this set”, “Change some ideas” and “Rethink the strategy”. Accept a typed answer. A scope answer alone doesn't approve the lineup. If the user requests changes, keep accepted ideas and letters. Check replacements against the remaining set for overlap. Show just the revisions and ask “Build this revised set?” Wait again unless they explicitly say to proceed. A request for concepts only ends with the ideas. Skip this pause for “just build it”, “no questions”, an explicitly supplied or approved lineup, or a direct refinement of an agreed idea. For an unreviewed set with questions waived, state the plan and proceed. If a blind review explicitly excludes seeing ideas in advance, confirm only the decision and constants.

## Choose the output

For a visual deliverable, resolve the format **after plan approval and before building**. If approval was waived, do this just before production. Treat “just build it” as waiving questions. If Figma is already requested, flag any known feasibility limits in the pitch. Format selection never substitutes for plan approval. For ideas only, a plan for review or a chat-only request, stop in chat.

Honor an explicit choice, including “both formats”, without asking again. Reuse it for refinements unless the user changes it. A missing Figma destination is a separate detail. If the format is open and questions are allowed, ask once using the native question control and wait. **“Where would you like to review the work?”**

- **Figma** for editable frames and team review.
- **HTML** for a standalone browser preview.
- **Both** for matching Figma and HTML versions.

Honor a typed alternative. With questions waived and no format specified, use local HTML for a visual deliverable. Never infer permission to write to Figma. For Both, prepare both in this round, delivering either independently if the other is blocked. Use the same content, order, labels and revision in each. Link both, explain any differences and make clear that edits don't sync automatically.

- For Figma or Both, read [Figma delivery](references/figma.md). Check native feasibility before committing to interactions. For physics, shaders or other behavior the available tools can't reproduce, explain the limit up front. Offer key states in Figma and working behavior in HTML. Respect a Figma-only choice and label any approximation.
- For HTML or Both, use [the viewer recipe](references/viewer.md). For Both, cover every approved option in both formats unless the user specified a subset. Keep the same option letters and shared scenario. Check representative screens and transitions against each other before handoff.

## Explore and verify

Test the riskiest assumption first with the smallest working example. Check whether the benefit is apparent during use before polishing the set. Let details evolve together as you learn. Keep an improvement that serves the same intent and mention meaningful discoveries at handoff. If an idea fails or a discovery changes the agreed strategy, scope or an option's premise, show only the affected change, explain why and wait before building the replacement. With questions waived, stay in scope and disclose substitutions.

Use isolated output, consistent review controls and enough real surrounding context to judge fit. A common review frame can hold different compositions. Keep production files untouched. Use representative synthetic data and label simulations. Align the starting scenario across options. For multiple sections, provide a shared section switch or matched views so reviewers can compare the same moment without hunting.

Test the shared scenario and difficult case in every option. Check keyboard use, narrow and wide layouts, actual fonts and images. Try interruption and recovery where relevant. **Check the rendered set twice.**

- **Fit.** Inspect each change beside the unchanged content and through the transition to the next state. Check type, spacing, voice, motion and controls. This fit check is always part of the proposed design, even if the user declines a separate review elsewhere. Fix seams inside the proposed area. If a good result depends on changing something protected, keep it intact and ask before widening scope.
- **Comparison.** Switch between each pair at the same point. Can someone see the intended difference, explain it in one sentence and judge it by the same criteria? For functional and hybrid work, repeat the purpose check on the working designs. Verify the promised benefit still holds at the next step and with reduced motion. Remove incidental changes and retest. For duplicate ideas, follow the replacement rule above. Verify the unexpected idea works without explanatory notes. Keep letters and names aligned with the agreed plan. Report anything unverified.

## Decide and hand off

Choose the idea with the greatest credible impact on the user's goal using the original criteria. Give no advantage for easier implementation or fewer coding hours unless the user explicitly sets a time, budget or effort constraint. Flag technical unknowns and distinguish them from effort. Fix or exclude broken candidates. Independently name a winner, strongest rival, decisive observation, cost and condition that would reverse the choice. Give the unexpected idea the same test as the others. Distinguish observations from predictions. For Figma, link directly to the comparison section and identify the prototype starts. For HTML, open the local comparison in the host’s built-in browser or preview pane when available. For a server, serve only the output from a dedicated folder on loopback. Otherwise provide the standalone HTML file. Lead with the requested links. Keep HTML verdicts folded. For blind review, withhold the pick from chat and Figma, including labels, layer names and ordering.

For another round preserve the prior files and frames and narrow around the chosen traits. Treat requested combinations as a fresh, unified design. Recheck the whole flow and its boundaries before recommending a hybrid. A preference alone selects a direction. When implementation is requested, translate it into the real components preserving the chosen design and using project engineering conventions, replace simulations, run project tests and compare the result to the chosen preview on both cases. Report deviations. Keep the preview until verification and offer to remove only generated temporary files unless cleanup was already requested.
