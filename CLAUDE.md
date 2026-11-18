# build#1 — Satire Feed

Project docs live in `docs/`:
- `docs/REFERENCE.md` — what's true now: decisions, schema, sources, status, TODO. Organised by topic, not date.
- `docs/LESSONS.md` — mistakes & lessons, in depth.
- `docs/NOTES.md` — research, rejected options, history, future ideas, glossary.

Read `docs/REFERENCE.md` (status section first) at the start of a session to pick up where we left off — chat history can be deleted, these files are the memory.

## Lessons capture process (agreed 2026-11-15 — always follow this)

During every session, watch for mistakes that meet **at least one** of these criteria:
1. **Misleading error** — the message pointed away from the real cause.
2. **Will recur** — comes from a tool or habit that will keep being used.
3. **Changed a decision** — we built/planned X and evidence showed Y.
4. **Teaches a concept** that will come up again.
5. **Took long to debug** — several follow-up questions to understand it, or multiple attempted fixes that failed before the right one.

Skip: one-off slips the error message already explained (typos, unsaved files, clicking the wrong button).

When something qualifies: **tell the user in one line** ("this is worth a LESSONS entry: <title>") and **wait for yes/no**. Only on yes, add it to `docs/LESSONS.md` in that file's entry format, under the right area. Mark ★ for the sneaky or costly ones. Add any new concept to the glossary in `docs/NOTES.md`.

When a decision is made or changed, update `docs/REFERENCE.md` under its topic (not a dated diary entry). Move superseded reasoning to `docs/NOTES.md` or, if it was a mistake, `docs/LESSONS.md`.

## Rules
- Never read, open or parse `.env` in any way. If it might be the problem, tell the user what to check.
