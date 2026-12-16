# Local comparison page

1. Give each round a fresh folder under the project's working area, such as work/reminders/r01. Keep the final page in the requested output directory. Resolve skill files relative to SKILL.md. Keep user files and the installed skill unchanged.
2. Write standalone UTF-8 A.html through E.html in that round. Use a common shell or generator for shared data and styles. Represent real states and context. Use the same surrounding design and starting view. Change only the agreed variable and details it requires. Make the differentiating interaction work, including reversal, dismissal and relevant empty/error states. Keep descriptions neutral and short. Avoid unrelated dead controls and artificial decoration.
3. Embed licensed project fonts as data URLs in @font-face and inline permitted images. Verify document.fonts and image decoding in the bundled frames. If rights or files are missing, report the fallback and its impact. Never silently substitute a typeface when comparing typography. Inline styles, scripts, SVGs and assets. Each preview runs in a sandboxed srcdoc iframe with scripts and local form events. Prevent default submission in submit handlers. The viewer blocks form navigation and network resources. Use in-memory state. Avoid relative URLs, modules needing a server, storage, remote requests, parent access, form navigation and native modal dialogs. For work needing actual app services use an isolated local harness instead and disclose its dependencies. Use synthetic fixtures unless the user requests otherwise.
4. Write brief.json using this structure. Use the decision question as title, a shared action as task and a short visible summary of constants as fixed. Give options parallel names of one to three words. Use each description for the observable difference. Keep rankings out of these fields. Substitute actual values after evaluating the prototypes. The options array maps to letters in order. Use 2–26 only if the requested count differs from five. For a single option use a standalone page.

```json
{
  "title": "How should people narrow a long project list?",
  "fixed": "Same projects, list layout and starting order.",
  "task": "Find Atlas in a list of 200 projects.",
  "assumptions": ["The same project details are available to each participant."],
  "difficultCase": "Find Atlas even if you remember the name incorrectly.",
  "constraints": ["Use the existing type scale."],
  "criteria": ["Recovery with an incorrect name", "Actions to open Atlas"],
  "options": [
    {"name":"By name","description":"Type part of the project name."},
    {"name":"By owner","description":"Select the person who owns the project."},
    {"name":"By team","description":"Select the team responsible for the project."},
    {"name":"By activity","description":"Select when the project was last edited."},
    {"name":"By client","description":"Select the client the project belongs to."}
  ],
  "winner":"B", "rival":"A",
  "reason":"B brings up Atlas even when the remembered spelling is wrong. A requires correcting the typo.",
  "cost":"B takes an extra step when one person owns many projects.",
  "reversal":"Choose A if people usually know the name but rarely know the owner."
}
```

5. Run `python3 "<skill-dir>/scripts/build.py" "<round-dir>" "<output-dir>/projects-r01.html"`. Use Python 3. Add `--replace` to rebuild a generated working viewer in place. Other files are protected. If Python is unavailable, substitute a serialized brief with each option’s html field in place of /*ROUND*/ in a new copy of assets/viewer.html. Escape literal less-than signs in the JSON as `\u003c`. Test standalone views before bundling and the final page after bundling. Use a new filename for each delivered round.
6. Verify no startup errors, primary task and difficult case in each frame, focus order, narrow and wide layouts, and state preservation across switches. Check two-up comparison, reset and collapsed verdict. At widths below 821px comparison stacks. Normal frames use remaining viewport height (340–1100px). Expand hides the header for tall designs. Phone mode fits available width up to 390px and remaining viewport height (340–844px). Expand in phone mode restores full 844px height. Scroll within previews for longer content. Number keys work outside frames and text inputs. For motion, pause offscreen playback if costly.
7. Link the single HTML file. Explain that Choose and Copy feedback let the user paste their decision into chat. State lasts until reload. Keep earlier pages available when refining. Carry over the selected traits, task and fixture so users can compare rounds.
