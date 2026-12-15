# Local comparison page

1. Give each round a fresh folder under the project's working area, such as work/reminders/r01. Keep the final page in the requested output directory. Resolve skill files relative to SKILL.md. Keep user files and the installed skill unchanged.
2. Write standalone UTF-8 A.html through E.html in that round. Use a common shell or generator for shared data and styles. Match product typography, spacing, real states and contextual surroundings. Make the differentiating interaction work, including reversal, dismissal and relevant empty/error states. Keep descriptions neutral and short. Avoid unrelated dead controls and artificial decoration.
3. Inline styles, scripts, SVGs and assets. Each preview runs in a sandboxed srcdoc iframe with scripts and local form events. Prevent default submission in submit handlers. The viewer blocks form navigation and network resources. Use in-memory state. Avoid relative URLs, modules needing a server, storage, remote requests, parent access, form navigation and native modal dialogs. For work needing actual app services use an isolated local harness instead and disclose its dependencies. Use synthetic fixtures unless the user requests otherwise.
4. Write brief.json using this structure. Substitute actual values after evaluating the prototypes. The options array maps to letters in order. Use 2–26 only if the requested count differs from five. For a single option use a standalone page.

```json
{
  "title": "Find a project",
  "task": "Find Atlas, then recover from a search with no matches.",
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

5. Replace `<skill-dir>` with the directory containing this skill’s SKILL.md, even when installed in the plugin cache. Run `python3 "<skill-dir>/scripts/build.py" "<round-dir>" "<output-dir>/projects-r01.html"`. It needs only Python 3 and refuses to overwrite. If Python 3 is unavailable, inline the JSON with each option’s html string directly into assets/viewer.html in place of the /*ROUND*/ token in a new output copy. Escape every less-than character in the payload as `\u003c` for safe embedding. Test standalone views before bundling and the final page after bundling. Iterate using fresh filenames in work before delivering the final version.
6. Verify no startup errors, primary task and difficult case in each frame, focus order, narrow and wide layouts, and state preservation across switches. Check two-up comparison, reset and collapsed verdict. At widths below 821px comparison stacks. Phone mode uses a 390 × 844 viewport. Number keys work outside frames and text inputs. For motion, pause offscreen playback if costly.
7. Link the single HTML file. Explain that Choose and Copy feedback let the user paste their decision into chat. State lasts until reload. Keep earlier pages available when refining. Carry over the selected traits, task and fixture so users can compare rounds.
