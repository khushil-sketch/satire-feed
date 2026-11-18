# Satire Feed — Notes & Archive

Background research, project history, rejected options, design reasoning, future ideas and the glossary. Nothing here is needed to know what the project *is* today — that's [REFERENCE.md](REFERENCE.md).

## Contents
1. [Project history](#1-project-history)
2. [Platform API findings (2026)](#2-platform-api-findings-2026)
3. [RSS source research](#3-rss-source-research)
4. [Ingestion design reasoning](#4-ingestion-design-reasoning)
5. [Database: how the schema questions started](#5-database-how-the-schema-questions-started)
6. [Timeline estimate](#6-timeline-estimate)
7. [Future ideas (v2+)](#7-future-ideas-v2)
8. [Glossary](#glossary)

---

## 1. Project history

- **2026-09-18** — planned as an *aggregator* of existing content from Reddit / Instagram / TikTok / Facebook.
- **2026-09-19 — pivot to generation.** Every major platform turned out to block hobby-scale content-discovery API access (§2). Plan became: generate satire with LLM + image-gen APIs; keep YouTube for video.
- **2026-09-23 — partial re-pivot to aggregation via RSS.** Question: does the platform lockdown also block satire news via RSS? No. Platform APIs gate access to *other users'* content behind app review; RSS is publisher-controlled syndication — publishing a feed *is* opting in to being pulled. Decision: do all three text approaches (RSS aggregation, LLM original, LLM inspired by RSS) rather than pick one. Only affects text; images and video unchanged.
- **2026-09-23** — content policy written; RSS sources researched.
- **2026-10-01** — RSS ingestion working (two-stage). Database build plan drafted.
- **2026-10-02 → 10-07** — schema decisions A1–A3; feed ordering algorithm.
- **2026-11-14** — returned after ~5 weeks; chat history had been auto-deleted. Git + GitHub set up.
- **2026-11-15** — A4–A6 decided; Supabase connected. Images expanded to include Instagram + web sourcing. Build log split into REFERENCE / LESSONS / NOTES.

## 2. Platform API findings (2026)

Checked each platform directly; it's a 2026-wide lockdown pattern, not a Reddit-specific fluke.

- **Reddit** — self-serve API registration closed. Every request needs manual approval under the "Responsible Builder Policy", often with no response, skewed toward established commercial applicants. This blocked us first.
- **Instagram** — personal accounts aren't API-accessible. Even Business/Creator accounts only reach *other* Business/Creator accounts via "Business Discovery", and require Meta App Review (2–4 weeks, demo videos per permission, business verification).
- **TikTok** — the Research API (content discovery) is restricted to academic/nonprofit researchers. No paid tier.
- **Facebook** — same Meta App Review as Instagram; public content discovery is a special grant for select partners.
- **YouTube** — unaffected. Data API v3 is self-serve via Google Cloud Console with a free tier.

**Conclusion:** aggregating other people's content from social platforms isn't buildable for a hobby project in 2026. Generating content ourselves sidesteps it — calling a model API needs no access to anyone's platform data. (Relevant again now that Instagram is back in the image plan.)

## 3. RSS source research

Researched 2026-09-23; every feed fetched and inspected directly.

### Tier 2 — usable with caveats (not in use yet)
| Site | Feed URL | Caveat |
|---|---|---|
| Weekly World News | `https://weeklyworldnews.com/feed/` | Purely fantastical = ideal fit, but publishes ~monthly. Flavour, not volume. |
| Hard Drive | `https://hard-drive.net/feed/` | Gaming culture = ideal topic, but stale since July 2026. Recheck. |

(The Onion was originally Tier 2 because of its political share; it's now in use, relying on the classifier.)

### Rejected
- **SportsPickle** — domain sold; feed redirects to an unrelated game site.
- **The Fauxy** — no RSS feed.
- **Cracked** — HTTP 403 to non-browser requests.
- **The Daily WTF** — real anecdotes with satirical framing, not fake news.
- **McSweeney's Internet Tendency** — ~60% political, low volume.
- **Babylon Bee, The Beaverton, NewsThump, The Daily Mash** — political satire is their core premise; the filter would strip most of the feed.
- **Huzlers, World News Daily Report, National Report** — deceptive fake news designed to be mistaken for real reporting. Violates the content policy.

### Source observations
- Betoota sent 12 of 15 items untagged; Hard Times and The Onion have the only usable tags (moot now that tags aren't used).
- Three of five feeds 301-redirect (ClickHole → `www.`, Betoota → trailing slash, The Onion → `/feed/`); storing the final URL saves a round trip.
- Profanity varies a lot: Betoota swears freely; ClickHole goes much further.

## 4. Ingestion design reasoning

Written 2026-10-01 while studying `[AI GEN] fetch_rss.py` as a reference for writing `fetch_rss.py`.

### Reference structure
```
FEEDS dict (source name -> url)
  └─ fetch_all_feeds()        loops sources, handles the JSON cache
       └─ fetch_feed()        one HTTP fetch + parse, checks for failures
            └─ normalize_entry()   one article -> one flat dict
                 ├─ parse_published()    date tuple -> ISO 8601 string
                 ├─ extract_body()       full text, else summary, else ""
                 └─ extract_categories() tag objects -> list of strings
```

### Why it's split that way
Each function has one job, and the split follows where the *variance* is:
- **`normalize_entry`** is the key one — where five publishers' inconsistent output becomes one predictable shape. Everything downstream only deals with that shape.
- **The small helpers** each handle a *different kind* of inconsistency (dates, body location, tag structure), so a surprise from one publisher is a one-line fix in one place.
- **`fetch_feed`** owns per-source failure checks — the only layer that knows about HTTP.
- **`fetch_all_feeds`** owns iteration and caching, and attaches the source name (needed for attribution).

### Alternatives considered
| Approach | Trade-off |
|---|---|
| Normalize immediately | Downstream sees one clean shape. Cost: a field you didn't extract means refetching. |
| **Store raw, normalize later (ELT)** — *what `fetch_rss.py` does now* | Keeps every field; re-deriving costs no HTTP. |
| Collect all entries, then normalize in bulk | Same as the first, no real gain. |

**Efficiency is the wrong axis** — every approach touches each entry once, and the five HTTP requests dominate runtime. The real question is *when you commit to a schema*: early (simpler downstream) vs late (more flexible).

## 5. Database: how the schema questions started

Raised 2026-10-01, before Phase A. Both are now settled (A1, A2).

**Four content types with different shapes**
| Type | Body text | Media URL | Original source | Engagement data |
|---|---|---|---|---|
| RSS article | Yes (except Reductress) | No | Yes — must display | No |
| LLM article | Yes | No | No | No |
| YouTube video | No | Yes | Yes — must display | Yes |
| AI image | No | Yes | No | No |

Options were: one table with nullable columns (chosen — A1), a table per type (clean, but paginating a mixed feed across tables is painful), or shared columns plus a JSON column for extras.

**What is `score` when most posts have no engagement data?** Options were: sort by recency (tried, rejected — see LESSONS), score by on-site engagement (fair, but an empty site has no signal), or interleave by source (chosen, as `feed_position` — A2).

**Why Postgres over Firestore** (architecture, 2026-09): same SQL model as SQLite, `LIMIT/OFFSET` maps directly onto infinite scroll, and Firebase's main advantage (no backend) doesn't apply with FastAPI planned.

## 6. Timeline estimate

Logged 2026-09-18 (pre-pivot): ~3–6 focused days for v1. Biggest risk: deployment, not coding — still true. The pivot removed Reddit OAuth but added LLM/image-gen integration; revisit once those APIs are chosen.

## 7. Future ideas (v2+)

Explored, not committed to:
- **RAG-powered semantic search** (best fit) — embed post text, store in a vector DB (e.g. Chroma), search by meaning. ~1–2 extra days.
- **AI dedup tool** — catch semantic duplicates (same meme or image from different sources) that `UNIQUE (url)` can't.
- **Agent for topic discovery** — decides what satire topics to generate each week. Needs guardrails.
- **Prompt engineering (evals, versioning, A/B tests)** — directly relevant once the LLM is chosen, to compare prompts for funniness.
- **Fine-tuning (LoRA/QLoRA/PEFT)** — weakest fit; needs a labeled "what's funny" dataset and GPUs. Skipping.

---

## Glossary

- **API** — a defined way for one program to ask another for data, instead of scraping its web pages.
- **App Review (Meta/TikTok)** — manual approval required before API access beyond your own test account; often 2–4+ weeks, sometimes restricted to certain applicant types.
- **Candidate key** — a column (or set) whose values uniquely identify a row. A table can have several; one is chosen as the primary key, the others are declared `UNIQUE`. `url` is a candidate key for `posts`.
- **CHECK constraint** — a rule each row must satisfy, e.g. `CHECK (type IN ('text','video','image'))`. A violating INSERT fails with an error. Column-level if it involves one column; table-level (written after the columns, optionally named with `CONSTRAINT name`) if it involves several. "If A then B" is written `NOT A OR B`.
- **Connection pooler** — a middleman server that shares a few real database connections among many clients. Supabase's *Session pooler* also works on IPv4 networks, unlike its direct connection.
- **cron job** — a task scheduled to run automatically at set times (e.g. ingestion every few hours).
- **Environment variable** — a named setting held in a terminal/process's memory and inherited by every program started from it. `.env` files are one way to load them; a terminal can also already hold one, and `load_dotenv()` won't overwrite it by default.
- **FastAPI** — Python framework for the backend: handles requests like `GET /posts?page=2`, queries the DB, returns JSON.
- **Glob pattern** — wildcard syntax for matching file names (`*`, `?`, `[abc]`). Used by `.gitignore`. Escape special characters with `\` to mean them literally.
- **Idempotent** — running an operation once or many times leaves the same result. `INSERT ... ON CONFLICT DO NOTHING` makes ingestion idempotent.
- **Index** — a sorted lookup structure the database keeps so it can find rows fast. `UNIQUE` and `PRIMARY KEY` create one automatically.
- **NULL** — SQL's marker for "no value / unknown". Not the same as `""` or `0`. Comparisons with NULL are never true (`NULL = NULL` isn't true), so `UNIQUE` allows many NULLs; test for it with `IS NULL`, not `= NULL`. psycopg converts Python `None` to NULL.
- **Normalization (data)** — converting differently-shaped input into one consistent shape. (Not the same as *database* normalization in CSC343.)
- **ORM** — Object-Relational Mapper (e.g. SQLAlchemy): Python classes stand in for tables, and the library writes the SQL.
- **Primary key** — the column chosen as each row's official identifier. Must be unique, never NULL, and should never change.
- **Race condition** — a bug where the outcome depends on the timing of two overlapping operations, e.g. two runs both checking "does this URL exist?" before either inserts.
- **SQL injection** — an attack where data (e.g. an article title) is built into a SQL string and gets run as SQL. Prevented by passing values separately with `%s` placeholders.
- **Surrogate key** — a made-up identifier with no real-world meaning (e.g. `id BIGSERIAL`), as opposed to a *natural key* taken from the data (e.g. `url`).
- **Satire vs disinformation** — satire is intentional, comedic fake content (this project); disinformation is fake content presented as real to deceive (not this project). Why everything is clearly labeled.
- **Transaction** — a group of database changes that succeed or fail together. After an error inside one, Postgres rejects further statements until it's rolled back.
- **UUID** — a 128-bit random identifier (`a3f1c9e2-7b4d-...`) that can be generated anywhere without coordination. Useful for distributed systems; not needed here.
- **Virtual environment (venv)** — a project-local copy of Python and its packages, so projects don't interfere. Tied to the folder it was created in.
