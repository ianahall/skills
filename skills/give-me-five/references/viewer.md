# Local comparison page

1. Give each round a fresh folder in a private location outside client repositories. If a repository is necessary, first confirm that scratch files are ignored and untracked. Keep the requested final page separate from private inputs. Never publish files automatically. Resolve skill files relative to SKILL.md. Keep user files and the installed skill unchanged.
2. Write standalone UTF-8 A.html through E.html in that round. Use a common shell or generator for shared data and styles. Represent real states and context. Keep protected surroundings and the starting scenario fixed. In a focused test, vary only the agreed detail and what it requires. In an expressive round, let each concept coordinate its own composition and motion. For hybrid work, test the direct route before effects load. For motion, include equivalent replay and reduced-motion behavior in each option. Make the differentiating interaction work, including reversal, dismissal and relevant empty/error states. Keep descriptions neutral and short. Avoid unrelated dead controls and artificial decoration.
3. Embed licensed project fonts as data URLs in @font-face and inline permitted images. Verify document.fonts and image decoding in the bundled frames. If rights or files are missing, report the fallback and its impact. Never silently substitute a typeface when comparing typography. Inline styles, scripts, SVGs and assets. Each preview runs in a sandboxed srcdoc iframe with scripts and local form events. Prevent default submission in submit handlers. The viewer blocks form navigation and network resources. Use in-memory state. Avoid relative URLs, modules needing a server, storage, remote requests, parent access, form navigation and native modal dialogs. For work needing actual app services use an isolated local harness instead and disclose its dependencies. Use synthetic fixtures unless the user requests otherwise.
4. Write brief.json using this structure. Use the decision question as title, a shared action as task and a short visible summary of constants as fixed. Give options parallel names of one to three words. Use each description for the observable difference. Keep rankings out of these fields. Substitute actual values after evaluating the prototypes. The options array maps to letters in order. Prefer two or three criteria. The builder accepts one to five or an omitted list. Use a short, unique roundId (letters, numbers, periods, underscores or hyphens). If omitted the builder derives one from the exported data. Use 2–26 options for a comparison. For a single option use a standalone page.

```json
{
  "roundId": "reading-r01",
  "title": "What helps a reader recognize a book they left unfinished?",
  "fixed": "Same library, card size and Resume action.",
  "task": "Reopen the book you were reading on the train.",
  "assumptions": ["The reader recognizes details of the book."],
  "difficultCase": "Two books in the same series, neither with highlights.",
  "constraints": ["Keep the existing library grid."],
  "criteria": ["Open the intended book first", "Recover when a cue is missing"],
  "options": [
    {"name":"Cover","description":"Show the cover at the largest size the card allows."},
    {"name":"Chapter","description":"Show the current chapter title and number."},
    {"name":"Last passage","description":"Show the opening lines of the last page read."},
    {"name":"Highlight","description":"Show a recent highlight, falling back to the chapter heading."},
    {"name":"Reading history","description":"Show when and for how long the reader last opened the book."}
  ],
  "winner":"C", "rival":"D",
  "reason":"C shows distinct text for both books. D falls back to the same chapter heading in both.",
  "cost":"C makes readers scan a few lines to recognize the scene.",
  "reversal":"Choose D if most returning readers have saved a memorable highlight."
}
```

5. Run `python3 "<skill-dir>/scripts/build.py" "<round-dir>" "<output-dir>/projects-r01.html"`. Use Python 3. For a blind file set `"blind": true` in brief.json or pass `--blind`. Omit winner, rival, reason, cost and reversal. The builder discards them even if supplied. Otherwise all five fields are required and appear in a folded recommendation. Add `--replace` to rebuild a generated working viewer in place. Other files are protected. If Python is unavailable, prepare a standalone comparison from explicitly cleared fields and prototypes only. Never paste raw working JSON into HTML. If you cannot safely build the file, state the limitation and offer a chat comparison. Test standalone views before bundling and the final page after bundling. Use a new filename for each delivered round.
6. Inspect real screenshots at wide and phone widths when possible. Confirm short tab names display without fixed. Verify no startup errors, primary task and difficult case in each frame, focus order, narrow and wide layouts, and state preservation across switches. Check two-up comparison, reset, round-tagged feedback and a collapsed verdict in normal mode. For blind exports verify that the HTML source and interface exclude the answer. At widths below 821px comparison stacks. Normal frames use remaining viewport height (340–1100px). Expand hides the header for tall designs. Phone mode fits available width up to 390px and remaining viewport height (340–844px). Expand in phone mode restores full 844px height. Scroll within previews for longer content. Number keys work outside frames and text inputs. For motion, pause offscreen playback if costly.
7. Review the complete export before sharing. The builder selects documented fields, but the entire contents of each option HTML file are embedded, including comments, inline data and assets. Inspect those inputs and the generated source. Exclude credentials, internal notes, hidden client details and assets not cleared for distribution. Keep private material outside the delivery folder.
8. Link the single HTML file. Explain the handoff briefly. Choose a design, preview the reply, add an optional note and use **Copy reply**. Paste it into the original chat and send. Nothing is sent automatically. Check that the preview and copied text agree, that notes stay with each design until reload and that manual copying works when clipboard access fails. Keep earlier pages available when refining. Carry over the selected traits, task and fixture so users can compare rounds.
