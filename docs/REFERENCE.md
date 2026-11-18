# Satire Feed — Reference

**What's true now.** Organised by topic. Each item is the current answer plus a short why.
History and rejected options → [NOTES.md](NOTES.md). Mistakes and what they taught → [LESSONS.md](LESSONS.md).

## Status

- **Done:** RSS + YouTube ingestion (fetch → normalize → JSON). Database Phase A (design decisions A1–A6) and Phase B (Supabase connected from Python).
- **Next:** Database Phase C — `schema.sql` is written; run it in Supabase's SQL editor.
- **Open questions:** do feed URLs carry tracking params (affects A5) · regenerate `normalized_youtube_output.json` with 30 videos if not done yet.

## Contents
1. [What the project is](#1-what-the-project-is)
2. [Architecture](#2-architecture)
3. [Content policy](#3-content-policy)
4. [Sources](#4-sources)
5. [Pipeline](#5-pipeline)
6. [Database](#6-database)
7. [TODO](#7-todo)

---

## 1. What the project is

An Instagram-style infinite-scroll website of satire:
- **Text** from three sources: (a) real satire articles aggregated via RSS, (b) original articles written by an LLM, (c) LLM articles that use RSS articles as inspiration.
- **Images**: AI-generated (image-gen API), plus images sourced from Instagram and the web.
- **Videos**: AI-generated satire/meme videos found via the YouTube Data API.

Everything is clearly labeled as satire / AI-generated so it can't be mistaken for real news.

## 2. Architecture

### System map
Four systems, talking only through defined interfaces:
1. **Generation / ingestion** — a scheduled job (not per-visitor) that fetches RSS + YouTube and calls LLM / image-gen APIs, then writes to the database.
2. **Database** — stores posts; later also the site's own engagement data (on-site likes/views).
3. **Backend API** — FastAPI. Reads the DB, serves paginated JSON, records likes.
4. **Frontend** — React. Renders the feed, calls the API on scroll.

Because the site is public:

5. **Hosting** — frontend, backend and DB each need a public host.
6. **Scheduling** — a cron job triggers ingestion in production.
7. **Attribution** — RSS and YouTube posts always store and display the original source link. Generated content is labeled AI-generated satire.
8. **Content safety filter** — needed for **both** YouTube and RSS (some RSS sources are explicit — see §4).

### Tech choices
| Layer | Choice | Why |
|---|---|---|
| Backend | Python + FastAPI | Same language as the ingestion scripts |
| Database | Hosted Postgres on Supabase | Public site needs a server-hosted DB (not SQLite). SQL model + `LIMIT/OFFSET` fit an infinite feed better than Firestore, and Firebase's main perk (no backend) doesn't apply. |
| DB access | `psycopg` 3 + raw SQL | See A6 |
| Frontend | React | Realistic modern web dev, chosen over plain HTML/JS deliberately |
| Text generation | LLM API — **not chosen yet** | Also powers the topic classifier |
| Image generation | Image-gen API — **not chosen yet** | |
| Video | YouTube Data API v3 | Only major platform with self-serve API access in 2026 |

## 3. Content policy

Taste/positioning choices, not legal requirements.

**Rule 1 — Topics.** In: culture, tech, sports, lifestyle, music, absurdist/surreal/fantastical. Out: political and economic satire.

**Rule 2 — Real people.** Real people are only out as subjects of *political or economic* stories.

| Case | Verdict |
|---|---|
| Real politicians/executives in fake political or economic reporting | **Out** |
| Real people in culture/tech/sports/music stories | Fine |
| Real brands/franchises in absurd scenarios | Fine |
| Fantastical tabloid content (vampires, aliens) | Actively wanted |

In practice Rule 2 collapses into Rule 1: filter out political/economic stories and the real-names concern goes with them.

**Filtering = one pass: an LLM topic classifier** on title + body ("is this political/economic?"). No tag-based pre-filter — measured and found harmful (see LESSONS → Design decisions).

**Source selection follows from this:** prefer sites that are natively culture/tech/absurdist, so political items are the exception and the filter is cheap.

## 4. Sources

### RSS — in use (`fetch_rss.py`, 5 feeds, ~57 items per fetch)
| Source | Feed URL | Gives you | Notes |
|---|---|---|---|
| ClickHole | `https://www.clickhole.com/feed/` | Full text (~2,000 chars) | ⚠️ **Explicit content** (sexual references, body horror). Must go through the content-safety filter, or be dropped. |
| Reductress | `https://reductress.com/feed/` | **Title + link only** | Zero politics |
| The Hard Times | `https://thehardtimes.net/feed/` | Full text (~2,900 chars) | Music/punk culture, daily |
| The Betoota Advocate | `https://www.betootaadvocate.com/latest/rss/` | Full text (~2,250 chars) | ~35% political; swears freely |
| The Onion | `https://theonion.com/feed/` | Full text | Politics is a large share — classifier does heavy lifting |

Body text comes in two shapes only: **full text** or **none** (Reductress). So: one nullable `body` column, two card layouts in React.

**Possible later additions:** Weekly World News (ideal fit, ~monthly), Hard Drive (gaming, stale since July 2026 — recheck). Rejected sources → NOTES.

### RSS — rules for the ingestion script
1. **Find feed URLs from the homepage's `<link rel="alternate" type="application/rss+xml">` tag** — don't guess `/feed/`.
2. **Send a `User-Agent` header** — some sites 403 without one.
3. **Follow redirects, then sanity-check** the result is RSS from the expected publisher. Store the post-redirect URL.
4. **Open files with `encoding="utf-8"`** — keeps stored text correct on Windows.

### YouTube (`fetch_youtube.py`)
- Search query `"AI generated dog memes"`, **30 results** per run (needed for the feed's mixing ratio — see §6).
- Quota per run: ~100 units (search) + 1 (stats), out of 10,000/day.
- Still needs the content-safety filter (age-restricted / inappropriate results).

### Images
- AI generation via an image-gen API (not chosen).
- Instagram + web sourcing — ⚠️ Instagram's API is closed to hobby projects (see NOTES → Platform API findings). Revisit when building this.
- Semantic duplicates (same meme, different source) → a later AI dedup tool.

### LLM text
Not built. API not chosen.

## 5. Pipeline

```
fetch_rss.py      feeds  -> raw_rss_output.json            (stage 1: HTTP, cached)
                         -> normalized_rss_output.json     (stage 2: free, always re-runs)
fetch_youtube.py  API    -> raw_search_video_output.json, raw_video_statistics_output.json (cached)
                         -> normalized_youtube_output.json
-- next --
insert script     normalized JSON -> posts table           (feed_position NULL)
reshuffle step    read all rows, interleave, UPDATE feed_position
```

- **Why two stages:** raw responses are cached, so changing the normalize step costs no HTTP requests or API quota, and any field dropped at normalization (e.g. tags) can be recovered from the raw file.
- **Normalized shape** is one flat dict per post — the first draft of the DB row. Both scripts emit `type` and `source_type`.
- All `*_output.json` files are gitignored (generated, regenerable, contain third-party content).

## 6. Database

### Design decisions (Phase A — all decided)
| # | Decision | Choice | Why |
|---|---|---|---|
| A1 | Table layout | **One `posts` table**, nullable type-specific columns, `type` discriminator | The main query is "next 20 posts, any type" — one table, one query, one index. RSS and YouTube share 8 columns; YouTube adds 5. (The "nulls approach" to ER subclasses, textbook §4.1.11.) |
| A2 | Feed order | **No `score` column. Sort by precomputed `feed_position`** | Chronological sort put every video at the bottom. Imported engagement numbers aren't comparable across sources. |
| A3 | Categories | **Not stored** | Tags are mostly one-off junk; still recoverable from raw files. |
| A4 | Primary key | **`id BIGSERIAL`** (surrogate) | `url` is a candidate key but long (copied into every future foreign key) and can change; a PK must never change. `BIGSERIAL` over `SERIAL`: widening a PK later is painful. |
| A5 | Uniqueness | **`UNIQUE (url)`** + **`INSERT ... ON CONFLICT (url) DO NOTHING`** | Feeds are a sliding window, so every run re-fetches old items. The constraint blocks exact duplicates for every writer; `ON CONFLICT` skips them instead of erroring (which would abort the whole transaction). Makes ingestion idempotent. |
| A6 | Python ↔ Postgres | **`psycopg` 3 + raw SQL** | Writes real SQL (CSC343). Works with any Postgres host — switching = changing `DATABASE_URL`. Rejected `supabase-py` (hides SQL, lock-in) and ORMs (hides SQL, big extra layer). |

**A5 accepted limits:** catches exact URL repeats only — semantic duplicates are for the later AI dedup tool. Posts with `url` NULL (LLM / generated) aren't deduplicated (Postgres allows many NULLs under UNIQUE). Edited articles keep their first-fetched version.

**A6 rule:** always pass values with `%s` placeholders — never build SQL with f-strings or `+` (SQL injection).

### Feed ordering algorithm (A2 in detail)
- **Rule:** random mix of RSS and YouTube, **at most 4 consecutive items of the same `source_type`**; the mix within each run is random.
- **Runs in Python, after ingestion, over all DB rows** — not in SQL ("max 4 in a row" depends on what's already placed, which is procedural), not on the JSON files (they only hold the latest fetch).
- **Recompute every `feed_position` on each cron run.** Instant at this scale; tunable with no HTTP cost.
- **Ratio constraint:** "max 4 RSS in a row" needs YouTube ≥ 20% of posts. 30 videos per run gives ~34%. The algorithm still needs a deliberate fallback for when one source runs dry.
- **Known rough edge:** a reshuffle while someone is scrolling can cause skips/repeats for them. Tolerable; revisit if seen.
- **Pagination:** `ORDER BY feed_position LIMIT 20 OFFSET (page-1)*20`. Fine at this scale. Cursor pagination would change the API contract and React, so only if needed.

### Columns (`schema.sql` is the source of truth)

**NOT NULL:** `id`, `type`, `source_type`, `source`, `fetched_at` — values our own code always sets. **Everything else is nullable** — one table holds every post type (A1), so a column is only NOT NULL if *all* types have it. Missing values are stored as NULL, never `""` (see LESSONS).
| Column | Notes |
|---|---|
| `id` | `BIGSERIAL PRIMARY KEY` (A4) |
| `type` | Content kind: `text` / `video` / `image` — picks the React card |
| `source_type` | Provenance: `rss` / `youtube` / `llm` — attribution + mixing. Separate from `type` because LLM generation will produce both text and images. |
| `source` | e.g. `hard_times`, channel name |
| `title` | Nullable — images can have no caption. **Text posts must have one** (`CHECK (type <> 'text' OR title IS NOT NULL)`). React needs a no-title card. |
| `url` | `UNIQUE` (A5). NULL for generated posts |
| `author` | |
| `body` | NULL for Reductress, videos, images |
| `published_at` | Display only, not sorting |
| `fetched_at` | **Must** be set at insert — can't be reconstructed later |
| `feed_position` | Sort key, set by the reshuffle step (A2) |
| `video_id`, `channel_id`, `view_count`, `like_count`, `comment_count` | YouTube only |

### Supabase setup (Phase B — done 2026-11-15)
- Project `satire-feed`, region **`eu-west-1` (Ireland)** — kept deliberately (decided 2026-11-18); ~80–100 ms extra per query from Toronto, acceptable for now.
- Connection: **Connect → Direct → Session pooler**. Host `*.pooler.supabase.com`, port `5432`. Stored in `.env` as `DATABASE_URL` (gitignored).
- Password: letters + digits only (symbols break the URL). Can't be viewed later, only reset: Project Settings → Database.
- Free tier pauses inactive projects — restore from the dashboard; nothing is lost.
- Connection test: `helloworld.py` runs `SELECT version()`.
- After editing `.env`, **open a fresh terminal** (see LESSONS).

### Remaining build phases
**C — Schema:** write `CREATE TABLE posts` in **`schema.sql`** in the repo (version-controlled, rebuildable), run it in Supabase's SQL editor.
**D — Insert path:** Python script reads each normalized JSON and inserts with `ON CONFLICT (url) DO NOTHING`. `fetched_at` is filled by the DB default — don't send it. Things the script must handle:
- **Convert empty values (`""`) to `None`** before inserting, so they're stored as NULL (LESSONS: `""` vs NULL). Without this, `""` titles also slip past the title CHECK.
- **`ON CONFLICT` only covers UNIQUE conflicts.** A `CHECK` violation (e.g. a text post with no title) is an **error** that aborts the rest of the transaction. Decide: filter bad rows in Python first (DB check = safety net), or catch errors per row and log them.
**E — Verify:** row count matches item count · **run the insert twice, count must not change** (tests A5) · `published_at` came back as a timestamp, not a string.

## 7. TODO

**Now**
- [x] Phase C — write `schema.sql` (2026-11-18)
- [ ] Phase C — run it in Supabase
- [ ] Phase D — insert script
- [ ] Phase E — verify
- [ ] Check feed URLs for tracking params (`?utm_...`)
- [ ] Fix `.env` line 2 parse warning
- [ ] Regenerate `normalized_youtube_output.json` (30 videos)

**Next**
- [ ] Reshuffle step (feed ordering algorithm)
- [ ] Choose LLM API — blocks generation *and* the topic classifier
- [ ] Choose image-gen API
- [ ] LLM topic classifier (political/economic filter)
- [ ] Content-safety filter for YouTube **and** RSS
- [ ] FastAPI `GET /posts?page=N`, sorted by `feed_position`
- [ ] React infinite-scroll feed

**Housekeeping**
- [ ] Recreate the venv (its `pip.exe` points at the old folder path — see LESSONS)

**Done**
- [x] Platform research → pivot to generation; YouTube kept; RSS added (2026-09-19 / 09-23)
- [x] Content policy (2026-09-23)
- [x] RSS source research + shortlist (2026-09-23 / 10-01)
- [x] `fetch_rss.py` two-stage ingestion (2026-10-01)
- [x] `fetch_youtube.py` with normalize step
- [x] Database Phase A decisions (2026-10-02 → 11-15)
- [x] Database Phase B — Supabase connected (2026-11-15)
- [x] Git + GitHub repo `khushil-sketch/satire-feed` (2026-11-14)
