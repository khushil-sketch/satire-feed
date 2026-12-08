# Satire Feed — Lessons

Mistakes, wrong assumptions and traps, written up in depth so they can be reused. Current decisions live in [REFERENCE.md](REFERENCE.md); concepts are defined in the glossary in [NOTES.md](NOTES.md#glossary).

**★ = sneaky or costly.** Read those first.

## Contents
- [What gets an entry](#what-gets-an-entry)
- [Entry format](#entry-format)
- [Index](#index)
- [Environment & tooling](#environment--tooling)
  - [★ Terminal kept a stale `DATABASE_URL`](#-terminal-kept-a-stale-database_url)
  - [★ Chat history deleted after 30 days](#-chat-history-deleted-after-30-days)
  - [`pip.exe` broken after moving the project folder](#pipexe-broken-after-moving-the-project-folder)
  - [`[ ]` left around the Supabase password](#--left-around-the-supabase-password)
  - [Console shows `?` for curly quotes and dashes](#console-shows--for-curly-quotes-and-dashes)
  - [★ Venv inside OneDrive made the dev server restart in a loop](#-venv-inside-onedrive-made-the-dev-server-restart-in-a-loop)
- [Git](#git)
  - [`.gitignore`: quotes and `[ ]` don't mean what they look like](#gitignore-quotes-and---dont-mean-what-they-look-like)
  - [`.gitignore` doesn't untrack files already committed](#gitignore-doesnt-untrack-files-already-committed)
- [Data & sources](#data--sources)
  - [Guessing RSS feed URLs](#guessing-rss-feed-urls)
  - ["Three tiers" of content depth](#three-tiers-of-content-depth)
  - [ClickHole cruder than its headlines suggested](#clickhole-cruder-than-its-headlines-suggested)
  - [Stale cache of normalized output](#stale-cache-of-normalized-output)
  - ["Raw feed output can't be saved as JSON"](#raw-feed-output-cant-be-saved-as-json)
- [Database](#database)
  - [★ `""` vs NULL under a UNIQUE constraint](#--vs-null-under-a-unique-constraint)
  - [★ Closing the connection without committing silently discards every insert](#-closing-the-connection-without-committing-silently-discards-every-insert)
  - [psycopg's docs never say "how to make a savepoint", because it calls them nested transactions](#psycopgs-docs-never-say-how-to-make-a-savepoint-because-it-calls-them-nested-transactions)
- [Design decisions](#design-decisions)
  - [★ Sorting the feed by `published_at`](#-sorting-the-feed-by-published_at)
  - [★ Tag-based political filter would have deleted good articles](#-tag-based-political-filter-would-have-deleted-good-articles)
  - [Content policy "no real names" was too broad](#content-policy-no-real-names-was-too-broad)
  - [YouTube share too low for the mixing rule](#youtube-share-too-low-for-the-mixing-rule)

## What gets an entry
[↑ Back to contents](#contents)

A mistake qualifies if it meets **at least one** of these:
1. **Misleading error** — the message pointed away from the real cause.
2. **Will recur** — comes from a tool or habit we keep using.
3. **Changed a decision** — we built or planned X, and evidence showed Y.
4. **Teaches a concept** we'll need again.
5. **Took long to debug** — several follow-up questions to understand it, or several failed fixes before the right one.

Skipped: one-off slips that the error message already explained (typos, unsaved files, wrong button).

**Process:** when something qualifies, Claude says so in one line and the user decides yes/no. (Also recorded in `CLAUDE.md` so it survives deleted chat history.)

**Note on older entries:** chat history before 2026-11-14 was deleted, so entries dated before then are reconstructed from the old build log. Their "How we found it" sections are thinner.

## Entry format
[↑ Back to contents](#contents)
```
### ★ Title                                   [Type · Area · date]
Symptom · What was actually wrong · Why it was misleading · How we found it ·
Fix · Rule for next time · Concept
```
**Types:** *Gotcha* (a tool/environment trap) · *Reversed decision* (evidence overturned a plan) · *Wrong assumption* (a belief that turned out false).

## Index
[↑ Back to contents](#contents)
| Area | Entries |
|---|---|
| [Environment & tooling](#environment--tooling) | ★ Stale `DATABASE_URL` in the terminal · ★ Chat history deleted after 30 days · `pip.exe` broken after moving the folder · `[ ]` left around the Supabase password · Console shows `?` for curly quotes · ★ Venv inside OneDrive made the dev server restart in a loop |
| [Git](#git) | `.gitignore`: quotes and `[ ]` · `.gitignore` doesn't untrack committed files |
| [Data & sources](#data--sources) | Guessing feed URLs · "Three tiers" of content depth · ClickHole cruder than its headlines · Stale cache of normalized output · "Raw feed output can't be saved as JSON" |
| [Database](#database) | ★ `""` vs NULL under a UNIQUE constraint · ★ Closing without committing silently discards every insert · psycopg calls savepoints "nested transactions" |
| [Design decisions](#design-decisions) | ★ Sorting the feed by `published_at` · ★ Tag-based political filter · Content-policy rule too broad · YouTube share too low for the mixing rule |

---

## Environment & tooling
[↑ Back to contents](#contents)

### ★ Terminal kept a stale `DATABASE_URL`
[↑ Back to contents](#contents)
`Gotcha · Environment · 2026-11-15` · criteria 1, 2, 4, 5

**Symptom** — `helloworld.py` failed with:
```
FATAL: password authentication failed for user "postgres"
```
It kept failing after the `.env` line had been fixed (see "`[ ]` left around the Supabase password" below). Alongside it, a warning: `python-dotenv could not parse statement starting at line 2`.

**What was actually wrong** — the script wasn't using the `.env` file at all. It was using an **old copy of `DATABASE_URL` stored in the terminal**:
1. When the VS Code terminal opened, VS Code read `.env` and copied its variables into the terminal's environment. At that moment the password still had `[ ]` around it.
2. Editing `.env` afterwards does **not** update a terminal that's already open — it keeps its copy.
3. `load_dotenv()` by default **does not overwrite a variable that already exists**. It saw `DATABASE_URL` already set and silently skipped the corrected one.

**Why it was misleading** — everything pointed at the password. The password was correct, `.env` looked correct, and the code was correct. The real cause was a *third* place a setting can come from, which nothing on screen mentioned.

**How we found it** — ruled out the code first ("password authentication failed" means the script *reached* Supabase, so connecting worked). That left the value being sent. Opening a **fresh terminal** fixed it immediately, which confirmed the stale copy.

**Fix** — close the terminal (trash-can icon, not `clear`) and open a new one. Alternative: `load_dotenv(override=True)`, which makes the file win.

**Related trap — the line 2 parse warning.** python-dotenv **skips** any line it can't parse instead of failing. If that line is `DATABASE_URL`, the script only works because VS Code injected the variable — it would fail in a plain PowerShell window, a cron job or a server. Treat that warning as an error.

**Rule for next time**
- After editing `.env`, **open a fresh terminal** before re-running.
- If a setting "obviously" changed but the program behaves as if it didn't, ask: *where else could this value be coming from?*
- Check whether the terminal already holds a variable without printing it: `Test-Path env:DATABASE_URL`.

**Concept** — environment variables; the precedence between the terminal's environment and `.env`. See glossary.

---

### ★ Chat history deleted after 30 days
[↑ Back to contents](#contents)
`Gotcha · Claude Code · 2026-11-14` · criteria 2, 5

**Symptom** — on returning to the project after ~5 weeks, every previous Claude Code conversation for it was gone.

**What was actually wrong** — Claude Code deletes conversation transcripts older than **30 days** by default (`cleanupPeriodDays`). The last session was 2026-10-07; a cleanup ran on 2026-11-14 one minute before the new session started.

**Why it was misleading** — there was no warning and nothing to notice until the history was needed.

**How we found it** — the project's transcript folder in `~/.claude/projects/` held only the current session, and `~/.claude/.last-cleanup` showed a cleanup timestamp from just before.

**Fix** — set `"cleanupPeriodDays": 365` in `~/.claude/settings.json`. Lost transcripts can't be recovered.

**Rule for next time** — **the docs in this repo are the memory, not the chat.** Decisions go in REFERENCE, mistakes in LESSONS, at the time they happen. The old build log is the only reason the project's history survived.

**Concept** — keep important knowledge in version-controlled files, not in tools that may expire.

---

### `pip.exe` broken after moving the project folder
[↑ Back to contents](#contents)
`Gotcha · Python / venv · 2026-11-15` · criteria 1, 2

**Symptom** — `pip install ...` failed with `The system cannot find the file specified.`

**What was actually wrong** — the venv was created when the project lived at `...\University of Toronto\Building\build#1`. The folder later moved under `UofT one drive folder\`. `venv\Scripts\pip.exe` is a small launcher with the **old Python path baked in**, so it points at a location that no longer exists.

**Why it was misleading** — the error doesn't say *which* file is missing. pip itself was installed and fine.

**How we found it** — `venv\pyvenv.cfg` records the path the venv was created from, and it didn't match the current folder. `python -m pip --version` worked.

**Fix** — run pip through Python: `.\venv\Scripts\python.exe -m pip install ...`. Permanent fix: delete `venv` and recreate it (`python -m venv venv`, then `python -m pip install -r requirements.txt`).

**Rule for next time**
- Always use `python -m pip`, never bare `pip`.
- A venv is tied to its folder. **If you move a project, recreate the venv.**

**Concept** — virtual environments. See glossary.

---

### `[ ]` left around the Supabase password
[↑ Back to contents](#contents)
`Gotcha · Supabase · 2026-11-15` · criterion 1

**Symptom** — `password authentication failed for user "postgres"`, with a password believed to be correct.

**What was actually wrong** — Supabase's connection string template shows `[YOUR-PASSWORD]`. The password was pasted in but the **square brackets were kept**, so Postgres received `[password]`.

**Why it was misleading** — the password itself *was* right; the brackets look like part of the URL's syntax.

**Fix** — remove the brackets: `...:yourpassword@aws-0-...`.

**Rule for next time** — in any template, `[ ]`, `< >` and `{ }` around a placeholder are part of the placeholder: replace them too. And never paste the real string into chat to ask for help — describe its shape.

---

### Console shows `?` for curly quotes and dashes
[↑ Back to contents](#contents)
`Gotcha · Windows · 2026-10-01` · criteria 1, 2

**Symptom** — printed headlines showed `?` in place of curly quotes and em dashes.

**What was actually wrong** — the Windows console uses the cp1252 encoding by default and can't display those characters. **The data was fine** — only the display was wrong.

**Why it was misleading** — it looks like data corruption.

**Fix / Rule for next time** — don't judge text data by how it prints in the terminal; open the JSON file in VS Code. Always open files with `encoding="utf-8"` explicitly — *that's* what keeps stored data correct on Windows.

**Concept** — text encoding (UTF-8 vs cp1252).

---

### ★ Venv inside OneDrive made the dev server restart in a loop
[↑ Back to contents](#contents)
`Gotcha · Environment · 2026-12-07` · criteria 1, 2, 4, 5

**Symptom** — `fastapi dev main.py` never settled. It printed a `KeyboardInterrupt` traceback (ending in Python's own `codecs`, `logging` and `asyncio` files) and messages like:
```
WatchFiles detected changes in 'venv\Lib\site-packages\rich\text.py', ... Reloading...
```

**What was actually wrong** — nothing in `main.py`. `fastapi dev` turns on **auto-reload**: it watches every `.py` file under the project folder and restarts the server when one changes. That includes the thousands of files in `venv`. The project lived in OneDrive, which touches files as it syncs them, and it was busiest right after `pip install` had just added new packages like `rich`. Every touch counted as a change, so the server restarted over and over, and each restart killed the previous one mid-import.

**Why it was misleading** — the traceback pointed at Python's own library files and `KeyboardInterrupt` (which normally means you pressed Ctrl+C). Neither mentions OneDrive or the watcher. The real clue was the file paths in the "detected changes" line: they were all inside `venv`, which you never edit.

**How we found it** — read the "detected changes" line instead of the traceback. Then tested: touching a file in `venv` triggered a reload. A first fix, `--reload-exclude venv`, didn't work. Reading uvicorn's source showed why: it stores `venv` as a relative path and compares it to each file's absolute parent folders, so it never matches, and it gives no warning. An absolute path (`"$PWD\venv"`) did work.

**Fix** — the workaround was `uvicorn main:app --reload --reload-exclude "$PWD\venv"`. The real fix was moving the whole project out of OneDrive (to `Documents\Building - documents folder`) and rebuilding the venv. After that, plain `fastapi dev main.py` stayed up with no reload loop, confirmed by the user.

**Rule for next time**
- **Keep code projects, and especially venvs, out of OneDrive** (and Dropbox, iCloud, etc.). Sync tools touch files constantly, and anything that watches files will react.
- When a traceback makes no sense, read the lines **around** it. The log line before it ("detected changes in …") often names the real cause.
- A program that "should" ignore something but doesn't: suspect relative vs absolute paths.
- Moving a project means rebuilding its venv (see "`pip.exe` broken after moving the project folder"). Use the exact Python you want, by full path: `...\Python313\python.exe -m venv venv`. Plain `python` gives whichever version is first on the PATH, which here was 3.15.

**Concept** — auto-reload and file watchers; relative vs absolute paths. See glossary.

---

## Git
[↑ Back to contents](#contents)

### `.gitignore`: quotes and `[ ]` don't mean what they look like
[↑ Back to contents](#contents)
`Gotcha · Git · 2026-11-14` · criteria 1, 4

**Symptom** — `"[AI GEN] fetch_rss.py"` was in `.gitignore` but the file wasn't ignored.

**What was actually wrong** — two things:
1. **Quotes are literal** in `.gitignore`. Git looked for a file whose name starts with `"`.
2. **`[...]` is pattern syntax** meaning "any one of these characters". `[AI GEN]` matches a single character (A, I, space, G, E or N), not the text "[AI GEN]".

**Why it was misleading** — it **fails silently**. Nothing errors; the file just isn't ignored. Quoting names with spaces is correct in PowerShell, so it looks right.

**Fix** — no quotes; escape the brackets with backslashes:
```
\[AI GEN\]*
```
Spaces inside a name are fine as-is.

**It happened again on 2026-11-24.** `.gitignore` had the quoted lines back. It now lists the two files one by one, in the escaped form:
```
\[AI GEN\] fetch_rss.py
\[AI GEN\] fetch_youtube.py
```
`[AI GEN] insert_posts.py` is deliberately **not** ignored.

**Rule for next time**
- `.gitignore` uses **glob patterns**, not shell syntax. `*`, `?`, `[ ]` and `!` are special; escape them with `\` to mean the literal character.
- Check that a rule works: `git check-ignore -v "<filename>"` prints the matching rule, or nothing.
- Avoid spaces and brackets in filenames — they're legal but annoying everywhere.

**Concept** — glob patterns.

---

### `.gitignore` doesn't untrack files already committed
[↑ Back to contents](#contents)
`Gotcha · Git · 2026-11-14` · criteria 2, 4

**Symptom** — after adding the `[AI GEN]` files to `.gitignore`, Git still tracked them and they were still on GitHub.

**What was actually wrong** — `.gitignore` only affects files Git **isn't already tracking**. Both files were in the first commit, which had already been pushed.

**Fix**
```powershell
git rm --cached "[AI GEN] fetch_rss.py" "[AI GEN] fetch_youtube.py"
git commit -m "Stop tracking AI-generated reference files"
git push
```
`--cached` removes the files from Git only and keeps them on disk.

**Rule for next time**
- **Set up `.gitignore` before the first `git add .`**, and read `git status` before every commit.
- Old versions stay in history after untracking. Harmless for reference code. **For a secret (e.g. `.env`) it's an emergency** — rotate the secret immediately, because removing it from history doesn't un-leak it.

**Concept** — tracked vs untracked files; Git history is permanent.

---

## Data & sources
[↑ Back to contents](#contents)

### Guessing RSS feed URLs
[↑ Back to contents](#contents)
`Wrong assumption · RSS · 2026-09-23` · criteria 2, 3

**Symptom** — adding `/feed/` to a site's URL failed on 4 of 5 sites tried. Several feeds listed in online directories were dead, redirected somewhere unrelated, or wrong.

**What was actually wrong** — `/feed/` is only a WordPress convention. Sites put their feeds anywhere, and domains get sold (SportsPickle's feed now redirects to an unrelated game site).

**Fix / Rule for next time** — find the feed from the homepage's `<link rel="alternate" type="application/rss+xml">` tag. Fetch and inspect every feed yourself; don't trust directory listings. Follow redirects, then check that what comes back is RSS from the expected publisher.

---

### "Three tiers" of content depth
[↑ Back to contents](#contents)
`Wrong assumption · RSS / schema · 2026-10-01` · criterion 3

**What we thought** — feeds would come in three depths: full text, summary + link, title only. That would have meant three card layouts and possibly a separate summary column.

**What was true** — after actually parsing the feeds (not eyeballing them), 4 of 5 sources give **full text** in `content[0].value`, and Reductress gives **title only on every item**. The middle tier doesn't exist among the chosen sources.

**Consequence** — one nullable `body` column; two card layouts.

**Rule for next time** — **measure the real data before designing around it.** Parse it with code; don't infer structure from a few samples viewed in a browser.

---

### ClickHole cruder than its headlines suggested
[↑ Back to contents](#contents)
`Wrong assumption · Content safety · 2026-10-01` · criterion 3

**What we thought** — from sampling headlines, ClickHole looked like a clean, absurdist Tier-1 source.

**What was true** — the first full parse showed explicit sexual references, sex-offender and pornography jokes, and body horror in the article bodies.

**Consequence** — the content-safety filter, planned for YouTube only, must also cover RSS text. ClickHole stays only behind that filter (or gets dropped).

**Rule for next time** — vet sources on **full article bodies**, not headlines. A public, unmoderated site inherits whatever its sources publish.

---

### Stale cache of normalized output
[↑ Back to contents](#contents)
`Gotcha · Pipeline · 2026-10-01` · criteria 1, 3

**Symptom** — in the reference script (`[AI GEN] fetch_rss.py`), editing `normalize_entry` to add a field had **no visible effect**.

**What was actually wrong** — the script cached the **normalized** output. On re-runs it loaded the old cached file and never ran the new normalization. You had to delete the cache and re-fetch all five feeds.

**Why it was misleading** — no error; the change just silently didn't appear.

**Fix** — the two-stage design in `fetch_rss.py`: cache the **raw** response (stage 1), always re-run normalization from it (stage 2). Schema changes now cost no HTTP requests.

**Rule for next time** — cache the *expensive, stable* step (network fetch), never the *cheap, changing* step (your own processing).

---

### "Raw feed output can't be saved as JSON"
[↑ Back to contents](#contents)
`Wrong assumption · Pipeline · 2026-10-01` · criteria 3, 4

**What we thought** — feedparser's raw output couldn't be stored as JSON, which was given as the reason to normalize immediately.

**What was true** — it can. Its date fields (`struct_time`) are a subclass of `tuple`, so they serialize as arrays. The only exception is a malformed feed's `bozo_exception` key, which needs dropping or `json.dump(..., default=str)`.

**Consequence** — "store raw, normalize later" became possible, and it's what the two-stage pipeline does.

**Rule for next time** — check "can't be done" claims with a 2-line test before designing around them. The real reason to normalize is **downstream simplicity** (every later stage sees one shape), not serialization.

---

## Database
[↑ Back to contents](#contents)

### ★ `""` vs NULL under a UNIQUE constraint
[↑ Back to contents](#contents)
`Gotcha · Database / schema · 2026-11-18` · criteria 1, 4 — *caught in review before it happened*

**Symptom (would have been)** — no error at all. Some posts would just never appear in the database, and the row count would come up short with nothing in the output explaining why.

**What is actually wrong** — both normalize functions default missing values to an empty string, e.g. `entry.get("link", "")`. In SQL, `""` and `NULL` are **different things**:
- `NULL` means "no value". Under `UNIQUE (url)`, any number of NULLs are allowed, because Postgres never treats two NULLs as equal.
- `""` is a real value — a string that happens to be empty. Under `UNIQUE (url)`, the **second** post with `url = ""` is a duplicate of the first.

Combined with `ON CONFLICT (url) DO NOTHING` (A5), that duplicate isn't rejected with an error — it's **silently skipped**. Any two posts with no link: one vanishes.

**Why it's misleading** — in Python, `""` and `None` both feel like "nothing", and `"" or None` style code treats them alike. The difference only matters once the value reaches the database, and `DO NOTHING` hides the consequence. The same mix-up affects `body`: Reductress items would store `""` instead of NULL, so "has no body" would need two checks (`body IS NULL OR body = ''`) instead of one.

**How we found it** — reviewing the normalize functions against the planned `UNIQUE (url)` constraint while writing the schema.

**Fix** — in Phase D (or the normalize step), convert missing values to `None` in Python. psycopg sends `None` as SQL `NULL`.

**Rule for next time**
- **Pick one representation of "missing" and use NULL in the database.** Don't let `""` stand in for "no value".
- Whenever a column is `UNIQUE`, ask: *what value does a row get when this field is missing — and could two rows get the same one?*
- `ON CONFLICT DO NOTHING` makes data loss silent. After inserting, compare the row count to the item count (Phase E).

**Concept** — NULL in SQL (three-valued logic: `NULL = NULL` is not true). See glossary.

---

### ★ Closing the connection without committing silently discards every insert
[↑ Back to contents](#contents)
`Gotcha · Database / psycopg · 2026-11-24` · criteria 1, 2, 4 — *caught in review before it happened*

**Symptom (would have been)** — the script runs to the end with no error, but the `posts` table is still empty. Running it again shows the same thing.

**What was actually wrong** — an early draft of `insert_posts.py` connected and closed like this:
```python
connection = psycopg.connect(DATABASE_URL)
cur = connection.cursor()
cur.executemany(sql, combined_items)
connection.close()
```
- Every INSERT runs inside a **transaction**, and its changes stay **pending** until they're **committed** (made permanent).
- psycopg doesn't commit on its own. `close()` only closes the connection.
- When a connection closes with uncommitted changes, Postgres assumes something went wrong and **rolls them back**, which means it throws them away.

**Why it's misleading**
- No error appears at all, because closing a connection is a normal, successful action.
- The sample code it was copied from **did** work. That sample used `with psycopg.connect(...) as conn:`, which commits automatically when the block ends. The commit was hidden, so dropping the `with` dropped the commit without any visible sign.

**How we found it** — reviewing the draft before running it, and asking "where does this get saved?"

**Fix** — either of these:

| Option | Commit | Close |
|---|---|---|
| `with psycopg.connect(...) as conn:` (**used**) | automatic when the block ends without an error | automatic |
| No `with` | call `connection.commit()` yourself, before `close()` | call `connection.close()` yourself |

The final script also wraps the loop in `with conn.transaction():`, which commits when that block ends.

**Rule for next time**
- **Writes aren't saved until something commits them.** For every script that changes the database, be able to point at the line or block that commits.
- Prefer `with` blocks for connections. They commit, roll back on error and close, even if the script crashes halfway.
- After any write script, check the result in the database itself (Phase E): count the rows, don't just trust "no error".
- This applies to almost every database library, not just psycopg. For example, Python's `sqlite3` behaves the same way.

**Concept** — transactions, commit and rollback. See glossary.

---

### psycopg's docs never say "how to make a savepoint", because it calls them nested transactions
[↑ Back to contents](#contents)
`Gotcha · Database / psycopg · 2026-11-24` · criteria 2, 4, 5

**Symptom** — we decided on a savepoint per post in Phase D, so one bad post would be skipped instead of stopping the whole insert. Reading psycopg's documentation gave no obvious way to create one. There's no "Savepoints" heading and no `savepoint()` method. The working code used `with conn.transaction():`, and it wasn't clear where that came from, because the original reference script never used it.

**What was actually wrong** — nothing was missing. psycopg 3 doesn't have a separate savepoint command. It uses **one** method, `conn.transaction()`, and what it does depends on where it's written:
- **Not inside another transaction block:** it starts a real transaction. It commits when the block ends normally and rolls back if an error comes out.
- **Nested inside another one:** it creates a **savepoint**. If an error comes out, only that inner block's work is undone.

The only place the docs say this is one sentence on the transactions page (https://www.psycopg.org/psycopg3/docs/basic/transactions.html, under "Transaction contexts"): nested blocks are implemented with `SAVEPOINT`.

**Why it was misleading**
- We were looking for the word "savepoint", and the docs organise this around the word "transaction".
- The original reference script didn't need it. It relied on the **hidden** transaction that `with psycopg.connect(...)` creates, so `transaction()` appeared from nowhere when the plan changed.

**How we found it** — by knowing the database concept first. `SAVEPOINT` is a standard SQL command. Searching the docs for the word "savepoint", rather than reading the headings, lands straight on that sentence.

**Fix** — the shape used in `insert_posts.py`:
```
with psycopg.connect(...) as conn:
    with conn.cursor() as cur:
        with conn.transaction():            # outer: the real transaction, commits at the end
            for post in posts:
                try:
                    with conn.transaction():  # inner: a savepoint, one per post
                        cur.execute(sql, post)
                except psycopg.errors.IntegrityError as e:
                    print(...)                # this post was undone; carry on
```
The `try` must sit **outside** the inner `with`. The error has to leave the inner block first, because that's the moment psycopg rolls back to the savepoint. If the error is caught inside the inner block, psycopg never sees it and no rollback happens.

**Rule for next time**
- **Name the concept first, then search `<library> <concept>`**, or search the docs for the word itself. Don't expect a heading that matches your question.
- Tutorial pages (`/basic/`) teach one idea at a time. Reference pages (`/api/`) list every method. Look in both.
- When a library hides something (like `with connect` committing for you), find out what it's hiding. It'll come back the moment you need control over it.

**Concept** — transactions, savepoints, commit and rollback. Under the hood, psycopg sends the plain SQL commands `SAVEPOINT name`, `ROLLBACK TO SAVEPOINT name` and `RELEASE SAVEPOINT name`. Before psycopg 3, people wrote these commands themselves. See glossary.

---

## Design decisions
[↑ Back to contents](#contents)

### ★ Sorting the feed by `published_at`
[↑ Back to contents](#contents)
`Reversed decision · Database / feed · 2026-10-07` · criteria 3, 4

**What we planned** — sort the feed newest-first by `published_at` and drop the idea of a score. Simple, and Instagram-like.

**What the data showed** — RSS articles are days old, but YouTube search returns videos that are 1–3 years old. Sorted chronologically, all 10 videos landed at positions 58–67: **the bottom of the feed, no mixing at all.**

**Why it wasn't obvious** — "newest first" sounds neutral, but it silently assumes every source publishes on the same timescale.

**Decision now** — a precomputed `feed_position`, assigned by a reshuffle step that allows at most 4 consecutive items from the same source type (REFERENCE §6). `published_at` is kept for display only.

**Rule for next time** — when mixing sources, check each source's distribution (dates, counts, lengths) before choosing a sort key or ratio.

---

### ★ Tag-based political filter would have deleted good articles
[↑ Back to contents](#contents)
`Reversed decision · Content policy · 2026-10-07` · criteria 3, 5

**What we planned** — two-pass filtering: a cheap first pass on RSS `<category>` tags, then an LLM classifier for whatever the tags didn't settle. Tags would also be stored (`categories` column).

**What the data showed**
- 89% of RSS tags and 95% of YouTube tags appear **exactly once** — freeform keywords, not categories.
- The two sources share **1 tag out of 266**.
- Some "tags" aren't categories at all: `'Vol 62: Issue 39'` (The Onion's print issue), `'htmain'` (an internal Hard Times marker).
- **Decisive:** a tag filter would have flagged 17 of 57 RSS items, nearly all false positives — ClickHole tags *everything* `'News'`, so 13 compliant absurdist articles would have been wrongly deleted.

**Decision now** — the LLM classifier does 100% of the filtering. `categories` isn't stored (A3); tags remain in the raw files if ever needed.

**Rule for next time** — a cheap filter that's wrong is worse than no filter. **Measure a filter's false positives on real data before trusting it.**

---

### Content policy "no real names" was too broad
[↑ Back to contents](#contents)
`Reversed decision · Content policy · 2026-09-23` · criterion 3

**What we wrote** — "No real names, no real events."

**What was wrong** — that rule disqualifies almost all culture/tech/sports satire, which is built on real referents (gaming satire needs Nintendo, music satire needs real bands).

**Decision now** — real people are only out as subjects of **political or economic** stories, which collapses into the topic rule (REFERENCE §3).

**Rule for next time** — test a rule against real examples of the content you *want*, not only the content you want to exclude.

---

### YouTube share too low for the mixing rule
[↑ Back to contents](#contents)
`Wrong assumption · Feed ordering · 2026-10-07` · criterion 3

**What was wrong** — "at most 4 RSS in a row" mathematically needs YouTube to be **≥ 20%** of posts. With 57 RSS and 10 videos (14.9%), 15 runs of RSS need 14 separators but only 10 videos exist, so the last ~13 RSS items would tail off unbroken.

**Fix** — raise YouTube results per run (`fetch_youtube.py` now requests 30 → ~34%).

**Rule for next time** — when a rule constrains a mix, work out the minimum ratio it needs and check the data meets it. The algorithm still needs a deliberate fallback for when one source runs dry.
