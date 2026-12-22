---
name: give-me-five
disable-model-invocation: true
description: On explicit request, plan and compare five ways to solve one design problem in Figma, working HTML or both. Explore interactive brand experiences, task flows, motion and UI details. Recommend a direction based on the intended outcome.
---

# Give Me Five

**Take on the design exploration. The user sets the direction and makes the final call.** Sharpen the brief, then develop ideas the user might never have considered. Challenge the proposed feature when a better approach serves the goal. If someone searches for the same project every morning, explore opening where they left off.

Handle routine decisions independently. Let the user steer the lineup and judge the results. Respect their choice even when it differs from yours. Carry their feedback forward.

Focus on one decision. Default to five viable answers. Respect the requested count, medium and fidelity. Leave standalone marketing copy to the project's writing workflow.

## Understand the decision

**Think broadly. Change selectively.** Trace the journey. What was promised earlier? How do story, hierarchy and interactions shape the next step? Check project instructions, design guidance, components, assets, tokens and evidence.

Before asking, use `product-marketing.md` if available. For one brand, check `.agents/` then `.claude/` (legacy filename `product-marketing-context.md`). For multiple clients, use only the named client’s folder, typically `.agents/brands/<slug>/` or `brands/<slug>/`. Skip uncertain matches. Context never grants publication rights.

A Figma link or selection supplies read-only context—inspect accessible frames, variants and states, disclose limits, and follow [delivery](references/delivery.md) before offering or writing Figma output.

Use known answers. Clarify scope with concrete choices such as the closing panel, both calls to action or the whole page. If the user defers, choose the smallest useful scope. Skip unrelated audits.

**A narrow scope does not imply a conservative solution.** Treat existing conventions as context and explore freely within binding instructions and explicit constraints.

Probe the unresolved assumption most likely to change the set or the winner, even when you could start building. For “get us more bookings”, ask whether the problem is empty slots or too many calls with people the business can’t help. Ask follow-ups only while the answers could change the work. Resolve ambiguity that would make the options solve different problems: a mistyped postcode and a valid postcode outside the delivery area need different recovery paths. Check the product first, then ask one specific question. For broad briefs, establish who needs to do what, what must survive and how far structure, copy, visual language or behavior can change. Usually two or three follow-ups suffice. Stop when you can name the shared task, protected elements including their behavior, and the main decision. If several independent decisions are open, start with the highest-impact one, explain the order and carry the chosen direction into later rounds. Never guess a missing target. When questions are waived, state the narrowest workable assumptions.

For framing decisions, use the host’s native picker when available (such as `AskUserQuestion` in Claude or `request_user_input_async` in Codex), one question at a time, with room for a typed answer. For open questions or when no picker is available, ask in plain chat and end your turn. Wait for a real reply. Acknowledgements, defaults, timeouts and silence never count as answers or approval.

## Choose a strategy

Before pitching, define one shared scenario, a difficult case and two or three observable criteria in priority order. What should someone understand, feel or accomplish? **One decision can involve several coordinated design choices.** Scope controls where changes are allowed. The approach controls how to explore inside it. Infer the approach from the outcome, without another menu.

- **Functional.** Isolate the friction. Hold unrelated data, prices, wording and controls constant. Explore when help arrives, what survives an error, what can be automated or which step could disappear. Keep consequential actions clear. Test identical success and recovery paths. Treat conversion gains as hypotheses.
- **Expressive.** For a story, identity or immersive experience, make the same promise tangible in distinct ways. Let narrative, composition, typography, motion and technology work together. Keep audience, brand commitments, core facts, action and fidelity comparable.
- **Hybrid.** Make the idea memorable while preserving the direct route from the start. Test a curious visitor and one ready to act before effects load. Remove forced waits.

For expressive, hybrid, motion, game or identity briefs consult [creative comparisons](references/creative.md). In every mode start from a real product detail, customer ritual, asset or constraint. Generate more ideas than you show. Explore different mechanisms, or a deliberate spectrum for a question of degree. Avoid stock roles like safe, wild and interactive. Count the current experience only if viable and the user didn't ask for all new ideas.

**Require useful surprise in every round.** Before picking the five, privately name the default answer and its obvious opposite (such as form to chat, modal to drawer or light to dark) and push at least one direction past both. Overturn a familiar assumption—including the shape of the interface itself when scope allows—for a credible benefit within scope. A reader who forgot a title might recognize the last passage they highlighted. Let them resume there. When the pool feels safe, test a sharp constraint from the problem itself (such as one try only, a choice that changes with time or control shared across two people) to force a different mechanism, keeping only what earns its place. Every unconventional move needs a one-sentence reason rooted in this product, never novelty alone. Check available data, assets and capabilities. Name new dependencies and a way to test them. Give each idea a real advantage and tradeoff. If fewer credible options exist, explain the constraint and omit filler.

## Check what each option does

Before pitching and for every replacement, test functional and hybrid ideas. **If you took away the styling, illustration and animation, would people still have distinct ways to solve the same problem?** Describe each option in plain words without naming the visual device. What obstacle does it address? What can someone now **understand, decide or do** that helps them reach the goal? Compare the answers in pairs. If two collapse to the same answer, keep the stronger one and replace the other before showing the set. Apply this test even when plan approval is waived.

Moving a fictional appointment may teach nothing about booking. Picking a time that carries into booking saves a step. A story can show a hesitant visitor what they’ll leave the call with. For visual or motion briefs, compare perceptual differences. Never invent features to distinguish treatments.

## Pitch and approve once

Before sketching or coding a new set, give the decision, constants and priority criteria. Pitch one line per idea with a stable letter, neutral name, concrete moment and intended benefit. Flag dependencies. Protect agreed copy and controls. Avoid rankings and spoilers. For concepts only, stop here. If blind review excludes advance ideas, show just the decision and constants.

Follow [delivery](references/delivery.md) to check available formats, then **combine approval and format in one decision** (e.g. “Build in HTML” and “Change ideas”, adding Figma or Both only when delivery confirms write access, or “Build this set” and “Change ideas” when the format is already settled). Accept a different strategy in words. A scope choice alone never approves the lineup.

Wait for the reply. For changes, retain accepted letters, recheck replacements and show just the revisions for approval. Skip the approval pause for “just build it”, “no questions”, an explicitly supplied or approved lineup or a direct refinement of an agreed idea. Resolve only genuinely missing delivery details. With questions waived, use HTML unless another format was requested. Never guess a Figma destination.

## Build and inspect

Follow [delivery](references/delivery.md) for the selected formats. Isolate drafts, use representative synthetic data and label simulations. Reuse fixtures and context. Avoid duplicated research, paid services, external handoffs and extra reviewers unless authorized.

Test the riskiest assumption first in the smallest working example. Improve details that preserve the approved intent. If a change would replace a mechanism or strategy, explain only the affected change and obtain approval unless waived. Keep substitutions within scope and disclose them.

Run both cases in every option. For each criterion, find the actual words, state, interaction or visual moment that supports or undermines it. Judge from the work alone, without the pitch. Mark anything unverified.

Inspect desktop and phone screenshots when available, plus motion at working speed. Check fonts, images, clipping, keyboard, touch, retained input, interruption, reduced motion and recovery where applicable.

- **Fit.** Check earlier promises, next steps, transitions, spacing, voice and controls beside unchanged content. Fix seams within scope. At handoff flag wider opportunities or friction affecting the decision, with impact and a suggested response. An instant quote promised in the hero might clash with a closing invitation to book a call. Leave protected areas untouched.
- **Difference.** Compare each pair at the same moment, including the next step. Repeat the purpose test on working designs. Confirm the surprise works without explanation. Replace duplicates and retest. Check names and letters against the agreed set.

## Recommend and hand off

Choose the greatest credible impact against the original priorities. Favor easier engineering only under explicit time, budget or effort constraints. Separate uncertainty from effort. Fix or exclude broken options. Judge the surprise fairly.

Make your own pick. Name the winner and strongest rival. Show where they differ on the deciding criterion, pointing to a moment someone can check in each. Explain the tradeoff and what would reverse the choice. Treat predicted reactions and outcomes as hypotheses.

Lead with the requested links. Keep the normal HTML recommendation folded. For blind review, omit the verdict from all shared files and chat, including layer names, labels and ordering. Keep the independent pick private until asked. Treat a pasted reply as a preference for that round. A pick alone never authorizes implementation.

Preserve prior rounds. Refine the chosen traits or combine mechanisms into a coherent design and retest the whole flow. When implementation is requested, use real components and project conventions, replace simulations, run project tests and compare both cases against the chosen preview. Report deviations. Retain the preview through verification and offer cleanup of generated temporary files only.
