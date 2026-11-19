# build#1 — Satire Feed

Project docs live in `docs/`:
- `docs/REFERENCE.md` — **what's true now**, as one-line decisions. Organised by topic (§1–6), plus status and TODO.
- `docs/NOTES.md` — **the full context behind every decision**: the reasoning, rejected options, examples. Sections §1–6 mirror REFERENCE's. Also holds project history, future ideas and the glossary.
- `docs/LESSONS.md` — mistakes and lessons, in depth.

Read `docs/REFERENCE.md` (status section first) at the start of a session to pick up where we left off. Chat history can be deleted; these files are the memory.

## Updating the docs (agreed 2026-11-18 — always follow this)

**When:** in the same turn a decision is made or changed. Not at the end of the session, and not only when asked. Then tell the user in one line which files were updated.

**What counts as a decision:** any choice about the design, tools, data, sources, schema, process or scope. This includes the user overruling a suggestion (e.g. `title` nullable) and choices between options (e.g. filter-first vs per-row errors).

**Every decision goes in two places:**
1. **REFERENCE.md** — the decision as one or two bullets under its topic. Plain, well-written English, one idea per bullet, no jumbled multi-idea sentences. Then the "Full context → NOTES §x" link at the end of the section.
2. **NOTES.md** — under the matching section: why it was chosen, the options considered and why they were rejected, examples, and anything explained in chat that someone would need to understand it later. If it took a chat explanation to make sense, that explanation belongs here.

**When a decision changes:** update REFERENCE to the new decision. In NOTES, keep the old reasoning and add what changed and why. If the old decision was a mistake, it also goes through the lessons process below.

**Status and TODO** in REFERENCE are updated whenever a step is finished or a new task appears.

## Writing style for all docs
- Plain, well-written English. One idea per bullet.
- Explain each technical term the first time it appears in **each** file, and add it to the glossary in NOTES.md.
- Use a concrete example wherever a rule is abstract.
- REFERENCE is short because it holds one line per decision, not because the sentences are compressed.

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
