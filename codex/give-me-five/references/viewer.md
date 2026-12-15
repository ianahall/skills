# Local comparison page

1. Give each round a fresh folder under the project's working area, such as work/reminders/r01. Keep the final page in the requested output directory. Resolve skill files relative to SKILL.md. Keep user files and the installed skill unchanged.
2. Write standalone UTF-8 A.html through E.html in that round. Use a common shell or generator for shared data and styles. Represent real states and context. Vary typography, spacing and composition freely unless explicitly constrained. Make the differentiating interaction work, including reversal, dismissal and relevant empty/error states. Keep descriptions neutral and short. Avoid unrelated dead controls and artificial decoration.
3. Embed licensed project fonts as data URLs in @font-face and inline permitted images. Verify document.fonts and image decoding in the bundled frames. If rights or files are missing, report the fallback and its impact. Never silently substitute a typeface when comparing typography. Inline styles, scripts, SVGs and assets. Each preview runs in a sandboxed srcdoc iframe with scripts and local form events. Prevent default submission in submit handlers. The viewer blocks form navigation and network resources. Use in-memory state. Avoid relative URLs, modules needing a server, storage, remote requests, parent access, form navigation and native modal dialogs. For work needing actual app services use an isolated local harness instead and disclose its dependencies. Use synthetic fixtures unless the user requests otherwise.
4. Write brief.json using this structure. Substitute actual values after evaluating the prototypes. The options array maps to letters in order. Use 2–26 only if the requested count differs from five. For a single option use a standalone page.

```json
{
  "title": "Find a project",
  "task": "Find Atlas, then recover from a search with no matches.",
  "assumptions": ["The user remembers part of the project name."],
  "difficultCase": "Recover after entering a misspelled name.",
  "constraints": ["Use the existing type scale."],
  "criteria": ["Keyboard-only recovery", "Actions to open Atlas"],
  "options": [
    {"name":"Inline filter","description":"Narrow the existing list as you type."},
    {"name":"Command menu","description":"Search in a keyboard-driven overlay."},
    {"name":"Facets","description":"Narrow by owner and status."},
    {"name":"Project map","description":"Browse by workspace and folder."},
    {"name":"Activity trail","description":"Retrace recent edits."}
  ],
  "winner":"A", "rival":"B",
  "reason":"A keeps the surrounding list visible while filtering. B covers it.",
  "cost":"A leaves less room for detailed previews.",
  "reversal":"Choose B if cross-workspace keyboard access matters more."
}
```

5. Run `python3 "<skill-dir>/scripts/build.py" "<round-dir>" "<output-dir>/projects-r01.html"`. Use Python 3. Add `--replace` to rebuild a generated working viewer in place. Other files are protected. If Python is unavailable, substitute a serialized brief with each option’s html field in place of /*ROUND*/ in a new copy of assets/viewer.html. Escape literal less-than signs in the JSON as `\u003c`. Test standalone views before bundling and the final page after bundling. Use a new filename for each delivered round.
6. Verify no startup errors, primary task and difficult case in each frame, focus order, narrow and wide layouts, and state preservation across switches. Check two-up comparison, reset and collapsed verdict. At widths below 821px comparison stacks. Normal frames use remaining viewport height (340–1100px). Expand hides the header for tall designs. Phone mode fits available width up to 390px and remaining viewport height (340–844px). Expand in phone mode restores full 844px height. Scroll within previews for longer content. Number keys work outside frames and text inputs. For motion, pause offscreen playback if costly.
7. Link the single HTML file. Explain that Choose and Copy feedback let the user paste their decision into chat. State lasts until reload. Keep earlier pages available when refining. Carry over the selected traits, task and fixture so users can compare rounds.
