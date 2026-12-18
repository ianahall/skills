---
name: clear-copy
description: Ask one native multiple-choice question and wait before offering any copy or advice. Collaboratively plan, draft, rewrite or review marketing and outreach copy for a specific reader and outcome. Use for landing pages, marketing CTAs, case studies, proposals, sales emails, LinkedIn posts and marketing copy in Figma. Supports chat, editable Figma and local HTML reviews. Exclude UI microcopy, technical documentation and long-form editorial.
---

# Clear Copy

## Ask first, every time

**For every new copy task, ask one question in the native multiple-choice selector. Stop and wait for the writer’s answer.** No critique, recommendations, sample copy, or proposed directions yet. This applies even to one line, a complete brief, and “copy only”. Skip this conversation only when the writer explicitly asks to skip questions.

1. **Read first.** Check the supplied material and relevant project guidance. Pick the most important thing only the writer can tell you. For a rewrite, start with what feels off or what readers should take away. Skip facts already supplied.
2. **Use the selector for every question.** In Codex use `request_user_input_async` with `options` or the available native equivalent. In Claude use `AskUserQuestion`. Include one question, two to four neutral choices, and room for a typed answer. Ask about the writer’s intent or experience. Never turn the options into pitches. Use plain chat only if requested or no selector is available.
3. **Wait.** Keep just one question open. A tool acknowledgement, preselection, timeout, or unrelated reply leaves it unanswered. Do not repeat it in chat or continue to a draft.
4. **Listen.** Use each answer to decide what to ask next. If the writer gives an abstraction, ask about a real example. If the direction is unclear, briefly reflect what you heard and check it in the selector. Agreement applies only to the point the writer clearly endorsed.
5. **Write once you understand.** Can you explain what the writer wants readers to understand and which facts support it? If so, use the relevant section below. Continue revisions within that conversation. If the writer says you missed the point, return to questions before offering another version.

The writer has the final say. Recommending copy never authorizes publication.

## Start with what they brought

Honor the requested form and scope. One headline means one headline. “Email only” means exactly that. A point edit changes only what was requested. For work outside this skill, follow the actual request without a marketing interview.

- **Brief** when the writer is figuring out the message. Build from concrete facts and real incidents.
- **Draft** when the job is to write or rewrite. Where a voice is already present, keep the writer's angle, vocabulary, rhythm and humour. Preserve a good pun.
- **Review** when asked to assess existing work. Keep strong passages intact. Don't rewrite the whole piece unless asked.

Read relevant material first. Use this project's instructions, brand and voice guidance, positioning, and copy-facts.md in the root or docs/ if present. Check design rules and component limits when relevant. Never carry facts or client vocabulary across projects. If the team wants reusable facts, offer the [facts template](references/facts-template.md) once when commentary is welcome.

A Figma link or selection supplies context. Keep sources read-only. Inspect the relevant frames, text layers in order, variants and rendered layout when available. Check differences before treating variants as duplicates. Disclose partial access. A linked file alone implies neither project access nor permission to edit.

## Truth survives the edit

Before handing over any line, check what a reader could conclude. For the main claim ask **Can they picture it? Could they check it? Could a competitor say exactly the same thing?** Look for a specific detail that earns the difference.

- Preserve every qualifier that changes meaning. A pilot has limits. Usage alone cannot establish time saved. Sequence cannot establish causation. A plan carries a different commitment from a promise.
- Never invent a number, name, quote, reason or result. Keep approved quotations verbatim. Withhold confidential and unapproved material from all outputs, alternatives and notes. Use client names and prices only when cleared for that audience.
- When the proof falls short, supply the strongest supported wording. When commentary is welcome, say precisely what would support a stronger claim. For example, three teams using a checklist supports adoption. To claim shorter handovers, ask for comparable before-and-after timings and the period measured.
- Where sources conflict, surface the discrepancy if permitted and ask which is right. Never decide by position or layout. Continue unaffected work. If questions are waived, omit the disputed assertion or give conditional alternatives when appropriate. Reserve visible proof placeholders for unfinished working drafts.

## Brief

Read [messaging](references/messaging.md) for positioning and format guidance. Establish how the reader arrives, what they already believe, and what they should do next. Use the brief for this piece over general preferences.

Stop when you can deliver a one-page brief covering purpose, reader, starting point, alternatives including doing nothing, promise, proof, next step, what stays private and content in priority order. Identify the weakest point and recommend how to resolve it. If several aims compete, recommend one priority and explain what would change with another.

## Draft

Use [writing principles](references/principles.md) and the relevant guidance in [messaging](references/messaging.md). Match advice to the product, buyer and occasion. A consumer buying a single item faces a different decision from a team commissioning a year of services.

Once the conversation has established the direction, lead with one complete draft in the requested form. Arrange it in the reader's order. For exploratory requests offer two or three genuinely different angles with a preference. When planning a layout, give practical word budgets. Keep qualifications where they affect understanding or commitment.

Read the finished piece as its intended audience. Can they tell what is offered and how to take the next step? Cut repetition and generic phrasing. Keep definitions, examples and deliberate changes of pace. **Revert edits that merely sound different.** Each change should improve accuracy, clarity, relevance, fit or voice.

## Review

Compare the intended outcome with the actual reader, promise, evidence and ask suggested by the work. After the conversation, lead with the most consequential finding. Distinguish observable errors, editorial judgments, missing evidence and publication permissions. A missing citation alone doesn't prove a claim false.

Work down this list and stop when a larger decision would invalidate later edits.

1. **Fit.** Does this serve that reader at that moment?
2. **Message.** Is there one defensible promise, relevant proof and a proportionate ask?
3. **Order.** Do the reader's questions determine what comes first?
4. **Clarity.** Can they picture the claim and understand the language?
5. **Cuts.** What can go without losing meaning or character?

Consult [messaging](references/messaging.md) for fit and message and [writing principles](references/principles.md) for the rest. Give the few changes that matter with a usable replacement and reason. Say when the original works. If a reader test could settle a real uncertainty, suggest one neutral question to someone unfamiliar with the brief, such as “What happens after you click?” One good reading proves little.

## Deliver

Keep short edits, briefs and ordinary writing in chat unless another medium was requested. Honor “copy only”, “chat only” and explicit format choices. For visual work, page drafts and substantial multi-passage reviews, follow [delivery](references/delivery.md). Check for connected Figma writing tools before offering editable output. Give the requested work and links first. Keep unsolicited notes out of copy-only responses.
