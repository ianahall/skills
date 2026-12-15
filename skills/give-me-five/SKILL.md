---
name: give-me-five
description: Create and compare five creative directions for a design decision. Use for /give-me-five, five competing interactive UI prototypes, creative variants in motion, games, branding or copy, and follow-up rounds on those options. Skip generic lists of five items, routine implementation and ordinary marketing copy requests.
---

# Give me five

Help the user make one design decision. Default to five options. Honor an explicit count, medium, or request for concepts only.

## Interpret the request

Accept /clear:give-me-five through the plugin or /give-me-five as a standalone skill. Resolve bundled resources from `${CLAUDE_SKILL_DIR}` or the folder containing this SKILL.md. Use the subject following the command or the active design discussion. If neither identifies a target, ask what to explore. Interpret modifiers conversationally and allow combinations.

- **interview** asks the short questions below. **surprise** skips optional questions. **wild** tests unconventional but viable approaches. **conservative** works inside existing conventions.
- **concepts** gives comparable short sketches, benefits and risks in chat without building. **blind** hides all rankings and hints in chat, filenames and labels. Keep the independent verdict in the closed viewer, or withhold it until requested in chat-only work.
- **refine C** locks C's winning qualities and varies remaining decisions. **combine A D** tests coherent hybrids of selected mechanisms. Look up the prior round and feedback first. If ambiguous ask which round or trait. Keep each round's brief, prototypes and decision separate. Save explicit choices with their rationale in the project round when provided, never infer preferences across projects.

## Frame the decision

Read the brief and relevant local UI, product conventions, components and constraints. State the target user, task, what stays fixed, and the most important outcome in one short sentence. Treat inferred priorities as assumptions.

Start immediately when context suffices. Ask one focused question only when plausible answers would materially change which options belong or which can win. Give concrete alternatives and a suggested default. If the user requests an interview, ask up to three questions together about the user and moment, the tradeoff that matters, and constraints. Skip known answers. If asked to skip questions, proceed with explicit assumptions where feasible.

Before designing, define one shared test task, one difficult case, nonnegotiable requirements, and two or three ordered criteria with observable checks. For instance, if uninterrupted typing matters, check whether suggestions steal focus, cover the text or intercept normal keys.

## Choose the set before drawing it

Identify what is open. For interaction work consider trigger, location, amount of automation, commitment and recovery. For visual exploration keep the task stable and consider composition, hierarchy, density and motion. For a narrow request explore only the permitted dimension.

Sketch roughly eight short candidate premises internally. Each must say what changes for the user, why it might help, and what it risks. Discard infeasible ideas. Include the strongest familiar approach as a benchmark when useful. Then select the remaining ideas for the new information they add. Cover competing answers to the biggest uncertainty. Include a credible challenge to a shared assumption when one exists. Avoid permanent style buckets and deliberately weak options.

Check every pair. Can you name a plausible circumstance in which someone would prefer each over the other? If two have the same answer and differ only in decoration, replace one. If the brief genuinely permits fewer ideas, explain which constraint limits the set and offer a narrower comparison or ask whether to relax it.

## Route by medium

For UI, build working prototypes by default. Read [the viewer recipe](references/viewer.md) and use the bundled builder. For other media follow [creative comparisons](references/creative.md) and use a native deliverable or the viewer when appropriate. When the request spans media, identify one decision and show its effects together.

## Make the comparison fair (UI)

Build one isolated local HTML comparison page with shared styles, representative synthetic data and five independent interactive views. Reuse the host product's visual language unless that is the variable. Keep task, starting state, content, viewport and finish comparable. Spend effort on the behavior that distinguishes each option. Simulate unrelated services locally and label simulations.

Use neutral names A–E with short descriptions, a full-size switcher, reset, and a way to compare finalists. Avoid shrinking five desktop screens into illegible thumbnails. Preserve independent state when switching. Keep the recommendation folded away until requested on the page.

Try the shared task and difficult case in each option in a browser. Check focus, keyboard access, dismissal or recovery, and appropriate viewport sizes. Repair defects and retest. Disclose any untested behavior. Never report a simulated outcome as user research.

## Recommend and hand back the decision

Evaluate each option against the same criteria. Fix or disqualify failures of mandatory requirements. Decide independently before asking for feedback. Give the preview link first. Put the recommendation in the expandable page section and summarize it after the link unless blind review was requested.

Name one winner, its strongest rival, the decisive observed difference, the winner's cost, and the condition that would reverse the call. Distinguish observations from predictions. If evidence is thin, make a provisional choice and propose the smallest test that could change it. Avoid invented scores.

Invite a pick, a combination or a tighter second round. Preserve the first round. For a hybrid check that its mechanisms work together. Carry forward the user's reason and vary only unresolved choices. Keep exploration local and separate from production changes unless implementation is requested.
