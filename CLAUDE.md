# build#1 — Satire Feed

Project docs live in `docs/`:
- `docs/REFERENCE.md` — **what's true now**, as one-liners: the decisions, plus how each script works (e.g. "Phase D: How the insert script works"). It gives the overall picture. Organised by topic (§1–6), plus status and TODO.
- `docs/NOTES.md` — **the in-depth version of REFERENCE**: the reasoning behind every decision, rejected options, examples, and the user's questions and answers. Sections §1–6 mirror REFERENCE's. Also holds project history, future ideas and the glossary.
- `docs/LESSONS.md` — mistakes and lessons, in depth.

Read `docs/REFERENCE.md` (status section first) at the start of a session to pick up where we left off. Chat history can be deleted; these files are the memory.

## Updating the docs (agreed 2026-11-18 — always follow this)

**When:** in the same turn a decision is made or changed. Not at the end of the session, and not only when asked. Then tell the user in one line which files were updated.

**What counts as a decision:** any choice about the design, tools, data, sources, schema, process or scope. This includes the user overruling a suggestion (e.g. `title` nullable) and choices between options (e.g. filter-first vs per-row errors).

**Every decision goes in two places:**
1. **REFERENCE.md** — the decision as one or two bullets under its topic. Plain, well-written English, one idea per bullet, no jumbled multi-idea sentences. Then the "Full context → NOTES §x" link at the end of the section.
2. **NOTES.md** — under the matching section: why it was chosen, the options considered and why they were rejected, examples, and anything explained in chat that someone would need to understand it later. If it took a chat explanation to make sense, that explanation belongs here.

**Explanations go in NOTES too, even when no decision was made (added 2026-11-26).** Whenever the user asks a question about how something in the project works (a concept, a line of code, a library, an error) and the answer would help them later, add it to NOTES.md in the **same turn**:
- Put it under the matching section, in a "questions that came up" list, written as the user's question followed by the answer (e.g. NOTES §6 "Phase D — questions that came up while writing it").
- Include any misunderstanding the user had and what corrected it. For example: "Is the savepoint marker the previous insert? No, it's the moment just before this insert."
- If it changes how a step works, also add a one-line bullet to REFERENCE.
- Don't wait to be asked, and don't batch these up until the end of the session.
- Skip only throwaway questions, like how to run a command once.

**Every script or phase gets its own heading, in both files (added 2026-11-28).** When work starts on a new script or phase (e.g. `reshuffle.py`), create a dedicated section for it straight away. In REFERENCE, use `### <Name> (status)` with sub-headings for "The algorithm/design" and "How the script works". In NOTES, use `### <Name> — <topic>` sections. Place them after the previous phase's sections, so the files read in the order the work happened. Don't add bullets for a new script to an older, general section (e.g. "Feed ordering"); leave a one-line pointer there instead. This was missed twice: the Phase D notes on 2026-11-18, and the reshuffle notes on 2026-11-28.

**When a decision changes:** update REFERENCE to the new decision. In NOTES, keep the old reasoning and add what changed and why. If the old decision was a mistake, it also goes through the lessons process below.

**Status and TODO** in REFERENCE are updated whenever a step is finished or a new task appears.

## Writing style for all docs
- Plain, well-written English. One idea per bullet.
- Explain each technical term the first time it appears in **each** file, and add it to the glossary in NOTES.md.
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

When something qualifies: **tell the user in one line** ("this is worth a LESSONS entry: <title>") and **wait for yes/no**. Only on yes, add it to `docs/LESSONS.md` in that file's entry format, under the right area. Mark ★ for the sneaky or costly ones. Add any new concept to the glossary in `docs/NOTES.md`.

## Rules
- Never read, open or parse `.env` in any way. If it might be the problem, tell the user what to check.
