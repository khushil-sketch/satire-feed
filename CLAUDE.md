# build#1 — Satire Feed

Project docs live in `docs/`:
- `docs/REFERENCE.md` — **what's true now**, as one-liners: the decisions, plus how each script works (e.g. "Phase D: How the insert script works"). It gives the overall picture. Organised by topic (§1–9: project, architecture, content policy, sources, pipeline, database, feed ordering, backend, frontend), plus status and TODO (§10).
- `docs/NOTES.md` — **the in-depth version of REFERENCE**: the reasoning behind every decision, rejected options, examples, and what happened while building each part. Sections §1–9 mirror REFERENCE's. Also holds project history, future ideas and the timeline.
- `docs/LEARNING.md` — **what the project has taught**, in two parts (merged 2026-12-15 from CONCEPTS.md and LESSONS.md):
  - **Concepts (§1–5):** general programming ideas (Python tooling, the web, JavaScript, React), each explained **once**, with the user's mix-ups as short bullets.
  - **Lessons (§6–11):** mistakes and lessons, in depth, in a fixed entry format, grouped by area.
  - **Glossary** (at the end): the **one glossary for all the docs** (moved from NOTES.md 2026-12-15).

Read `docs/REFERENCE.md` (status section first) at the start of a session to pick up where we left off. Chat history can be deleted; these files are the memory.

## Updating the docs (agreed 2026-11-18 — always follow this)

**When:** in the same turn a decision is made or changed. Not at the end of the session, and not only when asked. Then tell the user in one line which files were updated.

**What counts as a decision:** any choice about the design, tools, data, sources, schema, process or scope. This includes the user overruling a suggestion (e.g. `title` nullable) and choices between options (e.g. filter-first vs per-row errors).

**Every decision goes in two places:**
1. **REFERENCE.md** — the decision as one or two bullets under its topic. Plain, well-written English, one idea per bullet, no jumbled multi-idea sentences. Then the "Full context → NOTES §x" link at the end of the section.
2. **NOTES.md** — under the matching section: why it was chosen, the options considered and why they were rejected, examples, and anything explained in chat that someone would need to understand it later. If it took a chat explanation to make sense, that explanation belongs here.

**Explanations are recorded too, even when no decision was made (added 2026-11-26, changed 2026-12-15).** Whenever the user asks a question and the answer would help them later, record it in the **same turn**. Where it goes depends on what it's about:
- **A general programming idea** (a language feature, a library concept, how the browser or React works, a tool): add it to the concepts part of **LEARNING.md** (§1–5), under that concept's existing section, or a new section if there's none yet. **Never explain a concept a second time:** extend the existing section instead. The user's misunderstanding goes in that section's "Mix-ups" list as one bullet: the mix-up → the correction. For example: "`setPosts = data.posts` → `=` replaces the setter; call it instead."
- **Something specific to this project** (why our code is written a certain way, a decision, what an experiment showed): add it to **NOTES.md** under the matching phase section, in a "questions that came up" list, and link to LEARNING.md for the general idea rather than re-explaining it. Experiments in a tree of paths are logged as one table row each: the path, what happened, and why (with a LEARNING.md link).
- Include any misunderstanding the user had and what corrected it. For example: "Is the savepoint marker the previous insert? No, it's the moment just before this insert."
- If it changes how a step works, also add a one-line bullet to REFERENCE.
- Don't wait to be asked, and don't batch these up until the end of the session.
- Skip only throwaway questions, like how to run a command once.

**Every script or phase gets its own heading, in both files (added 2026-11-28).** When work starts on a new script or phase (e.g. `reshuffle.py`), create a dedicated section for it straight away. In REFERENCE, use `### <Name> (status)` with sub-headings for "The algorithm/design" and "How the script works". In NOTES, use `### <Name> — <topic>` sections. Place them after the previous phase's sections, so the files read in the order the work happened. Don't add bullets for a new script to an older, general section (e.g. "Feed ordering"); leave a one-line pointer there instead. This was missed twice: the Phase D notes on 2026-11-18, and the reshuffle notes on 2026-11-28.

**When a decision changes:** update REFERENCE to the new decision. In NOTES, keep the old reasoning and add what changed and why. If the old decision was a mistake, it also goes through the lessons process below.

**Status and TODO** in REFERENCE are updated whenever a step is finished or a new task appears.

## Writing style for all docs
- Plain, well-written English. One idea per bullet.
- Explain each technical term the first time it appears in **each** file, and add it to the glossary at the end of LEARNING.md (the only glossary; keep it alphabetical and free of duplicates).
- **No duplicate information (added 2026-12-15).** Before adding something, check whether it's already written somewhere in the docs. If it is, extend it or link to it instead of writing it again.
- Use a concrete example wherever a rule is abstract.
- REFERENCE is short because it holds one line per decision, not because the sentences are compressed.
- **Contents and back-links (added 2026-11-28):** each docs file has a `## Contents` list that includes every heading and subheading (`##`, `###`, `####`), nested by level. Every heading has a `[↑ Back to contents](#contents)` line directly under it. Whenever a heading is added, renamed or moved, update the Contents list in the same turn. Links use GitHub-style anchors: lowercase, punctuation removed, spaces become `-`. Example: "Phase E — results" becomes `#phase-e--results`.

## Lessons capture process (agreed 2026-11-15 — always follow this)

During every session, watch for mistakes that meet **at least one** of these criteria:
1. **Misleading error** — the message pointed away from the real cause.
2. **Will recur** — comes from a tool or habit that will keep being used.
3. **Changed a decision** — we built/planned X and evidence showed Y.
4. **Teaches a concept** that will come up again.
5. **Took long to debug** — several follow-up questions to understand it, or multiple attempted fixes that failed before the right one.

Skip: one-off slips the error message already explained (typos, unsaved files, clicking the wrong button).

When something qualifies: **tell the user in one line** ("this is worth a LEARNING lessons entry: <title>") and **wait for yes/no**. Only on yes, add it to the lessons part of `docs/LEARNING.md` (§7–11) in its entry format, under the right area, and add it to that part's Index table. Mark ★ for the sneaky or costly ones. Add any new concept to the glossary at the end of `docs/LEARNING.md`, and explain it in the concepts part of `docs/LEARNING.md` if it's a general programming idea.

## Rabbit-hole alerts (agreed 2026-12-15 — always follow this)

The user wants to learn foundations, but not to sink time into detail that won't pay off. Watch for the moment a line of questions stops paying for itself, and **say so in one line**, then let the user decide whether to keep going.

**Signs of a rabbit hole:**
- The questions have moved from an idea that transfers (callbacks, closures, race conditions, SQL, transactions) to the internals of one tool or mode (e.g. the exact order StrictMode fakes a removal).
- Several rounds on the same small piece, where the code already works and the user already has the gist.
- The current step is blocked on understanding something that isn't needed to finish it.
- The time spent is out of proportion to the piece (e.g. a day on a 4-line fix).

**How to alert:** one line, before answering, in this shape: "⚠️ Rabbit hole check: <what we're deep in>. Worth knowing: <the transferable part, if any>. Safe to skip: <the detail>. Want to keep going or move on?" Then answer normally if they say keep going.
- Flag it early, not after the fact. The 2026-12-15 example: the step-by-step StrictMode cleanup timing went about a day deeper than needed. The transferable part (ignore late results / race conditions) was clear well before that.
- Don't nag: alert once per rabbit hole. If the user chooses to keep going, don't raise it again for the same topic.
- Never use it to discourage a foundational topic the user is learning on purpose (CSC343, the Applied ML plan, callbacks, closures).

## Rules
- Never read, open or parse `.env` in any way. If it might be the problem, tell the user what to check.
