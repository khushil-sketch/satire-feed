# Build Log — AI-Generated Satire Feed

Running notes on what this project is, decisions made, why, and things left to do.
Newest entries at the top of each section.

## What this is (pivoted 2026-09-19, see below)

An Instagram-style infinite-scroll website showing:
- **Satire news text** — a mix of three sources (decided 2026-09-23, see below): (a) real satire articles aggregated via RSS, (b) original headlines/articles written by an LLM, (c) LLM-written articles that use RSS articles as inspiration/prompt input
- **AI-generated satire images** — generated via an image-gen API
- **AI-generated satire/meme videos** — sourced from YouTube (still open API, see platform findings below)
- **AI generated images from sourced from Instagram and the Web** 

Originally planned as an aggregator of *existing* content from Reddit/Instagram/TikTok/Facebook. Pivoted to *generation* after discovering every major platform now blocks hobby-scale content-discovery API access (see "Platform API findings"). Partially re-pivoted back toward aggregation on 2026-09-23 — RSS turned out not to be blocked the way social platform APIs are (see "RSS re-pivot" below).

## Platform API findings (2026) — why we pivoted

Checked each platform directly; this turned out to be a 2026-wide lockdown pattern, not a Reddit-specific fluke:

- **Reddit**: self-serve API app registration is closed. Every new API access request needs manual approval under Reddit's "Responsible Builder Policy," often with no response, skewing toward established commercial applicants. Confirmed directly — this is what blocked us first.
- **Instagram**: personal accounts aren't API-accessible at all. Even with a Business/Creator account, "Business Discovery" only reaches *other* public Business/Creator accounts (not random meme pages), and requires Meta App Review (2–4 weeks, demo videos per permission, business verification).
- **TikTok**: the Research API (the one covering content discovery) is restricted explicitly to academic/nonprofit researchers — commercial and hobbyist use is explicitly ineligible, no paid tier to buy into.
- **Facebook**: same Meta App Review system as Instagram; public content discovery access is a special grant given to select partners (journalism/research orgs), not obtainable by hobbyists.
- **YouTube**: unaffected — Data API v3 remains self-serve via Google Cloud Console, free tier available. This is why it's the one aggregation source we're keeping.

**Conclusion**: "aggregate content other people made on social platforms" is not buildable in a week in 2026 on any major platform. "Generate the content ourselves via LLM + image-gen APIs" sidesteps the entire problem, since we're calling a model API, not requesting access to someone else's platform data.

## RSS re-pivot (2026-09-23)

Question raised: does the "platform API lockdown" finding from 2026-09-19 also block pulling satire *news* content via RSS? Checked — **no**. RSS is a different mechanism than the Reddit/Instagram/TikTok/Facebook APIs that got locked down: those are platform APIs gating access to *other users'* content behind app review/business verification. RSS is a publisher-controlled syndication format — sites that publish an RSS feed are opting in to exactly this kind of pull. The Onion, Babylon Bee, Reductress, and dozens of other satire sites publish RSS feeds with no key or approval process required.

**Decision: do all three approaches for text content, not pick one.**
1. Aggregate real satire articles from RSS feeds
2. Generate original satire articles via LLM (as already planned)
3. Generate LLM satire articles using RSS articles as inspiration/prompt input

Note this only affects the *text* pipeline — RSS doesn't solve image or video sourcing, so YouTube (done) and image-gen (still TODO) are unaffected.

Still open: which specific RSS sources to use (researching now), how to store RSS-sourced posts alongside LLM-generated ones in a schema that keeps them clearly distinguishable (source = "rss" vs "llm-original" vs "llm-inspired", per the satire-vs-disinformation labeling requirement below), and whether to store full article text or just headline+link+excerpt for RSS items (may depend on feed's terms of use / what each feed actually provides in the XML).

## Content policy (decided 2026-09-23)

Two editorial rules that constrain both aggregated and generated content. These are *taste/positioning* choices, not legal requirements — political satire using real names is perfectly legal, we just don't want it here.

**Rule 1 — Topic scope.** In: culture, tech, sports, lifestyle, music, absurdist/surreal/fantastical. Out: political satire, economic satire.

**Rule 2 — No real people as subjects *of political or economic stories*.** Originally written as a blanket "no real names, no real events." Clarified same day, after that reading turned out to disqualify nearly the entire culture/tech/sports satire genre — those genres are structurally built on real referents (gaming satire needs Nintendo, music satire needs real bands, sports satire needs real athletes). The actual line:

| Case | Verdict |
|---|---|
| Real politicians/executives as subjects of fake political or economic reporting | **Out** — this is the believable-fake-news risk we actually care about |
| Real people as subjects in culture/tech/sports/music stories | Fine |
| Real brands/franchises in absurd scenarios ("Yoshi Held in Custody After Vanilla Lake Police Find Unregistered Red Turtle Shell in His Kart") | Fine |
| Fantastical tabloid content (vampires, aliens, Bat Boy) | Actively wanted |

**In practice Rule 2 collapses into Rule 1**: if the topic filter correctly excludes political and economic stories, the real-names concern disappears along with them. No separate named-entity screen needed.

**Filtering approach — one pass, not two (corrected 2026-10-07).**

**The LLM topic classifier does 100% of the work.** Classify title + body as political/economic or not. Reuses whichever LLM API gets chosen for generation. This is a *topic* question ("is this story about politics or the economy?"), not entity detection.

**The category-tag first pass has been removed from the plan — it was measured and found actively harmful**, not merely weak:
- 89% of RSS tags and 95% of YouTube tags appear **exactly once**. Not a taxonomy, just freeform keywords.
- The two sources share **1 tag out of 266 distinct values** (`'AI'`), so cross-source category filtering is impossible by construction.
- Some values aren't categories at all — `'Vol 62: Issue 39'` is The Onion's print issue number, `'htmain'` is a Hard Times internal marker.
- **The decisive finding:** a tag-based political filter would have flagged 17 of 57 RSS items, and nearly all were false positives — ClickHole tags its *entire output* `'News'`, so the filter would have wrongly deleted "I Found A Human Breast In The Trash", "Dolly Parton's Will…", and 11 other perfectly compliant absurdist articles. Worse than no filter.
- Genuinely topical tags barely exist: `Culture` (3), `Sports` (3), `Music` (2), `Entertainment` (2), `Rock` (1), `Technology` (1) — about 12 usable signals across 334 tag instances.

**Implication for source selection:** sites whose *entire premise* is political satire (Babylon Bee, The Beaverton, NewsThump, The Daily Mash) remain weak fits — filtering would strip the bulk of their feed, not a minority. Prefer sites that are natively culture/tech/sports/absurdist, where political items are the exception and the filter is cheap.

## RSS source shortlist (researched 2026-09-23)

Every feed below was fetched and inspected directly, not taken from a directory listing — several directory-listed feeds turned out to be dead or wrong. Assessed against the content policy above.

**Tier 1 — strong fits (active, low political share):**

| Site | Feed URL (post-redirect) | Focus | Feed gives you |
|---|---|---|---|
| ClickHole | `https://www.clickhole.com/feed/` | Absurdist general culture | **Full text** (~2,000 chars median). ⚠️ See NSFW note below. |
| Reductress | `https://reductress.com/feed/` | Lifestyle/culture, fictional subjects, zero politics | **Title + link only** — zero body text on all items |
| The Hard Times | `https://thehardtimes.net/feed/` | Music/punk/pop culture, daily | **Full text** (~2,900 chars median); usable tags (Music, Culture, Rock vs Blog) |
| The Betoota Advocate | `https://www.betootaadvocate.com/latest/rss/` | Australian; ~65% sport/culture/lifestyle, ~35% political | **Full text** (~2,250 chars median), but **12 of 15 items arrived untagged** |

**⚠️ ClickHole content warning (found 2026-10-01 on first real parse):** its actual output is considerably cruder than the headline sampling suggested — recent items include explicit sexual references, sex-offender and pornography jokes, and body-horror framing. For a public, unmoderated site this is a problem regardless of the topic filter. Either drop ClickHole or put it behind the content-safety filter before it reaches the feed. Its tags are also per-article jokes ("Watching Porn To Distract From Hunger", "Poverty Pete") rather than a taxonomy, so they're useless for filtering.

**Tier 2 — usable with caveats:**

| Site | Feed URL | Caveat |
|---|---|---|
| Weekly World News | `https://weeklyworldnews.com/feed/` | Purely fantastical (vampires, aliens) = ideal content fit, but publishes only ~monthly. Flavor source, not volume. |
| The Onion | `https://www.theonion.com/rss` | **Full article text** in feed (rare, valuable) and has Entertainment/Sports categories — but politics is a large share, so the filter does heavy lifting. |
| Hard Drive | `https://hard-drive.net/feed/` | Gaming/nerd culture = ideal topic, but stale since July 2026. Recheck before relying on it. |

**Rejected:**
- **SportsPickle** — domain sold; `sportspickle.com/feed/` 301-redirects to an unrelated game site. Sports satire is thin generally.
- **The Fauxy** — no RSS feed exists on the site at all.
- **Cracked** — returns HTTP 403 to non-browser requests.
- **The Daily WTF** (`https://feeds.feedburner.com/TheDailyWtf`) — active daily, but content is *real* submitted anecdotes with satirical framing, not fake news. Category mismatch.
- **McSweeney's Internet Tendency** (`https://mcsweeneysinternettendency.substack.com/feed`) — full text, but ~60% political and low volume.
- **Babylon Bee, The Beaverton, NewsThump, The Daily Mash** — political satire as core premise; filter would strip most of the feed.
- **Huzlers, World News Daily Report, National Report** — deceptive fake news designed to be mistaken for real reporting. Direct violation of the content policy.

### Practical findings that affect the ingestion script

1. **Don't guess feed URLs.** `/feed/` is a WordPress convention and failed on 4 of 5 sites tried. The reliable method is fetching the homepage and reading the `<link rel="alternate" type="application/rss+xml">` tag from the HTML head.
2. **Some sites block non-browser clients.** Cracked returns 403 without a browser-like `User-Agent` header. The script will need to set one.
3. **Feeds redirect, and not always somewhere good.** The Daily WTF redirects to FeedBurner (fine). SportsPickle redirects to a parked domain (dead). The script must follow redirects *and* sanity-check that what comes back is actually RSS from the expected publisher.
4. **Content depth is two tiers, not three** (corrected 2026-10-01 after parsing the feeds properly rather than eyeballing them). Four of five sources — ClickHole, Hard Times, Betoota, The Onion — deliver **full article text** in `content[0].value`, 1,300–2,900 chars median. Only Reductress is title-only, and it's title-only on *every* item. So the schema needs one nullable body field, and the frontend needs exactly two card layouts: with body and without. The earlier "summary + link" middle tier doesn't exist among the shortlisted sources.
5. **Category tags are unreliable as a first-pass filter.** Betoota sent 12 of 15 items with no tags at all, and ClickHole's tags are per-article jokes rather than a taxonomy. Only Hard Times and The Onion have tags worth filtering on. **Consequence: the LLM topic classifier is doing most of the work, not the cheap tag filter** — the two-pass plan in the content policy above was too optimistic about pass one.
6. **Feed URLs redirect; use the post-redirect URL.** Three of five shortlisted feeds 301-redirect (ClickHole → `www.`, Betoota → trailing slash, The Onion → `theonion.com/feed/`). Harmless, but storing the final URL skips a round trip per fetch.
7. **Profanity and explicit content vary a lot by source.** Betoota swears freely; ClickHole goes considerably further (see its warning above). The content-safety filter in system map item 8 was scoped to YouTube only — it now needs to cover RSS text too, and it's load-bearing, not a nice-to-have.
8. **Windows console mangles feed text on print.** Headlines full of curly quotes and em dashes display as `?` in the terminal because the console defaults to cp1252. The data itself is fine — it's a display-only artifact. Opening files with `encoding="utf-8"` explicitly is what keeps the *stored* data correct.

## Ingestion design logic (reference, written 2026-10-01)

Notes on how `[AI GEN] fetch_rss.py` is structured and why, for comparison when writing `fetch_rss.py`.

### Data flow

```
FEEDS dict (source name -> url)
  └─ fetch_all_feeds()        loops sources, handles the JSON cache
       └─ fetch_feed()        one HTTP fetch + parse, checks for failures
            └─ normalize_entry()   one article -> one flat dict
                 ├─ parse_published()    date tuple -> ISO 8601 string
                 ├─ extract_body()       full text, else summary, else ""
                 └─ extract_categories() tag objects -> list of strings
```

### Why it's split into those layers

Each function has one job, and the split follows where the *variance* is:

- **`normalize_entry`** is the important one. It's not feedparser usage at all — it's the point where five publishers' inconsistent output becomes one predictable shape. Everything downstream (filters, DB insert, API, React) then only ever deals with that one shape.
- **The three small helpers** exist because each handles a *different kind* of inconsistency: date formats, body-text location, tag structure. Keeping them separate means a surprise from one publisher is a one-line fix in one place.
- **`fetch_feed`** owns the per-source failure checks, because that's the only layer that knows about HTTP.
- **`fetch_all_feeds`** owns iteration and caching, and is where the source name gets attached to each item (needed for attribution, system map item 7).

**The normalized dict is effectively a first draft of the Postgres schema** — `source`, `source_type`, `title`, `url`, `author`, `published_at`, `body`, `categories`. Worth revising it deliberately rather than letting the schema fall out of this by accident.

### Alternatives considered

| Approach | Trade-off |
|---|---|
| **Normalize immediately** (what the reference does) | Downstream code only sees one clean shape. Cost: if you later need a field you didn't extract, you must refetch. |
| **Store raw, normalize later** (ELT) | Keeps every field in case the schema changes, and re-deriving costs no HTTP requests. Cheap to do: raw feedparser output *is* JSON-serializable (verified 2026-10-01 — `struct_time` subclasses `tuple`, so it dumps as an array). Only exception: a malformed feed adds a `bozo_exception` key holding an exception object, which needs dropping or `json.dump(..., default=str)`. |
| **Collect all entries first, then normalize in bulk** | Functionally identical to the reference, no real gain — and the source name has to be carried alongside each entry anyway, which is less tidy. |

**Efficiency is the wrong axis for this choice.** Every approach touches each entry exactly once, and 57 entries is trivial work; the five HTTP requests dominate the runtime completely. The real question is *when you commit to a schema* — early (simpler downstream) vs late (more flexible).

**The actual reason to normalize is downstream simplicity, not serialization.** Filters, the Postgres insert, FastAPI and React are all easier to write against one predictable shape than against five publishers' variations. (An earlier version of this note claimed raw output couldn't be stored as JSON — that was wrong, see the corrected table row above.)

### Known weakness in the reference version

`fetch_all_feeds()` caches the **normalized** output. So editing `normalize_entry` to add a field silently leaves a stale cache, and you have to delete `rss_output.json` and refetch all five feeds to see the change. Caching the *raw* parse instead would mean schema changes cost nothing to re-run. Worth fixing while the schema is still in flux.

## Open schema questions (raised 2026-10-01)

Two things to settle before writing the Postgres schema. Both are real design decisions, not details.

### 1. Four content types with genuinely different shapes

The feed mixes four kinds of post, and they don't share fields cleanly:

| Type | Has body text | Has media URL | Has original source | Has engagement data |
|---|---|---|---|---|
| RSS article | Yes (except Reductress) | No | Yes — must display it | No |
| LLM-generated article | Yes | No | No | No |
| YouTube video | No | Yes | Yes — must display it | Yes (views, likes) |
| AI-generated image | No | Yes | No | No |

Options: one `posts` table with nullable columns and a `type` discriminator (simple, some columns always null per row); separate tables per type (clean, but pagination across a mixed feed gets painful); or a hybrid with shared columns plus a JSON column for type-specific extras. **The one-table-with-nullables approach is probably right for v1** — the whole feed is one sorted stream, which is exactly what a single table serves well.

### 2. What is `score` for a post with no engagement data?

The plan says `GET /posts?page=N` sorted by score, but only YouTube items arrive with any engagement signal. RSS items and LLM-generated items have none, and the three sources' numbers aren't comparable anyway — a YouTube view count can't be ranked against nothing.

Possible approaches, undecided:
- **Sort by recency instead** (`published_at DESC`) and drop score for v1. Simplest, and an Instagram-style feed is chronological anyway.
- **Score = the site's own engagement** (on-site likes/views, already planned in system map item 2) rather than imported numbers. Starts at zero for everything, which is fair across sources, but means an empty site has no signal.
- **Interleave by source** to guarantee variety rather than ranking globally.

Worth deciding before the schema is written, since it determines whether `score` is a column at all.

## Database build plan (drafted 2026-10-01)

Five phases. Phase A is decisions only — the rest is mechanical once those are settled.

### Phase A — Decide these first (no code)

| # | Decision | Recommendation | Status |
|---|---|---|---|
| A1 | One `posts` table vs one per content type | **One table**, nullable columns, `type` discriminator. The feed is a single sorted stream, which is what one table serves best. | **decided 2026-10-02 — Option 1 for v1.** Measured first: RSS and YouTube share 8 columns, YouTube adds 5, RSS adds none. This is the "nulls approach" to ER subclasses (textbook 4.1.11, a topic CSC343 explicitly skips). Chosen because the dominant access pattern is "next 20 posts, newest first, any type" — one query, one index. Sticky via *code* that depends on the shape, not via the data. |
| A2 | Is `score` a column at all? / what does the feed sort by? | **No `score`. Sort by a precomputed `feed_position` integer**, assigned by an interleave algorithm. | **decided 2026-10-07 — see below.** The original recommendation (`published_at DESC`) was *measured and rejected*: RSS items are days old, YouTube search returns 1-3 year old videos, so chronological sort put all 10 videos at positions 58-67. No mixing at all. |
| A3 | How to store `categories` | **Don't store them at all.** No column, no array, no junction table. | **decided 2026-10-07 — dropped.** Measured: 89-95% of tags used exactly once, 1 shared tag out of 266 across sources, junk values, and a tag-based filter would have wrongly deleted 13 compliant articles. Removed from both normalize functions. **Nothing is permanently lost** — the raw files (`raw_rss_output.json`, `video_statistics.json`) retain every tag, so re-running stage 2 could bring them back. That safety net is exactly what the two-stage split was for. Note: tags arrive inside `snippet`/the feed XML regardless, so dropping them saves no API quota. |
| A4 | Primary key | **`BIGSERIAL`** auto-incrementing integer. UUIDs solve problems (distributed writers, hiding row counts) this project doesn't have. | **decided 2026-11-14 — surrogate `BIGSERIAL id`.** `url` rejected as primary key even though it's a candidate key: it's long (copied into every future foreign key, e.g. `likes`), and publishers can change it, while a PK must never change. `url` stays `UNIQUE` (A5) — uniqueness and identity are separate jobs. `BIGSERIAL` over `SERIAL` because widening a PK after other tables reference it is painful. |
| A5 | **What makes a post unique?** | **`UNIQUE` on `url`.** See the dedup note below — this one is load-bearing. | **decided 2026-11-14 — `UNIQUE (url)` + `ON CONFLICT (url) DO NOTHING`.** Catches exact repeats only (same RSS article, same YouTube video). *Semantic* duplicates — two different uploads/posts of the same meme or image — can't be caught by an equality check; deferred to a later AI dedup tool in code. Posts with `url` NULL insert freely (multiple NULLs allowed under UNIQUE) — accepted for now. Edited articles keep their first-fetched version — accepted, too minor to handle. Still to check: do feeds add tracking params (`?utm_...`) that would make one article look like two URLs? |
| A6 | How Python talks to Postgres | **`psycopg` + raw SQL.** Conventional, works with any Postgres, and writing the SQL yourself is the thing CSC343 is teaching. `supabase-py` would hide exactly what's worth learning. | **decided 2026-11-15 — `psycopg` (v3) + raw SQL.** Rejected `supabase-py` (hides SQL, talks HTTP not Postgres, locks every DB call to Supabase) and an ORM like SQLAlchemy (hides SQL, big extra layer). Switching hosts = changing `DATABASE_URL` only. Rule: always `%s` placeholders, never f-strings — SQL injection. |

### A2 in full — the feed ordering algorithm (decided 2026-10-07)

**Rule:** the feed is a random mix of RSS and YouTube items, with **at most 4 consecutive items of the same source type**. Within any run, the combination is a random permutation (2 rss + 1 youtube + 1 rss, etc.).

**Where it runs:** a separate step *after* database ingestion, reading **all** rows from Postgres — not in SQL, and not on the JSON files.
- Not SQL: "max 4 consecutive" depends on what's already been placed, so it's procedural. Not expressible without recursive CTE gymnastics. A genuine case of SQL being the wrong tool.
- Not the JSON files: reshuffling covers everything accumulated in the database, while the JSON only holds the latest fetch.

```
1. fetch + normalize                    -> JSON files
2. ingest JSON -> database              (feed_position NULL)
3. reshuffle: read all rows, interleave, UPDATE feed_position
```

Step 3 is cheap and re-runnable, so the algorithm can be tuned freely with no HTTP cost — same separation-of-concerns principle as the two-stage RSS fetch.

**Reshuffle policy:** recompute `feed_position` for every row on each cron run. Instant at this scale.

**Known constraint — the ratio requirement.** "Max 4 RSS in a row" means YouTube must be **≥20% of the feed**. Currently 14.9% (57 rss / 10 youtube), which is **not satisfiable** — 15 runs of RSS need 14 separators and only 10 videos exist, so the last 13 RSS items would tail off unbroken. Fix: raise YouTube `max_results` (API allows 50) or add a second search query. 20 videos gets to 26%. **Done (checked 2026-11-14):** `fetch_youtube.py` already requests 30 (~34%); `normalized_youtube_output.json` still holds the old 10-video run and needs regenerating. The algorithm also needs a defined fallback for a source running dry mid-feed — graceful degradation is fine, but deliberate.

**Known rough edge:** a reshuffle mid-scroll recreates the duplicate/skip problem for anyone paginating at that moment. Tolerable because cron runs are infrequent relative to a scroll session. Revisit if it shows up in practice.

**Pagination:** `ORDER BY feed_position LIMIT 20 OFFSET (page-1)*20`. `OFFSET` doesn't scale forever — the DB walks past every skipped row — but is fine at this scale. The alternative (keyset/cursor pagination) changes the API contract from page numbers to cursors, so migrating later touches React too.

**Columns this settles:** `feed_position` (sort key), `published_at` (stored for display, not sorting), `fetched_at` (**must** be written at insert — cannot be reconstructed afterwards).

**A5 deserves attention — it's the one that bites later.** Feeds are a sliding window of recent posts, so tomorrow's fetch of Hard Times returns most of the same 10 articles as today's. Without a uniqueness rule, every cron run re-inserts duplicates and the feed fills with repeats. The article URL is the natural key: unique per article, stable over time, and already captured in `normalize_entry`. A `UNIQUE` constraint on it plus `ON CONFLICT DO NOTHING` on insert makes re-runs idempotent — run the job ten times, get each article once.

### Phase B — Supabase setup (account work, no code)

1. Create a Supabase account and a new project. Note the region — pick one close to Toronto.
2. Copy the Postgres connection string from the project settings.
3. Add it to `.env` as e.g. `DATABASE_URL`, same pattern as `YOUTUBE_API_KEY`. **The connection string contains the database password** — `.env` is already gitignored, keep it that way.
4. `pip install psycopg[binary]`, add to `requirements.txt`.
5. Check the free tier's current inactivity policy — Supabase pauses idle free projects, which matters for a project worked on intermittently.

**Done 2026-11-15** — `helloworld.py` connects and prints `SELECT version()`. psycopg 3.3.9 pinned in `requirements.txt`. Lessons hit along the way:
- **Use the Session pooler string** (Connect → Direct → Session pooler; host `*.pooler.supabase.com:5432`). Direct connection is IPv6-only on many networks.
- **Remove the `[ ]`** around the password from Supabase's template — they're placeholders, not syntax.
- **`load_dotenv()` doesn't override variables already in the environment.** VS Code can inject `.env` into a terminal when it opens, so editing `.env` and re-running in the same terminal uses the stale value. Open a fresh terminal (or `load_dotenv(override=True)`).
- **`pip.exe` in the venv is broken** — the project folder moved after the venv was created, so the launcher points at the old path. Use `python -m pip`. Recreating the venv would fix it permanently.
- Project region is `eu-west-1` (Ireland), not Canada — undecided whether to recreate in Canada while the DB is still empty.

### Phase C — Create the schema

1. Write the `CREATE TABLE` DDL. Columns follow the `normalize_entry` dict plus the YouTube fields: `id`, `type`, `source`, `source_type`, `title`, `url` (UNIQUE), `author`, `body`, `published_at`, `fetched_at`, `feed_position`, plus the YouTube-only `video_id`, `channel_id`, `view_count`, `like_count`, `comment_count`. (No `categories` — see A3.)

**`type` and `source_type` are two separate columns** (decided 2026-10-07, both now emitted by the normalize functions). `source_type` is provenance — `rss` / `youtube` / `llm` — and drives attribution and filtering. `type` is content kind — `text` / `video` / `image` — and drives which React card renders. They map 1:1 today but stop doing so when LLM generation produces both text and images from a single source.
2. Run it — Supabase has a web SQL editor, so this needs no Python at all.
3. **Keep the DDL in a `schema.sql` file in the repo.** Version-controlled and reproducible; otherwise the schema exists only inside Supabase's web UI and can't be rebuilt or reviewed.

### Phase D — Write the insert path

1. Read `normalized_rss_output.json`, insert rows.
2. Use `ON CONFLICT (url) DO NOTHING` so re-runs are safe (per A5).
3. Then the same for the YouTube data — which needs its own normalize step first, since `youtube_api.py` currently prints rather than producing a normalized structure.

### Phase E — Verify

1. Query the row count back; confirm it matches the item count.
2. **Run the insert twice and confirm the count doesn't change.** That's the real test of A5.
3. Spot-check that `published_at` survived as a real timestamp, not a string.

## High-level system map

Four systems, talking only through defined interfaces:
1. **Generation/Ingestion** — scheduled job that (a) calls an LLM to generate satire headlines/articles, (b) calls an image-gen API for accompanying images, (c) calls YouTube Data API for satire/meme videos. Writes results to database. Does NOT run live per-visitor.
2. **Database** — stores generated/fetched posts (title, media url, source, score/timestamp) + later, the site's own engagement data (likes/views on-site).
3. **Backend API** — FastAPI, reads database, serves paginated JSON to frontend, handles infinite-scroll pagination + recording likes.
4. **Frontend** — React, renders the feed, calls backend API on scroll.

Plus, since this is a public site (not local-only):
5. **Deployment/hosting** — frontend, backend, and database each need a public host (separate services, not all on one machine).
6. **Scheduling in production** — a cron job (or equivalent) triggers generation/ingestion automatically once deployed.
7. **Attribution** — for YouTube content specifically, always store + display the original source link. Generated content is clearly labeled as AI-generated satire (not just an ethics nice-to-have — mattersfor not being mistaken for real news).
8. **Content safety filter** — still relevant for YouTube results (filter age-restricted/inappropriate results since site is public/unmoderated otherwise).

## Architecture decisions

- **Backend**: Python (FastAPI) — runs generation jobs, stores results, serves them as JSON to the frontend
- **Database**: Hosted Postgres (Supabase) — chosen over SQLite (site is public, needs a real server-backed DB) and over Firebase/Firestore.
  - Why Postgres over Firestore: same SQL model as SQLite so no new query paradigm to learn; `ORDER BY score LIMIT/OFFSET` maps directly onto infinite-scroll pagination, which is clunkier in Firestore's NoSQL query model; Firebase's main advantage (skip building a backend, frontend talks to DB directly) doesn't apply since a FastAPI backend is already planned.
- **Frontend**: React — chosen over plain HTML/CSS/JS despite that being the simpler learning path, because user wants the more realistic modern web dev experience
- **Content generation** (replaces Reddit aggregation): LLM API for satire text, image-gen API for satire images — decided 2026-09-19 after all social-platform aggregation options proved blocked. See "Platform API findings" above.
- **Image sourcing** (added 2026-11-15): AI image generation **plus** images sourced from Instagram and the web. Instagram was ruled out 2026-09-19 for API access (see "Platform API findings") — revisit that blocker when this gets built. Duplicate images across sources to be handled by a later AI dedup tool (see A5).
- **Video sourcing**: YouTube Data API v3 — only platform still offering self-serve API access; unaffected by the 2026 lockdown pattern seen elsewhere.

## Open questions / TODO

- [x] Decide whether YouTube API is in scope for v1 — **yes**, unaffected by platform lockdowns.
- [x] Decide on database — **hosted Postgres via Supabase**, not SQLite, not Firebase.
- [x] Reddit API blocked (Responsible Builder Policy, manual approval only) — **dropped Reddit entirely.**
- [x] Checked Instagram/TikTok/Facebook as Reddit alternatives — **all blocked for hobby-scale use, same conclusion as Reddit.**
- [x] Decided project direction given platform lockdowns — **pivot to generating satire ourselves (LLM + image-gen API)** instead of aggregating; YouTube kept for video content.
- [x] Write first Python script: YouTube API search + fetch video metadata — done 2026-09-23 (`youtube_api.py`), still needs the content-safety filter (item 8 below).
- [x] Re-checked whether RSS is blocked like the social platform APIs — **no**, RSS is publisher-opt-in syndication, not gated. Decided 2026-09-23 to do RSS aggregation + LLM generation + RSS-as-LLM-inspiration, all three, for text content. See "RSS re-pivot" above.
- [x] Researched and verified satire RSS sources — done 2026-10-01, 4 strong fits + 3 with caveats. See "RSS source shortlist" above.
- [x] RSS ingestion working — done 2026-10-01. Two-stage design (`raw_rss_output.json` → `normalized_rss_output.json`), 57 items across 5 feeds. Reference version in `[AI GEN] fetch_rss.py`.
- [ ] **Next up**: finish Phase A of the database build plan — A4 (primary key), A5 (uniqueness), A6 (psycopg vs supabase-py) are still open. A1–A3 are decided; the two "Open schema questions" were settled by A1 and A2. Then Phase B (Supabase setup).
- [ ] Choose LLM API for satire text generation (e.g. Claude, GPT) — not yet decided. Blocks *two* things: satire generation and the topic classifier.
- [ ] Choose image-gen API for satire images — not yet decided
- [ ] Create Supabase project + get Postgres connection string
- [x] Decided content policy 2026-09-23 — **culture/tech/sports/absurdist only; no political or economic satire.** Real names and real brands are fine outside those two topics. See "Content policy" above.
- [ ] Write RSS ingestion script (parse feeds, store articles)
- [ ] Build the content filters: category filter (RSS `<category>` tags) + LLM topic classifier for items the tags don't settle
- [ ] Add content safety filter to YouTube pipeline (filter age-restricted/inappropriate results — flagged in system map item 8, not yet built)
- [ ] Build FastAPI endpoint: GET /posts?page=N returning paginated posts sorted by `feed_position` (no `score` column — see A2)
- [ ] Build React infinite-scroll feed component

## Concepts glossary (as we hit them)

- **API**: a defined way for one program to ask another program for data, instead of scraping a webpage's HTML directly.
- **Satire vs disinformation**: satire is intentional comedic fake content (legal, this project); disinformation is fake content presented as real to deceive (not this project). Matters more now that we're generating content, not just aggregating — needs clear "satire" labeling on the site.
- **FastAPI**: Python framework for building the backend/API — listens for requests like `GET /posts?page=2`, fetches from the database, returns JSON.
- **App Review (Meta/TikTok)**: a manual approval process platforms require before granting API access beyond your own test account — commonly 2-4+ weeks, sometimes restricted to specific applicant types (e.g. TikTok Research API = academic only). The reason Reddit/Instagram/TikTok/Facebook were all ruled out for this project's timeline.

## Timeline estimate (v1)

Logged 2026-09-18 (pre-pivot): ~3–6 focused days for v1, fitting a one-week cadence if a few hours/day are available. Biggest risk was flagged as deployment, not coding — that part of the estimate still holds. Pivot to generation-based content (2026-09-19) removes Reddit OAuth complexity but adds LLM/image-gen API integration — net timeline impact still roughly similar, to be revisited once generation APIs are chosen.

## Future ideas (v2+, not in scope for v1)

Explored out of curiosity, not committed to:
- **RAG-powered semantic search** (best fit) — embed post text, store in Chroma, let users search posts by meaning instead of keyword match. Natural v2 addition, ~1–2 extra days.
- **Agent framework for autonomous discovery** — an agent that decides what satire topics/prompts to generate that week. Adds a few days; needs guardrails.
- **Prompt engineering (eval/versioning/A-B testing)** — now directly relevant since generation is core to v1 (not just an add-on) — worth setting up once the LLM API choice is made, to compare prompt variations for funniness.
- **Fine-tuning (LoRA/QLoRA/PEFT)** — weakest fit; would need a labeled "what's funny" dataset plus GPU access. Skipping.
