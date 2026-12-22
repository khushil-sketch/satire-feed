# Satire Feed — Notes

## How to use this file
[↑ Back to contents](#contents)

- This file holds **the full context behind every decision** in [REFERENCE.md](REFERENCE.md): why each choice was made, which options were rejected, and what happened while building each part.
- Sections §1 to §9 have the same numbers and titles as REFERENCE.md, so a one-line decision there has its explanation in the matching section here.
- §10 to §12 cover things REFERENCE doesn't need: the project's history, future ideas, and the original time estimate.
- [LEARNING.md](LEARNING.md) holds what the project has taught: **general programming ideas** (Python tooling, the web, JavaScript, React; §1–5), each explained once, and **mistakes and wrong assumptions** written up in depth (§6–11). This file links there rather than explaining or repeating them.
- Technical terms are explained the first time they appear. The glossary for all the docs is at the end of [LEARNING.md](LEARNING.md#glossary).

## Contents
- [How to use this file](#how-to-use-this-file)
- [1. What the project is](#1-what-the-project-is)
  - [Why the content comes from three kinds of source](#why-the-content-comes-from-three-kinds-of-source)
  - [The three kinds of text post](#the-three-kinds-of-text-post)
  - [Why everything is labeled](#why-everything-is-labeled)
- [2. Architecture](#2-architecture)
  - [Why the system is split into separate parts](#why-the-system-is-split-into-separate-parts)
  - [What each part does, in more detail](#what-each-part-does-in-more-detail)
  - [Why each technology was chosen](#why-each-technology-was-chosen)
- [3. Content policy](#3-content-policy)
  - [These are taste choices, not legal rules](#these-are-taste-choices-not-legal-rules)
  - [How Rule 2 (real people) changed](#how-rule-2-real-people-changed)
  - [Why filtering uses an LLM](#why-filtering-uses-an-llm)
  - [Why category tags aren't used for filtering](#why-category-tags-arent-used-for-filtering)
  - [Why we prefer non-political satire sites](#why-we-prefer-non-political-satire-sites)
- [4. Sources](#4-sources)
  - [What RSS is, and why it isn't blocked like social platforms](#what-rss-is-and-why-it-isnt-blocked-like-social-platforms)
  - [Why social platforms were ruled out (researched September 2026)](#why-social-platforms-were-ruled-out-researched-september-2026)
  - [How the RSS sources were chosen (researched 2026-09-23 and 2026-10-01)](#how-the-rss-sources-were-chosen-researched-2026-09-23-and-2026-10-01)
  - [Why the RSS reading rules exist](#why-the-rss-reading-rules-exist)
  - [Why article text comes in only two shapes](#why-article-text-comes-in-only-two-shapes)
  - [YouTube details](#youtube-details)
  - [Images (not built yet)](#images-not-built-yet)
- [5. Pipeline](#5-pipeline)
  - [What "normalize" means here](#what-normalize-means-here)
  - [Why fetching is split into two stages](#why-fetching-is-split-into-two-stages)
  - [How the RSS script is organized](#how-the-rss-script-is-organized)
  - [Options considered for when to normalize](#options-considered-for-when-to-normalize)
  - [Why generated files aren't in Git](#why-generated-files-arent-in-git)
- [6. Database](#6-database)
  - [How the design questions started (2026-10-01)](#how-the-design-questions-started-2026-10-01)
  - [A1 — One table for all posts (decided 2026-10-02)](#a1--one-table-for-all-posts-decided-2026-10-02)
  - [A2 — How the feed is ordered (decided 2026-10-07)](#a2--how-the-feed-is-ordered-decided-2026-10-07)
  - [A3 — Category tags are not stored (decided 2026-10-07)](#a3--category-tags-are-not-stored-decided-2026-10-07)
  - [A4 — The primary key (decided 2026-11-14)](#a4--the-primary-key-decided-2026-11-14)
  - [A5 — No duplicate posts (decided 2026-11-14)](#a5--no-duplicate-posts-decided-2026-11-14)
  - [A6 — How Python talks to the database (decided 2026-11-15)](#a6--how-python-talks-to-the-database-decided-2026-11-15)
  - [Where Supabase fits, given we chose psycopg](#where-supabase-fits-given-we-chose-psycopg)
  - [Columns in detail (decided 2026-11-18)](#columns-in-detail-decided-2026-11-18)
  - [Supabase setup in detail (Phase B, 2026-11-15)](#supabase-setup-in-detail-phase-b-2026-11-15)
  - [Phase C — why the schema is a file](#phase-c--why-the-schema-is-a-file)
  - [Phase D — the insert script in detail](#phase-d--the-insert-script-in-detail)
  - [Phase D — questions that came up while writing it (2026-11-24 to 11-26)](#phase-d--questions-that-came-up-while-writing-it-2026-11-24-to-11-26)
  - [Phase E — questions that came up (2026-11-27)](#phase-e--questions-that-came-up-2026-11-27)
  - [Phase E — results (2026-11-27)](#phase-e--results-2026-11-27)
  - [Phase E — why these checks](#phase-e--why-these-checks)
- [7. Feed ordering (reshuffle)](#7-feed-ordering-reshuffle)
  - [Reshuffle — the feed ordering rule (decided 2026-10-07)](#reshuffle--the-feed-ordering-rule-decided-2026-10-07)
  - [Reshuffle — the algorithm (decided 2026-11-27 to 11-28)](#reshuffle--the-algorithm-decided-2026-11-27-to-11-28)
  - [Reshuffle — the script plan (`reshuffle.py`, planned 2026-11-28)](#reshuffle--the-script-plan-reshufflepy-planned-2026-11-28)
  - [Reshuffle — questions that came up while writing it (2026-11-28)](#reshuffle--questions-that-came-up-while-writing-it-2026-11-28)
- [8. Backend](#8-backend)
  - [Backend — what FastAPI is and the plan (2026-12-07)](#backend--what-fastapi-is-and-the-plan-2026-12-07)
  - [Backend — setup and environment problems (2026-12-07)](#backend--setup-and-environment-problems-2026-12-07)
  - [Backend — the `/posts` endpoint (2026-12-07)](#backend--the-posts-endpoint-2026-12-07)
  - [Backend — CORS (added 2026-12-10)](#backend--cors-added-2026-12-10)
- [9. Frontend](#9-frontend)
  - [Frontend — tools and setup (2026-12-07)](#frontend--tools-and-setup-2026-12-07)
  - [Frontend — how the frontend and backend connect (2026-12-07)](#frontend--how-the-frontend-and-backend-connect-2026-12-07)
  - [Frontend — the plan and how it's being built (2026-12-07 to 12-15)](#frontend--the-plan-and-how-its-being-built-2026-12-07-to-12-15)
  - [Frontend — the feed's logic, from vanilla JS to React (2026-12-08 to 12-09)](#frontend--the-feeds-logic-from-vanilla-js-to-react-2026-12-08-to-12-09)
  - [`App.jsx` — foundation (2026-12-09 to 12-10)](#appjsx--foundation-2026-12-09-to-12-10)
  - [`App.jsx` — tree 1: getting page 1 into `posts` (2026-12-10 to 12-12)](#appjsx--tree-1-getting-page-1-into-posts-2026-12-10-to-12-12)
  - [`App.jsx` — tree 2: the Load more button (2026-12-12 to 12-15)](#appjsx--tree-2-the-load-more-button-2026-12-12-to-12-15)
  - [`App.jsx` — `PostCard`, styling and infinite scroll (2026-12-16)](#appjsx--postcard-styling-and-infinite-scroll-2026-12-16)
- [10. Project history](#10-project-history)
- [11. Future ideas](#11-future-ideas)
- [12. Timeline estimate](#12-timeline-estimate)

---

## 1. What the project is
[↑ Back to contents](#contents)

### Why the content comes from three kinds of source
[↑ Back to contents](#contents)
- The original plan was to **aggregate** existing posts, meaning to collect them from Reddit, Instagram, TikTok and Facebook.
- That turned out to be impossible for a hobby project in 2026, because every one of those platforms blocks this kind of access (see §4, "Why social platforms were ruled out").
- So the plan changed to **generating** satire ourselves with an **LLM** (a large language model, an AI that writes text, such as Claude or GPT) and an AI image generator.
- Later we found that satire websites publish **RSS feeds**, which programs are allowed to read freely (see §4). So real satire articles came back into the plan.
- YouTube was kept for videos throughout, because its API is still open to hobby projects.

### The three kinds of text post
[↑ Back to contents](#contents)
- **Real articles** taken from satire websites' RSS feeds.
- **Original articles** written entirely by an LLM.
- **Inspired articles**, where the LLM writes a new article using an RSS article as its starting idea.
- We decided to do all three instead of choosing one, because they work well together. The RSS articles also give the LLM examples of the style we want.

### Why everything is labeled
[↑ Back to contents](#contents)
- **Satire** is fake content written to be funny, and everyone is meant to know it's fake. That's legal, and it's what this project is.
- **Disinformation** is fake content presented as real, in order to deceive people. That's what this project must never look like.
- Because the site generates fake news stories, a post shown without context could be mistaken for real news. Clear "satire" and "AI-generated" labels prevent that.

## 2. Architecture
[↑ Back to contents](#contents)

### Why the system is split into separate parts
[↑ Back to contents](#contents)
- Each part (ingestion, database, backend, frontend) only talks to the others in defined ways.
- That means each part can be built, tested and changed on its own. For example, the ingestion scripts can be rewritten without touching the website.

### What each part does, in more detail
[↑ Back to contents](#contents)
- **Ingestion** runs on a schedule, for example every few hours, rather than whenever someone visits.
  - Why: fetching feeds and calling AI services is slow and costs money or quota. Doing it once per schedule and saving the results means visitors just read from the database, which is fast.
- **The backend** is the middle layer between the website and the database.
  - A visitor's browser never talks to the database directly. It asks the backend something like `GET /posts?page=2`, and the backend runs the database query and returns the posts as **JSON** (a simple text format for data that both Python and JavaScript can read).
  - Keeping the database behind the backend means the database password never has to be sent to visitors' browsers.
- **The frontend** runs in the visitor's browser and asks the backend for the next page of posts as they scroll.

### Why each technology was chosen
[↑ Back to contents](#contents)
- **Postgres, hosted (not SQLite):**
  - **SQLite** is a database stored as a single file on your own computer. It's great for learning, but a public website needs its database online all the time, even when your laptop is off.
  - **Postgres** is a full database server, and it uses the same SQL you're learning in CSC343.
- **Postgres rather than Firebase/Firestore:**
  - Firestore is a **NoSQL** database, meaning it doesn't use SQL tables and queries. Learning it would be a whole separate way of thinking about data.
  - SQL's `LIMIT` and `OFFSET` map directly onto "give me the next 20 posts", which is exactly what infinite scroll needs. Doing the same in Firestore is clumsier.
  - Firebase's main selling point is that the website can talk to the database directly, with no backend. We're building a backend anyway, so that advantage doesn't apply.
- **Supabase as the host:**
  - Postgres is a program that has to run on a server that's always on. Supabase is a company that runs that server for us, with a free tier.
  - We only use Supabase as "a Postgres server on the internet". We don't use its extra features (its own API, login system, or file storage). This keeps us free to move to another host later.
- **React rather than plain HTML and JavaScript:**
  - Plain HTML/JavaScript would be simpler to learn.
  - React was chosen on purpose, because it's how most real websites are built today, and the goal is a realistic modern web development experience.
- **FastAPI for the backend:** it's a widely used Python library, and the rest of the project is already in Python.

## 3. Content policy
[↑ Back to contents](#contents)

### These are taste choices, not legal rules
[↑ Back to contents](#contents)
- Political satire using real names is legal. We simply don't want it on this site.
- The reasons are about what kind of site this is: fun, culture-focused satire, not political commentary, and nothing that could pass as believable fake news about real politics.

### How Rule 2 (real people) changed
[↑ Back to contents](#contents)
- The first version said "no real names and no real events" at all.
- That turned out to rule out almost all culture, tech and sports satire, because those genres depend on real things. Gaming satire needs Nintendo, music satire needs real bands, and sports satire needs real athletes.
- So the rule was narrowed: real people are only off-limits as the **subject of a political or economic story**.
- In practice, once political and economic stories are filtered out by Rule 1, Rule 2 has nothing left to catch.
- More detail: LEARNING → "Content policy 'no real names' was too broad".

### Why filtering uses an LLM
[↑ Back to contents](#contents)
- The question we need answered is about **topic**: "Is this story about politics or the economy?"
- Answering that requires actually understanding the article, which an LLM can do.
- A simpler approach would be to look for the names of politicians, but that's both too strict (it would block a harmless story that mentions a politician in passing) and too loose (it would miss political stories that name nobody).
- The same LLM service will also write the AI-generated articles, so choosing it unblocks both jobs.

### Why category tags aren't used for filtering
[↑ Back to contents](#contents)
- RSS articles come with "category" tags chosen by each website, such as `News` or `Music`.
- The original plan was a cheap first pass: drop anything tagged as political, and send only the rest to the LLM.
- When we measured the tags on real data, they were useless or worse:
  - Most tags were used only once.
  - The different sites shared almost no tags.
  - ClickHole tags **every** article `News`, so a tag filter would have deleted 13 perfectly good absurd articles.
- Full numbers and reasoning: LEARNING → "Tag-based political filter would have deleted good articles".

### Why we prefer non-political satire sites
[↑ Back to contents](#contents)
- If a site's whole identity is political satire, the filter would remove most of its articles, so including it adds little.
- If a site mostly writes about culture, the filter only has to remove the occasional political piece.

## 4. Sources
[↑ Back to contents](#contents)

### What RSS is, and why it isn't blocked like social platforms
[↑ Back to contents](#contents)
- **RSS** is a standard format that websites use to publish a list of their latest articles, in a form programs can read.
- A website that publishes an RSS feed is deliberately inviting programs to read it. That's the whole purpose of a feed.
- Social platforms are different. Their **APIs** (the official ways for programs to request their data) give access to *other users'* posts, and in 2026 they all require a manual approval process.
- So the platform lockdown described below doesn't affect RSS at all.

### Why social platforms were ruled out (researched September 2026)
[↑ Back to contents](#contents)
- Each platform was checked directly. The same pattern showed up everywhere, so it wasn't just one platform's policy.
- **Reddit:** you can no longer just sign up for API access. Every request needs manual approval under Reddit's "Responsible Builder Policy", which often gets no reply and favours established companies. This was the first one that blocked us.
- **Instagram:** personal accounts can't use the API at all. Business accounts can only see other business accounts, and only after **Meta App Review**, a manual approval process that takes 2–4 weeks and requires demo videos and business verification.
- **TikTok:** its Research API, the one that allows searching content, is only available to academic and nonprofit researchers. There's no paid option.
- **Facebook:** it uses the same Meta App Review as Instagram, and access to public content is a special grant given only to selected partners.
- **YouTube:** unaffected. Anyone can get an API key from Google Cloud Console, with a free daily quota.
- **Conclusion:** collecting other people's posts from social platforms isn't possible for a hobby project in 2026. Generating content with AI avoids the problem entirely, because calling an AI service doesn't require access to anyone's platform data.
- ⚠️ This matters again now that Instagram is back in the plan for images. That problem will need solving before image sourcing can be built.

### How the RSS sources were chosen (researched 2026-09-23 and 2026-10-01)
[↑ Back to contents](#contents)
- Every feed was downloaded and read directly, rather than trusting online lists of feeds, because several feeds in those lists turned out to be dead or wrong.
- Each source was judged against the content policy in §3.
- **The five sources in use:**
  - **ClickHole** writes absurd general-culture satire. Its headlines looked clean, but the full articles turned out to contain explicit sexual jokes and body horror. It stays in only if the content safety filter handles it. (LEARNING → "ClickHole cruder than its headlines suggested".)
  - **Reductress** writes lifestyle and culture satire with fictional subjects and no politics at all. Its feed only gives the title and link for every article, never the text.
  - **The Hard Times** writes music, punk and pop-culture satire, and publishes daily. It gives the full article text.
  - **The Betoota Advocate** is Australian, and mostly writes about sport, culture and lifestyle. About 35% of it is political, it swears a lot, and most of its articles come with no tags.
  - **The Onion** gives the full article text, which is rare and valuable, but a large share of its articles are political. It was originally a "maybe" for that reason, and is now in use because the topic filter will handle the political ones.
- **Possible future sources:**
  - **Weekly World News** (`https://weeklyworldnews.com/feed/`) publishes purely fantastical stories about vampires and aliens, which is a perfect fit. But it only publishes about once a month, so it would add flavour rather than volume.
  - **Hard Drive** (`https://hard-drive.net/feed/`) writes gaming satire, which is an ideal topic, but it hadn't posted since July 2026. Check again before using it.
- **Rejected sources:**
  - **SportsPickle:** its domain was sold, and its feed now redirects to an unrelated game website.
  - **The Fauxy:** it has no RSS feed.
  - **Cracked:** it refuses requests from programs (it returns error 403).
  - **The Daily WTF:** its stories are real anecdotes told in a funny way, not fake news.
  - **McSweeney's Internet Tendency:** about 60% political, and it publishes rarely.
  - **The Babylon Bee, The Beaverton, NewsThump, The Daily Mash:** political satire is their whole identity, so the filter would remove most of their feed.
  - **Huzlers, World News Daily Report, National Report:** these publish fake news designed to fool people into thinking it's real. That's exactly what the content policy forbids.

### Why the RSS reading rules exist
[↑ Back to contents](#contents)
- **Don't guess feed addresses.** Adding `/feed/` to a website's address is a convention of one particular blogging system (WordPress), and it failed on 4 of 5 sites. The reliable method is to open the site's homepage and read the `<link rel="alternate" type="application/rss+xml">` tag, which every site with a feed includes to point at it.
- **Send a User-Agent header.** A **header** is extra information sent along with a web request. The **User-Agent** header names the program making the request. Some sites (Cracked, for example) refuse requests that don't include one, because they look like bad bots.
- **Check where redirects lead.** A **redirect** is when a website says "this has moved, go here instead." Three of our five feeds redirect harmlessly, for example from `clickhole.com` to `www.clickhole.com`. But SportsPickle's feed now redirects to an unrelated game website, so the script must check that what comes back is really the expected feed. Storing the final address also saves an extra request each time.
- **Use `encoding="utf-8"`.** An **encoding** is the rule for turning characters into bytes in a file. Windows defaults to an older encoding (cp1252) that can't handle every character. Saying `utf-8` explicitly makes sure curly quotes and dashes are saved correctly. (LEARNING → "Console shows `?` for curly quotes and dashes".)

### Why article text comes in only two shapes
[↑ Back to contents](#contents)
- We expected three levels: the full article, a short summary plus a link, or the title only.
- When we properly parsed the feeds with code, 4 of 5 sources gave the full article, and Reductress gave the title only. Nobody gave a summary.
- This is why the database has just one `body` column that's allowed to be empty, and why the website needs only two card designs. (LEARNING → "'Three tiers' of content depth".)

### YouTube details
[↑ Back to contents](#contents)
- **Why 30 videos per run:** the feed's mixing rule (§7) says no more than 4 articles in a row. That only works if at least 1 post in 5 (20%) is a video. With about 57 articles, 30 videos gives about 34%, which is comfortably enough. With the original 10 videos it was only 15%, which didn't work. (LEARNING → "YouTube share too low for the mixing rule".)
- **Quota:** YouTube gives each project 10,000 free **quota units** per day. A search costs 100 units, and fetching the statistics for up to 50 videos costs 1. So one run costs about 101 units, and we could run it about 99 times a day.
- **Why the search query is fixed for now:** "AI generated dog memes" was a starting point for testing. More queries can be added later to get more variety.

### Images (not built yet)
[↑ Back to contents](#contents)
- AI-generated images will come from an image-generation service, which hasn't been chosen.
- Images from Instagram and the web were added to the plan on 2026-11-15.
- Instagram's API is closed to hobby projects (see "Why social platforms were ruled out" above), so this needs a different approach before it can be built.
- The same meme can appear from two different sources with two different addresses. Our duplicate rule (A5 in §6) only catches identical addresses, so catching these needs a smarter tool, planned for later (§8).

## 5. Pipeline
[↑ Back to contents](#contents)

### What "normalize" means here
[↑ Back to contents](#contents)
- Each of the five websites formats its feed a bit differently. For example, dates are written in different ways, and the article text is stored in different places.
- **Normalizing** means converting all of them into one consistent shape: one simple dictionary per post, with the same keys every time.
- After this step, nothing further down the pipeline (the database insert, the backend, the website) ever needs to know which website a post came from.
- This is not the same as *database* normalization in CSC343, which is about splitting tables to avoid repeated data.

### Why fetching is split into two stages
[↑ Back to contents](#contents)
- **Stage 1** downloads the feed and saves the raw response to a file. This is the slow, expensive part, because it uses the internet (and, for YouTube, uses quota).
- **Stage 2** reads that saved file and normalizes it. This is fast, free, and runs every time.
- **Caching** means saving the result of an expensive step so it can be reused instead of repeated.
- Why this split is useful:
  - You can change how posts are normalized as often as you like without downloading anything again.
  - If the normalize step drops a field we later decide we want, such as tags, it's still in the raw file and can be recovered.
- The first version of the script cached the **normalized** output instead. That meant changes to the normalize step silently had no effect, because the old cached result kept being reused. (LEARNING → "Stale cache of normalized output".)

### How the RSS script is organized
[↑ Back to contents](#contents)
These notes come from studying the reference version, `[AI GEN] fetch_rss.py`, before writing `fetch_rss.py`.

```
FEEDS dict (source name -> url)
  └─ fetch_all_feeds()        loops over the sources, handles the cache
       └─ fetch_feed()        downloads and parses one feed, checks for failures
            └─ normalize_entry()   turns one article into one flat dict
                 ├─ parse_published()    turns the date into a standard text format
                 └─ extract_body()       gets the full text, else the summary, else ""
```

- Each function has one job.
- The functions are split where the websites differ. Each small helper handles one kind of difference (dates, article text), so if one website does something unexpected, the fix is one line in one place.
- `fetch_feed` is the only function that deals with the internet, so it's the one that checks for download failures.
- `fetch_all_feeds` attaches the source name to every post, which is needed so the website can credit the original site.

### Options considered for when to normalize
[↑ Back to contents](#contents)
- **Normalize immediately, and only keep the clean version.** Simple, but if you later want a field you didn't keep, you have to download everything again.
- **Keep the raw version and normalize from it** (what `fetch_rss.py` does now). Nothing is lost, and re-normalizing costs nothing.
- **Collect everything first, then normalize it all at once.** No real benefit over normalizing as you go.
- Speed wasn't the deciding factor. Every option handles each article once, and downloading the five feeds takes far longer than processing them. The real question was when to commit to a fixed format: early (simpler) or late (more flexible).

### Why generated files aren't in Git
[↑ Back to contents](#contents)
- The `*_output.json` files are created by running the scripts, so they can always be recreated.
- They change on every run, which would fill the Git history with noise.
- They contain other people's articles, which shouldn't be published in a public repository.

## 6. Database
[↑ Back to contents](#contents)

### How the design questions started (2026-10-01)
[↑ Back to contents](#contents)
- The feed mixes four kinds of post, and they don't all have the same information:

| Kind of post | Has article text | Has an image or video | Links to an original | Has views/likes |
|---|---|---|---|---|
| RSS article | Yes (except Reductress) | No | Yes | No |
| AI-written article | Yes | No | No | No |
| YouTube video | No | Yes | Yes | Yes |
| AI image | No | Yes | No | No |

- That raised two questions: how to store four different shapes in a database (answered by A1), and how to sort a feed when only videos have popularity numbers (answered by A2).

### A1 — One table for all posts (decided 2026-10-02)
[↑ Back to contents](#contents)
- **The options were:**
  - One table, with columns left empty when they don't apply. **(Chosen.)**
  - A separate table for each kind of post.
  - One table with the shared columns, plus one column holding the extra information in JSON format.
- **Why one table won:**
  - The website's main question is always "give me the next 20 posts, of any kind, in feed order."
  - With one table, that's a single simple query.
  - With separate tables, every page load would have to combine several tables and sort them together, which is much more complicated.
- **What we measured first:** RSS posts and YouTube posts share 8 columns. YouTube adds 5 of its own. RSS adds none. So the amount of empty space is small.
- **The cost:** the database can't easily enforce rules that apply to only one kind of post, such as "every video must have a `video_id`." (See "Columns" below.)
- **The CSC343 link:** this is called the "nulls approach" to subclasses (textbook §4.1.11). The course skips this section, but it's the standard way to store several related kinds of thing in one table.

### A2 — How the feed is ordered (decided 2026-10-07)
[↑ Back to contents](#contents)
- **The first idea was to sort by date, newest first.** It's simple, and it's how Instagram works.
- **We measured it, and it failed.** RSS articles are a few days old, but YouTube search returns videos that are 1 to 3 years old. Sorted by date, all 10 videos landed at positions 58 to 67, the very bottom of the feed. (LEARNING → "Sorting the feed by `published_at`".)
- **A popularity score didn't work either.** Only YouTube videos come with numbers (views, likes). Articles have none, so there's nothing to compare them by.
- **Ranking by likes on our own site** would be fair to every source, but a brand-new site has no likes yet, so it would give no ordering at all.
- **The chosen approach** is to mix the sources deliberately (see §7) and store each post's position in a `feed_position` column.
- **Why the position is stored instead of calculated on each request:**
  - Infinite scroll loads the feed one page at a time, so the order has to stay the same between page 1 and page 2.
  - If the posts were shuffled again on every request (for example with SQL's `ORDER BY random()`), page 2 would repeat some posts from page 1 and skip others.

### A3 — Category tags are not stored (decided 2026-10-07)
[↑ Back to contents](#contents)
- The original plan stored each article's tags in a `categories` column.
- Measurements showed the tags weren't useful for anything:
  - 89% of RSS tags and 95% of YouTube tags were used exactly once.
  - Across all sources, only 1 tag out of 266 appeared on more than one site.
  - Some tags were junk, for example The Onion's print issue number (`Vol 62: Issue 39`).
- Not storing them loses nothing, because they're still in the raw JSON files.
- Dropping them doesn't save any YouTube quota, because they arrive in the same response as the data we do keep.

### A4 — The primary key (decided 2026-11-14)
[↑ Back to contents](#contents)
- **What a primary key is:** the column that identifies each row. No two rows can share a value, it can never be empty, and it should never change. Anything that needs to point at a specific post uses it. For example, the API might ask for "post #42", and a future `likes` table would record "this like belongs to post #42".
- **Natural key or surrogate key?**
  - A **natural key** is a value the data already has. For posts, that's the `url`, since every article has its own.
  - A **surrogate key** is a new number made up purely to identify rows, with no other meaning (1, 2, 3…).
  - We chose a surrogate key, `id`.
- **Why not use the `url`, even though it's unique:**
  - Future tables will copy the post's key into every one of their rows. Copying a short number is better than copying a 100-character web address.
  - Websites sometimes change their addresses, for example by renaming a page. A primary key must never change, because everything pointing at it would break.
  - AI-generated posts have no `url` at all.
  - So `url` still has to be unique (that's A5), but it isn't the primary key. Uniqueness and identity are two different jobs.
- **Why `BIGSERIAL`:**
  - `SERIAL` and `BIGSERIAL` both mean "a number that Postgres fills in automatically, counting up."
  - `SERIAL` goes up to about 2.1 billion. `BIGSERIAL` goes up to about 9 quintillion and costs 4 extra bytes per row.
  - Making the key bigger later, after other tables point at it, means changing all of those tables too. Choosing the big one now costs nothing.
  - (`BIGSERIAL` is Postgres shorthand. Standard SQL writes the same thing as `BIGINT GENERATED ALWAYS AS IDENTITY`.)
- **Why not a UUID:**
  - A **UUID** is a long random identifier, like `a3f1c9e2-7b4d-4e8a-9c21-5f0d3b6e8a17`. It's so random that separate computers can create them without ever producing the same one.
  - That's useful when many computers create rows at the same time without coordinating, or when you want to hide how many rows exist (an address like `/posts/42` hints that there are about 42 posts).
  - Neither applies here. We have one script writing to one database, and the feed shows every post publicly anyway.

### A5 — No duplicate posts (decided 2026-11-14)
[↑ Back to contents](#contents)
- **The problem:**
  - An RSS feed always shows the site's latest 10 or so articles. Each new article pushes the oldest one off the list.
  - So each time ingestion runs, most of the articles are ones we already have.
  - For example: on Monday we store articles 1 to 10. On Tuesday the feed shows articles 3 to 12, and without a rule we'd store articles 3 to 10 a second time.
  - The `id` from A4 doesn't help, because each copy would get a new `id`. The database would see them as different posts.
- **Part 1, `UNIQUE (url)`:** a rule on the table saying no two rows can have the same `url`. The database refuses to store a duplicate.
- **Part 2, `ON CONFLICT (url) DO NOTHING`:** added to the insert statement. When a post's `url` is already in the table, skip it quietly.
- **Why both parts are needed:**
  - `UNIQUE` on its own refuses the duplicate by raising an **error**.
  - The insert script runs all its inserts inside one **transaction**: a group of database changes that are saved together or not at all. Once any statement in a transaction fails, Postgres refuses everything else in it.
  - So without `ON CONFLICT`, the first old article would cause an error, and the genuinely new articles after it wouldn't be saved either.
  - `ON CONFLICT DO NOTHING` turns that error into a quiet skip.
  - `ON CONFLICT (url)` also depends on the `UNIQUE` rule existing, because that rule is what defines a "conflict".
- **The result:** running the script once or ten times leaves the database in the same state, with each article stored exactly once. The technical word for this is **idempotent**.
- **Why the rule lives in the database rather than in the Python code:**
  - **Every writer follows it.** Today one script writes posts. Later there will be a YouTube script, an AI generation job, and maybe a test insert typed by hand into Supabase. A rule on the table covers all of them, including ones not written yet. A check in Python only covers the scripts that remember to include it.
  - **No timing gap.** Checking in Python means two steps: "Does this url exist?" and then "Insert it." If two runs overlap, both can check before either inserts, and both insert the same post. This is called a **race condition**. The database does the check and the insert in one step, so it can't happen.
  - **It's fast.** `UNIQUE` makes Postgres build an **index** on `url` (a sorted lookup that finds a value almost instantly), so checking for a duplicate stays fast however big the table gets.
  - **The data outlives the code.** Scripts get rewritten many times, but the database stays. A rule in the database is a guarantee. A rule in code is only a promise that every version of every script keeps it.
- **What the database can't catch:**
  - The database can only check whether two values are exactly equal.
  - Two different uploads of the same meme have different addresses, so both get in.
  - Catching that kind of duplicate needs judgment ("are these two images basically the same?"), which belongs in code. A smarter, AI-based duplicate checker is planned for later (§8).
- **Other limits we accepted:**
  - Posts with no `url` (AI-generated ones) aren't checked at all. Postgres allows any number of empty (NULL) values in a `UNIQUE` column, because NULL means "unknown", and two unknowns aren't considered equal.
  - If a website edits an article after we've stored it, we keep the version we fetched first. This was judged too minor to handle.
  - Checked on 2026-11-18: none of the current RSS addresses include tracking codes like `?utm_source=...`. Those would have made one article look like two different addresses.

### A6 — How Python talks to the database (decided 2026-11-15)
[↑ Back to contents](#contents)
- **The basic idea:** Python and the database are separate programs, and in our case the database is on another computer (Supabase's server). Python needs a library that can connect to it, send it SQL, and turn the results back into Python values.
- **The three options:**
  - **`psycopg` with plain SQL:** you write real SQL as a text string and hand it over. What you write is exactly what runs. **(Chosen.)**
  - **`supabase-py`:** Supabase's own library. Instead of SQL, you chain Python commands like `.table("posts").select("*")`. It doesn't talk to Postgres directly; it sends web requests to Supabase, which turns them into SQL.
  - **An ORM, such as SQLAlchemy:** an **ORM** (Object-Relational Mapper) lets you describe tables as Python classes, and it writes the SQL for you.
- **Why `psycopg` won:**
  - You write the same SQL you're learning in CSC343. The other two options hide it.
  - It works with any Postgres database. If we ever leave Supabase, we only change the `DATABASE_URL` setting and no code. With `supabase-py`, every database call in the project would need rewriting.
  - It's one small library to learn. An ORM is a large extra framework.
  - The downside is a little more code to write yourself, such as opening the connection and saving changes. At our size that's a few lines, and it's worth understanding.
- **Why `%s` placeholders, never f-strings:**
  - ✅ `cur.execute("INSERT INTO posts (title) VALUES (%s)", (title,))` sends the SQL and the value separately.
  - ❌ `cur.execute(f"INSERT INTO posts (title) VALUES ('{title}')")` pastes the value into the SQL text.
  - Article titles come from the internet. A title containing an apostrophe would break the second version. Worse, a deliberately crafted title could contain SQL of its own, which the database would run. This attack is called **SQL injection**.
  - With placeholders, the value can never be treated as SQL, so the attack is impossible.
  - Building the *list of column names* with an f-string is fine, as the reference insert script does, because we write those names ourselves. The rule is really "never put **data** into the SQL text."
- **Version note:** use `psycopg` (version 3), not the older `psycopg2`. Older tutorials and Supabase's sample code use `psycopg2`. The SQL is identical; only a few connection details differ.

### Where Supabase fits, given we chose psycopg
[↑ Back to contents](#contents)
- **psycopg is how Python talks to the database. Supabase is where the database lives.**
- Postgres has to be running on some computer at all times, waiting for queries. psycopg is only the library our scripts use to reach it.
- We could run Postgres on a laptop for practice, but a public website needs the database reachable at all times, including when the laptop is closed.
- Supabase runs that server for us, gives us a connection address, and provides a website (the dashboard) with a SQL editor for looking at the data.

### Columns in detail (decided 2026-11-18)
[↑ Back to contents](#contents)

**Which columns must have a value (`NOT NULL`):**
- **`NOT NULL`** means every row must have a value in that column. The database rejects any post that leaves it empty.
- **NULL** is the database's way of saying "no value here."
- Because all kinds of post share one table (A1), every row has every column, even ones that don't apply to it.
- So a column can only be `NOT NULL` if every kind of post has that value.
- Example: `type`. Every post is either text, a video or an image, so every row has a `type`. It's `NOT NULL`.
- Example: `video_id`. Videos have one, but articles don't. If it were `NOT NULL`, every article would be rejected. It must allow NULL.
- A useful pattern: values that **our own code** always sets (`type`, `source_type`, `source`) can be `NOT NULL`. Values that depend on what a website happens to provide should allow NULL.

**Why `type` and `source_type` are separate columns:**
- `source_type` records **where** a post came from: `rss`, `youtube` or `llm`. It's used to credit the source and by the mixing rule.
- `type` records **what** a post is: `text`, `video` or `image`. It tells the website which card design to use.
- Today they always match (RSS is always text, YouTube is always video).
- They stop matching once the AI produces both text and images. Both will be `llm`, but with different `type`s.
- Neither value comes from the websites themselves. Our normalize functions write them (for example `"type": "text"` in `fetch_rss.py`), which is why they can safely be `NOT NULL`.

**Why `title` allows NULL:**
- My first suggestion was `NOT NULL`, because every RSS article and YouTube video has a title.
- The counter-argument (yours) was that images, like Instagram photos, often have no caption. Since images share the table, `title` has to allow NULL.
- A missing title **is** a bug for text posts, though, since an article without a headline is broken. So a rule was added for that case only (see "The title rule" below).
- This means the website needs a card design for posts with no title.

**Why `published_at`, `fetched_at` and `feed_position` exist:**
- **`feed_position`** is essential. It is the feed order (see A2). Without it there's no stable way to load the feed page by page.
- **`fetched_at`** records when our script saved each post.
  - No current feature uses it, but it answers questions that will come up: "What did last night's run add?", "Has the Hard Times feed stopped working?", "Delete posts older than 3 months."
  - It must be recorded at the moment of saving, because nothing else records that time. If the column were added later, every existing post would have no value, permanently.
  - **`DEFAULT now()`** makes the database fill it in automatically with the current time whenever an insert doesn't provide it, so no script can forget it.
- **`published_at`** is the date the original website published the post.
  - It's only used for display, such as "2 days ago" on a card. It's not used for ordering (see A2).
  - It's the most optional of the three. It's kept because the scripts already extract it, so storing it costs nothing, and once an article drops out of a feed its date can't be fetched again.

**Why missing values are NULL and never `""`:**
- To the database, an empty string `""` is a real value, not "nothing."
- Two posts with `url = ""` would count as duplicates under `UNIQUE (url)`, and `ON CONFLICT DO NOTHING` would silently drop the second one.
- A title of `""` would pass the "text posts need a title" rule, because `""` isn't NULL.
- Our normalize functions currently use `""` for missing values (for example `entry.get("link", "")`), so the insert script converts them to `None`, which psycopg stores as NULL.
- On 2026-11-18, 10 RSS articles and 15 videos had `body = ""`.
- Full story: LEARNING → "`""` vs NULL under a UNIQUE constraint".

**The title rule:**
- It's written as `CONSTRAINT text_posts_have_title CHECK (type <> 'text' OR title IS NOT NULL)`.
- A **CHECK constraint** is a rule every row must pass. If a row breaks it, the database refuses to store it.
- It's written at the bottom of the table definition (a "table-level" constraint) because it involves two columns.
- Read it as: "either this isn't a text post, or it has a title."
  - A video or image passes automatically, because it isn't a text post.
  - A text post passes only if its title isn't NULL.
- "If A then B" is written in SQL as "not A, or B", which is why it uses `OR`.
- Giving it a name means that if it's ever broken, the error message says `text_posts_have_title` instead of a meaningless automatic name.

**Other column details:**
- **`TIMESTAMPTZ`** means a date and time *with* a time zone. Our feeds come from Australia, the US and elsewhere, so a time without a zone would be ambiguous.
- **`BIGINT`** is used for view, like and comment counts, because popular videos can pass 2.1 billion views, which is the limit of a normal `INTEGER`.
- The allowed values of `type` and `source_type` are enforced by CHECK constraints, so a typo like `'vidoe'` is rejected instead of creating a post the website can't display.
- There's an **index** on `feed_position` so that "give me the next 20 posts in order" stays fast as the table grows. `url` gets an index automatically because it's `UNIQUE`.
- An optional rule was discussed but not added: "if `source_type` is `youtube`, then `video_id` must not be NULL." It's the same kind of CHECK as the title rule, and could be added later.

### Supabase setup in detail (Phase B, 2026-11-15)
[↑ Back to contents](#contents)
- **Connection options in the Supabase dashboard** (Connect → Direct):
  - **Direct connection** often only works over **IPv6**, a newer kind of internet address that many home and university networks don't support yet. It fails with a vague "can't connect" error.
  - **Transaction pooler** is designed for short-lived cloud functions, and doesn't support some features psycopg uses.
  - **Session pooler** works on any network. **(Chosen.)** A **connection pooler** is a middleman server that shares a few real database connections between many programs.
  - The Session pooler address contains `pooler.supabase.com` and uses port `5432`.
- **The password:**
  - It's part of the connection address, which is written like a web address. Symbols like `@`, `#`, `/` and `?` have special meanings in web addresses and break it in confusing ways. So the password uses only letters and numbers.
  - Supabase stores the password in a form it can't show you again. You can only reset it (Project Settings → Database).
  - When copying Supabase's template, remove the square brackets around `[YOUR-PASSWORD]`. They mark the spot to fill in, and aren't part of the address. (LEARNING → "`[ ]` left around the Supabase password".)
- **The region:**
  - The project ended up in `eu-west-1`, which is Ireland.
  - Each request travels across the Atlantic and back, adding about 80–100 milliseconds compared with a Canadian server.
  - Supabase can't move a project to another region, so switching means creating a new project and moving the data. That was cheap while the database was empty.
  - We chose to keep Ireland (2026-11-18). The delay is too small to notice in scripts, and may only matter later if the backend runs several queries per page load.
- **`.env` and environment variables:**
  - The connection address is stored in `.env` as `DATABASE_URL`. `.env` is listed in `.gitignore`, so it's never uploaded to GitHub.
  - An **environment variable** is a named setting that a terminal keeps in memory and passes to every program started from it.
  - VS Code can copy `.env` into a terminal's environment variables when the terminal opens. Editing `.env` afterwards doesn't update that terminal, and `load_dotenv()` doesn't overwrite a variable that's already set. That's why you open a new terminal after editing `.env`, or use `load_dotenv(override=True)`. (LEARNING → "Terminal kept a stale `DATABASE_URL`".)
- **Pausing:** Supabase pauses free projects after about a week without activity. Nothing is deleted; the database just doesn't respond until you click **Restore** in the dashboard. Since this project is worked on in bursts, expect that sometimes.
- **Testing:** `helloworld.py` connects and runs `SELECT version();`. If it prints something like `PostgreSQL 17.x`, the connection works.

### Phase C — why the schema is a file
[↑ Back to contents](#contents)
- A **schema** is the definition of a database's tables: their columns, types and rules.
- It's saved in `schema.sql` in the project, rather than only typed into Supabase's website, because:
  - It's saved in Git, so changes can be reviewed and undone.
  - The table can be rebuilt from scratch at any time, on Supabase or any other Postgres server.

### Phase D — the insert script in detail
[↑ Back to contents](#contents)
- **What it does:** reads both normalized JSON files and saves every post into `posts`.
- **Why `""` is converted to `None` first:** see "Why missing values are NULL" above.
- **Why it checks `value == ""` and not `not value`:** in Python, `not value` is also true for `0`. Using it would turn a video's comment count of 0 into NULL, but 0 is a real count.
- **Why it doesn't send `id`, `fetched_at` or `feed_position`:** Postgres fills in `id` and `fetched_at` itself, and the reshuffle step sets `feed_position` later.
- **Why it uses `.get()` for each column (original version, `%s` placeholders):** RSS posts don't have the YouTube keys (`video_id` and so on). `.get()` returns `None` for a missing key, which becomes NULL in the database.
- **Changed 2026-11-24: named placeholders (`%(title)s`) instead of `%s`.** This matches the user's own script. psycopg looks each name up in the post's dict, so the dict is passed straight to `execute()`. But psycopg looks keys up strictly (like `post["video_id"]`), so a missing key raises `KeyError`. The cleaning step therefore loops over the column list and adds any missing key with `None`. Example: an RSS post gets `video_id: None` added before the insert.
- **What a commit is:** inserts are pending until committed. Closing a connection without committing throws them all away, silently. A `with psycopg.connect(...)` block or a `with conn.transaction():` block commits automatically when it ends without an error.
- **How it reports what happened:** after each insert, `cur.rowcount` is 1 if the post was added and 0 if `ON CONFLICT` skipped it. Adding these up gives the number of new posts.
- **Why the `with` block matters:** `with psycopg.connect(...) as conn:` saves (commits) all the inserts together when the block finishes without an error. If anything fails partway through, nothing is saved. This is the transaction idea in practice.
- **Why bad posts are filtered out in Python first (decided 2026-11-18):**
  - `ON CONFLICT DO NOTHING` only handles duplicate `url`s.
  - A post that breaks a **different** rule, such as the title rule, causes an error.
  - Inside a transaction, one error stops everything after it, so one bad post would stop the whole batch from being saved.
  - Filtering first means bad posts are skipped with a printed message, and the database rule only acts as a backup.
  - The alternative was to catch each error separately. That needs **savepoints** (a way to undo just part of a transaction), which is more machinery than this needs.
- **Changed 2026-11-24: a savepoint per post instead of filtering first.**
  - What changed: the user found it "dumb for the whole operation to fail" over one bad post, and wanted the database to skip it and carry on.
  - Why the old reasoning was wrong: in psycopg 3, a savepoint is only a few lines. You put a `with conn.transaction():` block inside the outer one. So "more machinery than this needs" overstated the cost.
  - Why it's better: the filter in Python only catches rules we remember to copy into Python, such as the title rule. A savepoint catches **every** database rule, including the `type` CHECK, `NOT NULL`, and any rule added to `schema.sql` later. There's one source of truth, and that's the database.
  - How it works: the script inserts posts one at a time. Each insert has its own savepoint. If that insert breaks a rule, Postgres undoes only that post, the script prints which post it was and why, and it moves on to the next. When the outer block ends, all the good posts are committed together.
  - Example: posts 1–40 go in, post 41 is a text post with no title and gets rolled back to its savepoint, and posts 42–87 still go in. The result is 86 rows.
  - Trade-off: `executemany` can't be used, because it sends all the rows as one operation. If one row fails there, the whole call fails. The loop has to call `cur.execute` once per post.
- **Why `published_at` doesn't need converting:** it's stored in the JSON as text in a standard format, like `"2025-06-30T17:43:32Z"`. Postgres understands that format and converts it to a `TIMESTAMPTZ` itself.

### Phase D — questions that came up while writing it (2026-11-24 to 11-26)
[↑ Back to contents](#contents)

These are the points that took a chat explanation to make sense. They're written as questions so they're easy to find again.

**Placeholders and passing the data**
- **Do the column names in `INSERT INTO` come from the schema or the JSON?**
  - From the schema. The SQL goes to Postgres, and Postgres only knows the names in `schema.sql`.
  - The JSON keys are what Python uses to read values from each dict.
  - In this project they're identical on purpose, because the normalize step was written as a draft of the schema.
  - The column list and the values must be in the **same order** when using `%s`, because Postgres matches them by position.
- **How does psycopg know to look inside the dicts?**
  - You pass the dict (or a list of dicts) as the **second argument** of `execute` (or `executemany`).
  - The `%(name)s` placeholders tell psycopg to look each name up as a key in that dict.
  - Example: `cur.execute(sql, post)`. psycopg fills `%(title)s` with `post["title"]`.
  - The column names inside the SQL string are **not** an argument. They're just part of the SQL text (argument 1).
- **What shape must the second argument have?**
  - For `execute`: **one** row. That's one dict for `%(name)s` placeholders, or one tuple or list for `%s`.
  - For `executemany`: a **list** of rows, one item per row.
  - psycopg does **not** search through nesting. A list of tuples that contain dicts fails.
  - Every value inside a row must be a single simple value (a string, a number, `None`, a date, `True`/`False`).
  - Extra keys are ignored, such as RSS's `categories`.
  - Missing keys raise `KeyError`.
- **What does `.get()` do?** It's a Python dict method that reads a key's value. `post["video_id"]` crashes if the key is missing, while `post.get("video_id")` returns `None`. psycopg looks keys up the strict way, like `post["video_id"]`, which is why the cleaning step must add missing keys first.
- **Mistake: the first "add missing keys" loop wiped the data.**
  - It looped over the keys the post **already had**, and set every key not in the list of 5 YouTube names to `None`. That wiped `title`, `url`, `type` and the other real values.
  - You can't find a missing key by looping over the keys that are there.
  - The correct loop goes over the **column list** and checks `column not in post`.
- **Does `column not in post` compare against every key?** No. Dicts use **hashing**: Python turns the key into a number that points straight at its storage slot, then compares only what's in that slot. That's why it's fast whatever the dict's size. `x in some_list`, by contrast, does check every item one by one.
- **Why doesn't psycopg's "Passing parameters" page mention `executemany`?** That page is a tutorial about placeholders, and it uses `execute` as its example. Every method is listed in the API reference (`/api/cursors.html`).

**Commits and connections**
- **What's a commit, and why doesn't the reference script show one?**
  - Inserts stay pending until committed.
  - `with psycopg.connect(...)` commits automatically when the block ends normally, and then closes the connection. So the commit is there, but hidden.
  - Without `with`, you have to call `commit()` yourself before `close()`.
  - See LEARNING: "Closing the connection without committing silently discards every insert".
- **Should the connection be closed?** Yes. Supabase limits how many connections can be open at once. A `with` block closes it for you, even if the script crashes.

**Savepoints**
- **What's the savepoint for?** To undo **only the insert that failed**, keep all the earlier ones, and carry on.
  - Without it, one error puts the whole transaction into a failed state.
  - Postgres refuses any more statements until a rollback, and the rollback throws away every earlier insert too.
- **Is the savepoint specific to the title rule?**
  - No, it's general. The **rule** lives in the database (the CHECK in `schema.sql`), and the **savepoint** just limits the damage when any rule rejects a post.
  - So no extra filter code is needed.
  - The `except` block prints the current post's `source` and `url`, because `post` still holds that post's dict.
- **Where does `conn.transaction()` come from?**
  - It's psycopg 3's method for controlling transactions explicitly.
  - Not inside another one, it **starts the real transaction** (`BEGIN` … `COMMIT`).
  - **Nested** inside another one, it creates a **savepoint** (`SAVEPOINT` … `RELEASE`, or `ROLLBACK TO SAVEPOINT` on error).
  - It's not a second transaction. Postgres can't run a transaction inside a transaction, so a nested block can't commit on its own. Its insert stays pending until the outer block commits.
  - The original reference script didn't use it, because it was written for the filter-first plan and relied on the hidden transaction from `with psycopg.connect(...)`.
  - See LEARNING: "psycopg's docs never say how to make a savepoint".
- **Is the marker "the previous insert"?**
  - No. The marker is a **point in time**: the moment the inner block starts, just before this post's insert.
  - Because posts go in one after another, that moment is right after the previous insert finished. But rolling back to it does **not** undo the previous insert.
  - Example: post 41 fails, so Postgres returns to the marker. Posts 1–40 are still pending, and post 41 left no trace. Post 42 then gets its own new marker.
  - When an insert succeeds, psycopg sends `RELEASE SAVEPOINT` and the marker is thrown away.
- **Is the loop rolled back too?**
  - No. Only the **database state** inside the transaction is rolled back. Python and Postgres are separate programs, and psycopg just sends `ROLLBACK TO SAVEPOINT` to Postgres.
  - The loop keeps going forward to post 42. It doesn't retry post 41.
  - Python variables like `rejected` and `inserted` keep their values.
- **Why must the `try` sit outside the inner `with`?** The error has to leave the inner block first, because that's the moment psycopg rolls back to the savepoint. If you catch it inside, psycopg never sees the error and no rollback happens.
- **Why can't `executemany` be used?** It sends all the rows as one operation, so one bad row fails the whole call. Each post needs its own `execute` inside its own savepoint.
- **How would anyone know to do this without AI?**
  - `SAVEPOINT` is a standard SQL command, taught alongside transactions.
  - People knew the concept first, then searched `<library> <concept>`, or searched the docs for the word "savepoint".
  - Before psycopg 3, they wrote `SAVEPOINT` / `ROLLBACK TO SAVEPOINT` / `RELEASE SAVEPOINT` themselves with `cur.execute`.

**Which errors the savepoint protects against**
- **Can a transaction fail for reasons other than a CHECK?** Yes, any error puts it into the failed state. The savepoint only helps with the errors the `except` names.

| Group | Examples | psycopg class | Caught now? |
|---|---|---|---|
| Table rules | CHECK, NOT NULL, UNIQUE (made a quiet skip by `ON CONFLICT`), foreign key | `IntegrityError` | ✅ |
| Broken values | an unreadable date, a number too big for its column | `DataError` | ✅ (added 2026-11-27) |
| Mistakes in our code | a SQL typo, a wrong column name | `ProgrammingError` | ❌ on purpose. Every post would fail, so a loud crash is better. |
| Outside problems | the connection drops, Supabase pauses | `OperationalError` | ❌ A savepoint can't help, because the whole transaction is lost. Rerun the script; it's idempotent. |

- **Isn't `DataError` the right class for a failed CHECK?**
  - No. psycopg's one-line definitions are misleading here.
  - **IntegrityError** means "the value is fine, but a table rule says no". Postgres error codes starting with `23` belong to it.
  - **DataError** means "the value itself is broken". Codes starting with `22` belong to it.
  - We confirmed it in Python: `CheckViolation` and `NotNullViolation` are both subclasses of `IntegrityError`.
- **What is a `DataError`, and why would it matter here? (asked 2026-11-27)**
  - It's raised when a value can't be turned into the column's type at all. Examples: `published_at = "last Tuesday"`, which isn't a readable date, or a `view_count` too large for `BIGINT`.
  - Today's data doesn't trigger it, because the feeds send dates in a standard format. A future feed might not.
  - If it isn't caught, it gets past the `except`, crashes the script, and rolls back the outer transaction, so **no** posts are saved. That's exactly what the savepoints are meant to prevent.
  - Recommendation: catch both, with a tuple after `except`.
  - **Decided 2026-11-27: catch both.** `except (psycopg.errors.IntegrityError, psycopg.errors.DataError) as e:`. The alternative, catching only `IntegrityError`, was rejected because one unreadable date from a future feed would lose the entire batch. Code mistakes (`ProgrammingError`) and connection drops (`OperationalError`) are still deliberately not caught.
- **What's `cur.rowcount`?** An **attribute** (a stored value, read without brackets), not a method. It holds the number of rows the last `execute` affected: 1 if the post went in, 0 if `ON CONFLICT` skipped it. It's part of Python's DB-API standard, so `sqlite3` has it too.

### Phase E — questions that came up (2026-11-27)
[↑ Back to contents](#contents)
- **How do I preview the table, like pandas' `.head()`?**
  - **Table Editor** (left sidebar, then `posts`) shows the table as a grid you can scroll, sort and filter. No SQL is needed.
  - **SQL Editor** (left sidebar): `SELECT * FROM posts ORDER BY id LIMIT 5;`. `LIMIT 5` is the `.head()` part.
  - The `ORDER BY` is needed because a SQL table has no built-in order. It's a set of rows, not a list. Without it, Postgres may return any 5 rows.
- **Supabase shows `feed_position` as an index, but the column definition in `schema.sql` doesn't say so. Why?**
  - An index isn't a property of a column. It's a **separate object** that sits next to the table, so it has its own statement after the table: `CREATE INDEX posts_feed_position_idx ON posts (feed_position);` (the last line of `schema.sql`).
  - It exists so the website's `ORDER BY feed_position LIMIT 20 OFFSET …` can read posts already in order instead of sorting the whole table on every page load.
  - Supabase also lists two indexes that were never written by hand: `posts_pkey` on `id`, made by `PRIMARY KEY`, and `posts_url_key` on `url`, made by `UNIQUE`. Postgres needs them to check uniqueness without scanning the whole table.
- **Why are there 3 indexes?**
  - `posts_pkey` (on `id`) and `posts_url_key` (on `url`) exist to **enforce rules**. On every insert, Postgres must check that the `id` and `url` aren't already taken. Without an index, that means reading every row. With one, it's a direct lookup. The `url` index is also what makes `ON CONFLICT DO NOTHING` work.
  - `posts_feed_position_idx` exists for **speed**, because the website sorts by `feed_position` on every page load.
  - We don't index every column because each index slows down every insert (it has to be updated too) and takes up storage. It only helps queries that search, sort or join on that column.
  - The rule of thumb is to index the columns your queries actually use. Example: if the site later adds "show only YouTube posts", consider an index on `source_type` then. Adding an index later is cheap.
- **Is it fine to have several indexes?** Yes, as long as a query uses each one. Postgres picks whichever index fits the query. Before adding one, ask: "which query will use this?"
- **Is a database index like a Python list index? Why does it slow down inserts?**
  - No. A list index is a position number (`posts[3]`). A database index is a **separate, sorted lookup structure**, like the index at the back of a textbook. It pairs each value of a column with where that row is stored.
  - Example for `url`: `https://clickhole.com/a... → row at location 12`. Postgres looks the value up in the sorted index and jumps straight to the row, instead of reading every row.
  - Every insert must also add the new value to **every** index, in its sorted position. With 3 indexes, one insert means writing the row plus updating 3 indexes.
  - Postgres' default index type is a **B-tree**, a sorted tree, not a hash. Because it's sorted, it can help `ORDER BY` as well as exact lookups. A hash index can only find exact matches, so it's rarely used. (This corrects an earlier chat answer that compared database indexes to hashing.)
- **How do I run the Phase E checks?** In the SQL Editor:
  - `SELECT COUNT(*) FROM posts;` should return 87.
  - `SELECT source_type, COUNT(*) FROM posts GROUP BY source_type;` should return rss 57 and youtube 30. `GROUP BY` works like pandas' `df.groupby("source_type").size()`.
  - `SELECT pg_typeof(published_at) FROM posts LIMIT 1;` should return `timestamp with time zone`.

### Phase E — results (2026-11-27)
[↑ Back to contents](#contents)
- **`insert_posts.py`, first run:** 87 posts in the files, 87 inserted, 0 already in the table, 0 rejected.
- **Second run:** 0 inserted and 87 already in the table. This confirms the insert is **idempotent** (safe to rerun) through `ON CONFLICT (url) DO NOTHING`.
- **`COUNT(*)`:** 87.
- **`GROUP BY source_type`:** rss 57, youtube 30.
- **`pg_typeof(published_at)`:** `timestamp with time zone`. Postgres converted the JSON's date text (such as `"2025-06-30T17:43:32Z"`) into a real timestamp by itself, so dates can be sorted and compared with no conversion in Python.

### Phase E — why these checks
[↑ Back to contents](#contents)
- **The row count should equal the number of posts in the files (87).** If it's lower, some posts were skipped or dropped, and the script's report should explain which.
- **Running the script a second time should add 0 posts.** This is the real test of A5: every post is already there, so every insert should be skipped.
- **`published_at` should come back as a date, not text.** This confirms Postgres understood the date format.

## 7. Feed ordering (reshuffle)
[↑ Back to contents](#contents)

- The reshuffle is the step that sets every post's `feed_position`. It was planned as part of the database design (A2) and built after Phase E.

### Reshuffle — the feed ordering rule (decided 2026-10-07)
[↑ Back to contents](#contents)
- **The rule:** posts are mixed randomly, with no more than 4 in a row from the same kind of source. Within those limits the mix is random, for example 2 articles, then 1 video, then 1 article.
- **Why it runs in Python and not in SQL:** "no more than 4 in a row" depends on what has already been placed. That's step-by-step logic, which SQL handles badly. This is a real case of SQL being the wrong tool.
- **Why it runs on the database and not on the JSON files:** the JSON files only contain the latest download. The database contains everything collected so far, and the whole feed needs mixing.
- **Why every position is recalculated on each run:** it's instant at our size, and it means the mixing algorithm can be adjusted at any time without downloading anything.
- **The ratio requirement:** for there to never be more than 4 articles in a row, at least 1 post in 5 must be a video, which is 20%. With 57 articles and 10 videos it was only 15%: the 15 groups of articles needed 14 videos between them, but only 10 existed, so the last 13 articles would have ended up in one long unbroken run. Raising YouTube to 30 videos fixed this.
- **Still to design:** what the algorithm should do when one source runs out. Running out gracefully is fine, but it should be a deliberate choice. *(Resolved 2026-11-28: see "Reshuffle — the algorithm" below.)*
- **A known rough edge:** if the feed is reshuffled while someone is scrolling, their next page comes from the new order, so they might see a repeat or miss a post. This is acceptable because reshuffles happen only every few hours. Revisit it if it becomes noticeable.
- **How pages are loaded:**
  - `ORDER BY feed_position LIMIT 20 OFFSET (page - 1) * 20`
  - `LIMIT 20` means "return at most 20 rows", and `OFFSET 40` means "skip the first 40 first."
  - `OFFSET` gets slower on huge tables, because the database still walks past every skipped row. At our size that doesn't matter.
  - The alternative, **cursor pagination** ("give me the 20 posts after position 340"), scales better, but it would change how the website asks for pages. So we only switch if it's ever needed.

### Reshuffle — the algorithm (decided 2026-11-27 to 11-28)
[↑ Back to contents](#contents)
- This is how `feed_position` gets decided. It answers the "still to design" item in "Reshuffle — the feed ordering rule" above.
- **Decided 2026-11-27: the piles are kept in a dict keyed by `source_type`.** For example `{"rss": [...], "youtube": [...]}`. The alternative was one variable per source (`rss_pile`, `youtube_pile`). It was rejected because adding `llm` later would mean rewriting the logic. With a dict, a new source type just works, and it's no harder to write now. (This is a "cheap now, painful later" choice.)
- **The exact feasibility formula (worked out 2026-11-27, after the user asked whether math could guarantee the rule):**
  - Let **L** be the size of the biggest pile and **S** the total of all the other piles. An order with no more than 4 in a row exists **if and only if L ≤ 4 × (S + 1)**.
  - Why: the S other posts act as separators and create S + 1 gaps. Each gap can hold at most 4 posts from the big pile.
  - Example: 57 RSS and 30 YouTube gives 57 ≤ 4 × 31 = 124, so a valid order exists. 100 RSS and 10 YouTube gives 100 > 44, so **no** order can work, whatever the algorithm.
  - This is the exact version of the "YouTube must be at least 20%" rule above. The 20% figure was an approximation.
  - The user's point: "accept a long run at the end when a pile runs out" was a weaker solution than needed. If the algorithm checks the formula on the remaining piles before every pick, and only picks piles that keep it true, it can never end up with one pile left over. Every pile still runs out eventually; what's avoided is one pile being left alone with more than 4 posts.
- **Walkthrough of where the formula comes from (the user asked for the reasoning, not just the answer):**
  1. A run of articles (R) only ends when a non-article comes next, so every other post acts as a **wall**.
  2. Walls create gaps, and there's always one more gap than walls. For example, 2 videos give `___ Y ___ Y ___`, which is 3 gaps.
  3. Each gap holds at most 4 articles, because 5 would be 5 in a row. With 2 videos, the most that fits is `RRRR Y RRRR Y RRRR`, which is 12.
  4. So S walls make S + 1 gaps, and the biggest pile fits only if L ≤ 4 × (S + 1). With 30 videos, that's 31 gaps × 4 = 124 articles at most.
- **The user's own idea was to divide the biggest pile by the other pile.** The ratio is a good rough check, and the reasoning behind it (the smaller pile gets used up first and the big one is left over) is right. It's off in two ways:
  - It misses the "+1" gap at the edges, so it's slightly too strict. Example: 8 R and 1 Y has a ratio of 8, which it calls impossible, but `RRRR Y RRRR` works.
  - It must compare against **all** other piles combined, not each pile separately. Example: 40 R, 5 Y and 5 LLM. 40 ÷ 5 = 8 says impossible, but there are 10 walls, so 11 gaps × 4 = 44 ≥ 40, and it works.
- **Why the algorithm checks the formula before every pick:** knowing a valid order exists doesn't mean random picking will find it. Example: 6 R and 1 Y is possible (`RRR Y RRR`), but if the video is picked first, 6 articles are left with nothing to separate them. Applying the same formula to the remaining posts before each pick rules this out: picking Y first would leave 6 R and 0 others, and 6 > 4 × 1, so Y isn't allowed yet.
- **"If YouTube were almost as big as RSS, couldn't the walls themselves become long runs of videos?" (asked 2026-11-28)**
  - Yes, they could, so the walls need a limit too. That limit is already in the algorithm, because the "not 5 in a row" check applies to **every** pile, not just the biggest one.
  - The formula and the algorithm do two different jobs. The formula answers "is a valid order possible?", and it only needs to check the biggest pile, because that's the hardest to fit. If it fits, the smaller piles fit automatically. Example: 57 R and 56 Y gives 57 ≤ 228 for RSS and 56 ≤ 232 for YouTube.
  - The algorithm doesn't anchor to any pile. At each pick it looks at the last 4 posts placed, whatever pile they came from, and rules out a pile that would make 5 in a row. So with 57 R and 56 Y, both piles break each other up, giving something like `R Y Y R Y R R R Y Y Y R ...`.
  - The "walls and gaps" picture was a way of counting, to prove an order exists. It isn't how the feed is built.
- **"How close was my ratio idea? Isn't this the pigeonhole principle?" (asked 2026-11-28)**
  - The user had the core insight: a ratio of about 4 decides whether it's possible, because the smaller pile runs out first. They also caught that the walls need limiting, and that a guarantee was possible instead of accepting a long run.
  - What was missing: the +1 edge gap, counting all other piles together as walls, and the algorithm itself. The algorithm is a known pattern, a **greedy algorithm with a feasibility check**. It isn't something you'd normally derive quickly; it's recognised from the problem's shape.
  - Yes, it's the **pigeonhole principle**. The gaps (holes) come from the smaller pile: 30 videos make 31 gaps. The 57 articles are the pigeons, and each hole holds at most 4. If 57 > 4 × 31, some gap must get 5. So it's "57 articles into 31 gaps", not "57 gaps".
  - Terminology: dividing one pile by another is a **ratio**. **Modulo** is the remainder after division, a different operation.
- **Decided 2026-11-28 (the user accepted the proposal):** build the order one post at a time; pick a pile at random, weighted by how many posts it has left; rule out any pile that would make 5 in a row or break the formula for what remains; check the formula once at the start and print a warning if it fails.

### Reshuffle — the script plan (`reshuffle.py`, planned 2026-11-28)
[↑ Back to contents](#contents)
- **Stage 1, read:** `SELECT id, source_type FROM posts`. `cur.fetchall()` returns a list of tuples, such as `[(1, 'youtube'), (2, 'rss')]`. Test: 87 rows.
- **Stage 2, piles:** a dict mapping each `source_type` to a list of `id`s, with each list shuffled by `random.shuffle` (which shuffles in place and returns `None`). Test: 57 and 30.
- **Stage 3, the upfront check:** L = the biggest pile and S = the total minus L. If L > 4 × (S + 1), print a warning, because no valid order exists.
- **Stage 4, the greedy loop:** until every pile is empty:
  - Find the allowed piles: not empty, wouldn't make 5 in a row, and leave the remaining posts still finishable.
  - Pick one with `random.choices(names, weights=sizes)`, which favours bigger piles.
  - `.pop()` an `id` onto the `order` list, and update the last pile used and the current run length.
- **Why "still finishable" must account for the current run:** with the plain formula, being 4 articles into a run with 4 articles and 0 videos left passes (4 ≤ 4 × 1), but the next article would be the 5th in a row. If the biggest remaining pile is the one currently running, its first gap only has `4 − current run` slots left. This check goes in its own function so it can be tested alone. *(Reversed 2026-12-02: the run doesn't need counting, because that state can never be reached. See "The user's active-recall summary" below.)*
- **Stage 5, offline testing:** run the algorithm on fake piles many times (1,000 runs) with a checker that confirms no run is longer than 4. Include hard cases: 57/12 (just possible), 6/1, and 100/10 (impossible, so the warning should fire). The reason is the same as testing an ML model on held-out data: check it on cases you control before trusting it on real data.
- **Stage 6, write:** in one transaction, run `UPDATE posts SET feed_position = %s WHERE id = %s` for each post, numbered with `enumerate(order, start=1)`. One transaction means a visitor sees either the whole old order or the whole new one.

### Reshuffle — questions that came up while writing it (2026-11-28)
[↑ Back to contents](#contents)
- **Does the read in stage 1 need `with conn.transaction()`? Is it a transaction?**
  - Technically every statement runs inside a transaction. If you don't start one, psycopg starts a hidden one. But transactions exist to group **changes**, and a `SELECT` changes nothing, so there's nothing to commit or roll back.
  - Stage 1 needs only `with connect`, `with cursor`, `execute` (one argument, the SQL, because there are no values to pass) and `fetchall()`. There's no loop, no `try` and no `conn.transaction()`. The first draft had copied the insert script's block, which doesn't fit here.
- **Does stage 6 (the write) need savepoints like the insert script?**
  - No, it needs the opposite. If one UPDATE fails, **everything** should be undone, because a half-updated feed would mix new and old positions, which could clash.
  - The insert script wanted partial success (86 good posts are better than 0). The reshuffle wants all or nothing.
  - So it uses one plain transaction with no savepoints. `with psycopg.connect(...)` already provides that, and an explicit `with conn.transaction():` is optional but makes it visible.
- **How do I store the result of a `SELECT`? Where does `fetchall()` come in?**
  - `cur.execute(...)` only sends the query. The results come back and wait on the cursor; `execute` doesn't hand them over.
  - `cur.fetchall()` collects every waiting row and **returns** them as a list of tuples, such as `[(1, 'youtube'), (2, 'rss')]`. Assign it to a variable, straight after the `execute`, inside the cursor block, because the cursor closes when that block ends.
  - `cur.fetchone()` collects just one row. `helloworld.py` used it to get the Postgres version.
  - A `with` block doesn't hide variables. A variable created inside it still exists afterwards, so the rows can be used by the algorithm outside the database block.
- **Building the piles dict: the first draft's four bugs (2026-11-28)**
  - **`row[2]` for the id:** each row is `(id, source_type)`, and positions start at 0, so the id is `row[0]`. `row[2]` crashes with `IndexError`.
  - **`source_id_map[source_type] == []`:** `==` compares and throws the answer away, so nothing is stored. `=` assigns. Without the assignment, the key never exists, and the append crashes with `KeyError`.
  - **Appending only in an `else`:** the first post of each type creates the list but is never appended, giving 56 and 29 instead of 57 and 30. The `if` should only create the list when needed; the append goes after it and runs for every row.
  - **`.value().append(id)`:** `.value()` doesn't exist. `source_id_map[source_type]` already is the list, so call `.append` on it directly. (`.values()` returns all of a dict's values at once, which is a different thing.)
  - Also: don't name a variable `id`, because it hides Python's built-in `id()` function. Use `post_id`.
  - Neater: `for post_id, source_type in rows:` unpacks each tuple in the `for` line, so no positions are needed.
- **"Why would the piles dict only have 2 items, when there are 87 posts?"**
  - The keys are the **source types**, not the posts. Every row's `source_type` is either `"rss"` or `"youtube"`. The first row of each type creates the key, and every later row appends to that same list.
  - Result: `{"rss": [57 ids], "youtube": [30 ids]}`. All 87 posts are inside the two lists. When `llm` arrives, it becomes a 3rd key.
  - Test: `for source_type in source_id_map: print(source_type, len(source_id_map[source_type]))`. Looping over a dict gives its keys. The output order follows the order the keys were first added.
- **"Why does `import psycopg` fail with `ImportError: no pq wrapper available ... libpq library not found`?" (asked 2026-11-29)**
  - The traceback's file paths show which Python ran the script: `C:\Users\khush\AppData\Roaming\Python\Python315\...`. That's the **global** Python 3.15 on this computer, not the project's venv (which would show `build#1\venv\Lib\site-packages\...`).
  - psycopg needs **libpq**, Postgres's own C library for talking to the server. It can get it in three ways: `psycopg_c` (built yourself), `psycopg_binary` (a copy bundled inside the package), or a libpq already installed on the computer. The venv has `psycopg_binary`, because `requirements.txt` says `psycopg[binary]`. The global Python only has plain `psycopg`, so all three attempts failed.
  - Why the venv wasn't used: it's broken. `venv\pyvenv.cfg` says it was built from Python 3.13 at `C:\Users\USER\...`, a Windows user folder that no longer exists on this machine (the user is now `khush`). With no working venv, VS Code fell back to the global Python.
  - The error is misleading because it says "libpq not found", which sounds like a missing Postgres install. The real cause is that the wrong Python ran.
  - **Rule:** when an import fails, read the file paths in the traceback first. They show which Python, and which packages folder, was used.
  - Fix: recreate the venv from the Python that exists now, reinstall `requirements.txt`, and select the venv's Python in VS Code (see REFERENCE §7 Housekeeping).
- **"Why does `.\venv\Scripts\Activate.ps1` fail with 'running scripts is disabled on this system'?" (asked 2026-11-29)**
  - `Activate.ps1` is a PowerShell script. Windows has a setting called the **execution policy** that decides whether PowerShell may run script files at all. A fresh Windows user profile starts at `Restricted`, which blocks every script.
  - It had worked before because the old profile's policy had been changed. The new profile (the same reset that broke the venv) started from the default again.
  - Fix, once per Windows user: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`. `RemoteSigned` lets scripts you created on this computer run, but blocks scripts downloaded from the internet unless they're signed. `-Scope CurrentUser` changes it only for you, so no admin rights are needed.
  - Activating is a convenience, not a requirement. It only puts the venv's Python first in the terminal's search path. Running `.\venv\Scripts\python.exe reshuffle.py` uses the venv without activating.
- **"The Python 3.13 download page only offers an 'XZ compressed source tarball'. How do I install that?" (asked 2026-11-29)**
  - You don't. A **source tarball** is Python's raw C source code in a compressed archive. Turning it into a working `python.exe` means compiling it yourself with Microsoft's C compiler, which is a large job meant for people building Python itself.
  - Older Python versions go into "security fixes only" mode, and from then on python.org publishes source releases only, with no Windows installer. That's why that release page has no `.exe`.
  - Get a ready-built 3.13 instead: an older 3.13 release on python.org whose Files table lists "Windows installer (64-bit)", or `winget install Python.Python.3.13`, or "Python 3.13" from the Microsoft Store. The Microsoft Store version is what the old venv was built from (its path contained `WindowsApps`).
- **"What's wrong with `for source_type, post_id in source_id_map:` when shuffling the piles?" (asked 2026-11-29)**
  - Looping over a dict gives **only its keys**, one at a time: `"rss"`, then `"youtube"`. There's no second value to put into `post_id`.
  - Python then tries to unpack the string itself into two variables. `"rss"` has 3 characters, so this crashes with `ValueError: too many values to unpack (expected 2)`.
  - The mix-up: `for post_id, source_type in rows:` worked earlier because each **row** is a 2-item tuple. A dict isn't a list of pairs.
  - Three ways to loop over a dict: `for key in d` gives the keys, `for value in d.values()` gives the values, and `for key, value in d.items()` gives pairs. Here the value is a whole pile (a list of ids), not one `post_id`.
  - For the shuffle, only the key is needed, because `source_id_map[source_type]` looks up the pile. `random.shuffle` shuffles that list in place, and the script also needs `import random` at the top.
- **"For stage 3, should I loop over the dict, put each pile's size in a dict, then take the max as S and the rest as L?" (asked 2026-11-29)**
  - The approach is right, with two fixes.
  - **L and S were swapped.** L is the **biggest** pile (the max), and S is everything else (total − L). Example: L = 57 (rss) and S = 30, so 57 ≤ 4 × 31 = 124.
  - **Use a list, not a dict.** Only the sizes matter now, not which pile they belong to, so a plain list like `[57, 30]` is enough. `.append` is a list method; dicts don't have it.
  - Python's built-in `max(list)` and `sum(list)` do the rest, with no extra loops. `len(rows)` already gives the total too (87).
- **"I've never written a greedy loop. Do you invent one on the spot, or is there a template?" (asked 2026-11-29)**
  - There's a template, and almost every greedy algorithm follows it. The thinking goes into deciding what fills each slot, not into the loop's shape.
  - The template: (1) set up the **state**; (2) `while` there's work left: (3) list the **candidates** allowed right now; (4) if there are none, handle it; (5) **choose** one; (6) **apply** the choice and update the state.
  - For the reshuffle: the state is the `order` list, the last pile used and the current run length. The work left is any pile still having posts. The candidates are the piles that are non-empty, wouldn't make 5 in a row, and leave the rest finishable. The choice is `random.choices` weighted by pile size. Applying it means `.pop()` an id onto `order` and update the run.
  - The run length goes up by 1 if the same pile is picked again, and resets to 1 if a different one is picked.
  - Suggested order of building: first write it with only the first two checks and test it, then add the "still finishable" check as its own function. Without that check it mostly works, but occasionally gets stuck near the end with one pile left, which is exactly the case the check prevents.
- **"The formula is wrong. With 0 videos it shouldn't give 4 on the right-hand side, so it should be L ≤ 4 × S + 1." (asked 2026-12-01)**
  - The instinct is right: in the example (4 articles already in a row, 4 articles and 0 videos left), the plain formula says "fine" when the answer is "stuck". That's the exact reason the plan says the check must count the current run.
  - The proposed fix is wrong, though. `L ≤ 4 × S + 1` is too strict at the start of a fresh run. Examples: 4 articles and 0 videos with no run in progress fits (`RRRR`), but the fix allows only 1. 8 articles and 1 video fits (`RRRR Y RRRR`), but the fix allows only 5.
  - **What's actually wrong:** the formula assumes every gap is empty and can take 4. Mid-run, the **first** gap is partly used: with a run of r, it only has `4 − r` slots left. The other S gaps still hold 4 each.
  - **The corrected check:** if the biggest remaining pile is the one currently running, `L ≤ (4 − r) + 4 × S`. Otherwise, the plain `L ≤ 4 × (S + 1)`. The plain formula is just the r = 0 case, since `(4 − 0) + 4 × S = 4 × (S + 1)`.
  - Checking the example: r = 4, L = 4, S = 0 gives 4 ≤ 0 + 0, which is false, so the article is correctly ruled out.
  - Stage 3 uses the plain formula correctly, because at the start nothing has been placed yet, so r = 0.
- **"Is the 'allowed piles' step (not empty, not 5 in a row, still finishable) the greedy part?" (asked 2026-12-01)**
  - Not quite. That step is the **rules**: it decides which choices are legal right now. It fills the "candidates" slot of the template.
  - What makes it **greedy** is how it decides: one pick at a time, looking only at the current state, and **never going back** to change an earlier pick. Once an id is in `order`, it stays.
  - The alternative is **backtracking**: try a pick, and if it later leads to a dead end, undo it and try another. It always finds an answer if one exists, but it's slower and harder to write.
  - Follow-up, "so we're being greedy by picking allowed piles?": no. Every algorithm, backtracking included, only picks allowed options. Picking from the allowed list is just obeying the rules. Being greedy is **keeping each pick forever** without reconsidering it. Example: greedy places R, R, Y and never revisits them. Backtracking could place R, R, Y, hit a dead end later, and go back to replace that Y.
  - **Correction, after the user pushed back (2026-12-01): "Greedy means the locally best-looking choice at each step. Where's the best-looking choice here?"** The user's textbook definition is the right one, and the two answers above leaned too much on "never goes back". Greedy has **two** parts: (1) at each step, pick the option that looks best by some simple measure, and (2) never revisit it.
    - In the reshuffle, the measure is **"the biggest pile is the most urgent"**, because the biggest pile is the one at risk of being left over at the end. That's why the weights are the pile sizes.
    - A strictly greedy version would **always** pick the biggest allowed pile. With 57 R and 30 Y, that gives a predictable `RRRR Y RRRR Y ...` pattern, which doesn't feel like a random feed.
    - So the algorithm softens the choice: bigger piles are **more likely**, not certain. That's called a **randomised greedy** algorithm. It's a looser fit to the textbook word, and most of the guarantee comes from the "still finishable" check, not from the greedy choice.
  - The two are linked. Because greedy never goes back, it can paint itself into a corner (for example, 4 articles in a row with only articles left). The "still finishable" check is what stops that, by refusing any pick that would lead to a dead end. So that check is what makes greedy safe here, and it's why no backtracking is needed.
- **"Jeff Erickson says 'Greedy algorithms never work! Use dynamic programming instead!' Are we right to use greedy here?" (asked 2026-12-02)**
  - Yes. The quote is aimed at **optimisation problems**, where you want the *best* answer, such as the shortest route or the fewest coins. There, picking the locally best option often misses the overall best. Example: making 6 cents from coins of 1, 3 and 4 greedily gives 4 + 1 + 1 (3 coins), but 3 + 3 (2 coins) is better.
  - The reshuffle is a **feasibility problem**: any order with no more than 4 in a row is a correct answer, and we want a random one. There's no "best" order for greedy to miss.
  - Greedy fails when an early pick leads to a dead end it can't see coming. The "still finishable" check removes exactly that: it's the exact formula, so it refuses every pick that would lead to a dead end.
  - Erickson's real lesson is "don't trust a greedy algorithm without proof". Here, the proof is the gap-counting argument behind the formula, and the evidence is stage 5's 1,000 offline test runs. Stage 5 should include a 3-pile case (for example 40 R, 5 Y and 5 LLM), because `llm` is coming and the argument has only been walked through for 2 piles.
  - **Dynamic programming** would be overkill. It's for finding the best answer, or counting all the answers, by solving smaller versions of the problem and storing the results. We don't need either.
- **The user's active-recall summary of the greedy loop, and corrections (2026-12-02)**
  - ✅ "Greedy on the largest pile, softened by randomness, so a light greediness." Right. One detail: it's **one** weighted random pick, not "pick the largest, plus a random pick". And the randomness is there so the feed isn't a predictable `RRRR Y RRRR Y` pattern. Stopping repetition of a source type is the 4-in-a-row rule's job, not the randomness's.
  - ✅ "A run can't go over 4" and "re-check the formula every iteration." Right. Precisely: for **each candidate pile**, imagine picking it, then check the formula on what would be left.
  - ❌ "The edge case is when the walls run out (0 other posts), because of the +1." No. With 0 walls and no run in progress, the +1 gap is real: 4 articles and 0 videos fits as `RRRR`.
    - The real edge case is the **current run**. The gap you're standing in is already partly full, so it only has `4 − r` slots left, and the plain formula wrongly counts it as 4.
    - It happens with walls too. Example: run of 4 articles, 8 articles and 1 video left. The plain formula says 8 ≤ 4 × 2 = 8, which looks fine. Really, the next post must be the video, then only `RRRR` fits, so 4 articles are stranded. The corrected check says (4 − 4) + 4 × 1 = 4, and 8 > 4, so it's correctly flagged.
    - Rule: if the biggest remaining pile is the one currently running, use `L ≤ (4 − r) + 4 × S`. Otherwise use the plain `L ≤ 4 × (S + 1)`.
  - **Reversed the same day (2026-12-02): the user was right, and the run adjustment isn't needed.** The user objected that case B (4 articles into a run, 4 articles and 0 videos left) "would never happen". A brute-force test agreed. It followed every possible random choice of the loop, using the plain formula, from every feasible start: 764 starts with 2 piles of up to 30, and 2,148 with 3 piles of up to 12. None ever got stuck.
    - Why: to reach case B, the last video must have been placed while 5 articles were left. At that pick the plain check sees 5 articles and 0 videos, and 5 > 4 × 1, so the video is refused. The same happens for the "8 articles and 1 video" example: the plain check and the 4-in-a-row rule refuse every pick that leads there.
    - The `4 − r` reasoning above is true about those states, but those states are unreachable. The mistake was reasoning about a state without asking whether the algorithm could ever get into it.
    - New rule: a pile is allowed if it's not empty, wouldn't make 5 in a row, and the plain `L ≤ 4 × (S + 1)` holds on the piles left after picking it.
  - Missing from the recall: the loop ends when every pile is empty; if no pile is allowed, print a warning and `break`; after a pick, `.pop()` an id onto `order`, then update the last pile used and the run length (+1 for the same pile, reset to 1 for a different pile).
- **The user's own "chunk" version of the loop (2026-12-02): "Take a random 1–4 posts from the biggest pile, then a random 1–4 from the biggest of the rest, pop them, then re-run the check. Is that it?"**
  - It's a valid, simpler-to-picture design, and it's closer to the "walls and gaps" picture than the one-post-at-a-time plan. It needs three fixes.
  - **Chunks can merge.** If the pile that ended one round is the biggest at the start of the next, two chunks join up. Example: round 1 places `RRR YYY`; if Y is now biggest, round 2 starts `YYY`, giving 6 Y in a row. Fix: never start a chunk from the pile the last chunk came from.
  - **The check comes too late.** Checking after the chunk only tells you it's already broken. Fix: before taking a chunk, only allow chunk sizes that leave the formula true afterwards, and pick randomly among those.
  - **A chunk can't be bigger than the pile.** If a pile has 2 left, the size must be 1–2, not 1–4.
  - With 3 piles, the third pile sits out until it becomes one of the two biggest. That's fine, because the formula still guarantees it fits.
- **"How does the one-post-at-a-time loop work, and how is it different from my chunk version?" (asked 2026-12-02)**
  - One-at-a-time: each loop places **one** post. It decides **which pile**, randomly, weighted by size, from the piles that pass the 3 checks. Runs aren't chosen; they emerge, and a `run` counter stops them at 4.
  - Chunk version: each loop places **1–4 posts** from one pile. The pile is fixed (the biggest that isn't the last one used), and the randomness goes into **how many**. Runs are the chunks themselves, so no `run` counter is needed: never repeating a pile, plus a chunk size of at most 4, does that job.
  - Both use the same formula to refuse dead ends. One-at-a-time checks it for each candidate **pile**; the chunk version checks it for each candidate **size**.
  - Worked example of the refusal, with 6 R and 1 Y at the start: picking Y would leave 6 R and 0 Y, and 6 > 4 × 1, so Y isn't allowed yet. R must go first.
  - Either is correct. The chunk version is easier to picture; the one-at-a-time version is shorter to write and spreads the randomness more evenly.
- **"When both R and Y are allowed, who decides which wins?" (asked 2026-12-02)**
  - `random.choices(allowed, weights=sizes)` does, like a raffle where every post left in a pile is one ticket. A pile's chance is its size divided by the total size of the allowed piles.
  - Example: 5 R and 1 Y gives R a 5/6 (83%) chance and Y a 1/6 (17%) chance.
  - It balances itself: each R picked makes R's chance smaller and Y's bigger, so both piles tend to run out at about the same time.
  - Why not 50/50: with 57 R and 30 Y, Y would run out about halfway through, and the end of the feed would be `RRRR Y RRRR Y`-heavy, or the check would have to force it. Weighting by size spreads the videos evenly through the whole feed.
- **Both versions written into `reshuffle.py` (2026-12-02, at the user's request)**
  - The user asked for both versions written in, with comments, to compare. They're `build_order_chunks` (Version A) and `build_order_one_at_a_time` (Version B), and both share the helper `is_finishable(sizes, blocked_pile=None)`.
  - **New finding: the chunk version needs a stricter check.** After a chunk, that pile can't go next. So if it's still the biggest pile, the gap in front of the first wall is closed, and it must fit into S gaps: **L ≤ 4 × S**, not 4 × (S + 1).
    - Simplest example: 2 Y and nothing else. With the plain check, a chunk of 1 Y passes (1 ≤ 4), but then Y can't go again, so it's stuck. With the stricter check, size 1 fails (1 > 4 × 0), and only size 2 is allowed.
    - Tested: with only the plain check, Version A failed in 16,613 of 44,550 runs. With the stricter check, it failed in none.
  - Version B doesn't need it, because it can pick the same pile again (up to 4 in a row).
  - **Stuck fallback, as the user decided earlier:** if no choice is valid, the remaining posts go on the end in one line, with a warning. Every post still needs a `feed_position`. This can only happen when the upfront check already warned. Example: 100 R and 10 Y, where both versions warn and still place all 110.
  - **Offline test:** both versions were run 30 times on every feasible start with 2 piles of 0–24 and 3 piles of 0–9, plus 57/30, 57/12, 6/1 and 40/5/5. That's 89,100 runs in all, with 0 failures: every post was placed, there was never 5 in a row, and it never got stuck. The real stage 5 test is still the user's to write.
  - The script prints each version's order as letters (`R`/`Y`) along with the longest run, so they can be compared by eye.
- **"Where does my chunk version pop ids out of the piles?" (asked 2026-12-02)**
  - In `order.append(piles[chosen].pop())`, inside `for i in range(chunk_size):`. Read it inside out: `piles[chosen]` is the chosen pile's list; `.pop()` **removes** its last id and **returns** it; `order.append(...)` adds that id to the feed. So one line both moves the id into the feed and shrinks the pile.
  - The `for` loop repeats that line `chunk_size` times. `i` isn't used; it's only there because a `for` loop needs a variable.
  - The pile shrinking is what makes the `while` loop end: once every pile is empty, there are 0 posts left.
  - That's also why each version starts with `copy_piles(...)`: without the copy, Version A would empty `source_id_map`, and Version B would get empty piles.
- **"What's wrong with the type annotation in `def count_pile_size(source_id_map:dict) -> dict =`?" (asked 2026-12-03)**
  - The annotation itself is fine. The bug is the `=` at the end: a `def` line must end with `:`. The `-> dict` part says what the function returns, and the `:` opens its body.
  - Two more bugs in that function: `.items` needs brackets, `.items()`, because it's a method being called. Without them, Python tries to loop over the method itself and crashes with `TypeError: 'builtin_function_or_method' object is not iterable`. And the function needs `return pile_size` at the end, or it returns `None`.
  - Optional, more precise annotations: `dict[str, list[int]]` for the input and `dict[str, int]` for the output. They say what's inside the dict. Python doesn't enforce annotations at all; they're notes for the reader and for VS Code.
  - Follow-up, "is that level of detail a must?": no. Plain `dict`, or no annotation at all, runs the same. For a short script like this, simple is fine. Detailed annotations start to matter in the FastAPI backend, because FastAPI **does** read them, to check incoming requests and to shape the JSON it sends back. So that's where to practise them properly.
- **"To weight the piles, do I total the sizes and divide each pile by the total? How do I use `random` for it?" (asked 2026-12-03)**
  - The fraction idea is exactly right mathematically: 57 R and 30 Y gives R a 57/87 chance. But there's no need to calculate it. `random.choices` does the division internally, so you can pass the raw sizes as weights.
  - It takes two lists, lined up by position: the options, and their weights. Example: `random.choices(["rss", "youtube"], weights=[57, 30])`. The first weight belongs to the first option.
  - It returns a **list** (it can pick several at once), so take `[0]` to get the single pick.
  - The weights are built **inside** the loop, every round, from the **allowed** piles only. The sizes shrink as posts are popped, and a refused pile must not be picked.
- **"Isn't there a built-in function that does what `copy_piles` does?" (asked 2026-12-03)**
  - Yes: `copy.deepcopy(source_id_map)`, after `import copy`. It copies the dict **and** every list inside it.
  - The trap is `source_id_map.copy()` (or `dict(source_id_map)`). That's a **shallow** copy: a new dict, but its values are the **same** list objects as the original. Popping from `piles["rss"]` would also empty `source_id_map["rss"]`.
  - Example: `a = {"rss": [1, 2]}`, `b = a.copy()`, `b["rss"].pop()`. Now `a["rss"]` is `[1]` too. With `deepcopy`, `a` stays `[1, 2]`.
  - The hand-written loop is a deep copy done by hand: `list(...)` makes a new list for each pile. Either works; `deepcopy` is shorter.
- **"What does `list(source_id_map[source_type])` do? Why not create an empty list and append to it?" (asked 2026-12-03)**
  - `list(x)` builds a **new** list holding the same items as `x`. Example: `list([4, 9, 2])` gives a separate `[4, 9, 2]`.
  - An empty list plus a `for` loop that appends each id gives exactly the same result. `list(...)` is just that loop written in one call, so either is fine.
  - What would **not** work is `piles[source_type] = source_id_map[source_type]` with no `list(...)`. That doesn't copy anything; it gives the same list a second name, so popping from one empties both.
- **"Is `MAX_RUN = 4` defining a variable?" (asked 2026-12-03)**
  - Yes. Writing the name in ALL CAPS is a Python convention meaning "this is a **constant**: set it once at the top, never change it". Python doesn't enforce it; it's a signal to the reader.
  - Why not just write `4` everywhere: a bare `4` in the code is a **magic number**. A reader can't tell what it means, and changing the rule to 3 in a row would mean hunting down every `4`. With `MAX_RUN`, it's one line to change, and every use says what it is.
- **"Why is the `while` condition 'posts are left' and not the formula `L ≤ 4 × (S + 1)`?" (asked 2026-12-03)**
  - A `while` condition answers one question: "is there still work to do?" Here the work is placing posts, so it keeps going while any pile has posts.
  - The formula answers a different question: "is this **pick** safe?" So it belongs inside the loop, as a check on each candidate, not as the loop's stop condition.
  - Using the formula as the condition would break in two ways:
    - **It never stops.** With every pile empty, the formula gives 0 ≤ 4, which is true, so the loop would run forever. In fact the loop keeps the formula true on purpose, by refusing unsafe picks, so it's true on every round and can't signal "finished".
    - **In the impossible case, it never starts.** With 100 R and 10 Y, the formula is false from the outset, so the loop body never runs and **no** post gets a position. The posts-left condition still runs, and the stuck fallback places everything.
  - Rule: the loop condition describes **when the job is finished**. The rules about **how** to do each step go inside the loop.
- **"What does `sizes_after[source_type] - 1` do?" (asked 2026-12-04)**
  - It's a "what if" test. `sizes_after` is a copy of the pile sizes, e.g. `{"rss": 57, "youtube": 30}`. The line pretends one post was taken from this pile (57 becomes 56), so the formula can check whether the piles left over could still be finished.
  - It's done on a **copy** so the real sizes don't change. Nothing has actually been picked yet; it's only a test.
  - It subtracts from a **number**, so it's `- 1`, not `.pop()`. `.pop()` only works on lists. In the user's `generate_allowed_piles`, `pile_size_copy[source].pop()` would crash with `AttributeError: 'int' object has no attribute 'pop'`, because the sizes are ints.
- **"Your `allowed` is a list; mine is a dictionary. Is that an issue?" (asked 2026-12-04)**
  - It works, but a list is the better fit. `allowed` only needs to answer "which piles may I pick from?", which is a list of names, e.g. `["rss", "youtube"]`.
  - `random.choices` wants a **list** of options and a **list** of weights, lined up by position. With a dict, you'd have to convert it first with `list(allowed_piles)` (which gives the keys).
  - The user's dict stored `piles[source]` as each value, which is the pile's actual list of ids, not a copy (see the `list(...)` question above). Nothing uses those values, so they're just extra.
  - If a dict is wanted, `{source_type: size}` would make sense, because the sizes are the weights. Then `list(d.keys())` are the options and `list(d.values())` are the weights. Either is fine; the list is the simpler one.
- **"Should `constraint_check`'s parameter be called `pile_size`, to match the `pile_size` dict in `count_pile_size`, so I can track where that dict is used?" (asked 2026-12-04)**
  - Yes, using the same name for the same **kind** of thing is good, clean practice. A reader sees `pile_size` anywhere and knows it means "a dict of source_type → number of posts".
  - The misunderstanding to avoid: the matching names don't **link** the two. Each function's variables are **local**: they exist only inside that function (its **scope**). A parameter gets whatever value is passed in the call, whatever that value was called outside.
  - Example: `constraint_check(pile_size_copy)` makes the parameter `pile_size` hold the **copy**, not the original. So the name says what kind of thing it is, not which specific dict it is.
  - Watch for a near-clash: stage 3 already has `pile_sizes` (plural), which is a **list** of numbers. `pile_size` for a dict and `pile_sizes` for a list, side by side, is easy to mix up. Renaming the stage 3 list (e.g. `size_list`) would remove the confusion.
  - **Decided (2026-12-04):** the user renamed the stage 3 list to `source_size`. `pile_size` now always means the dict.
- **"If two or more piles tie for the largest, which one does `max` choose?" (asked 2026-12-04)**
  - `max(source_size)` on a list of numbers returns the **number**, not a pile. With `[30, 30, 5]` it returns `30`, so with a tie there's nothing to choose: both piles give the same 30.
  - The formula only needs that number: L ≤ 4 × (S + 1), where S is the total minus L. With `[30, 30, 5]`, L = 30 and S = 35. Which of the two 30s counts as "the biggest" makes no difference to the answer.
  - When `max` **is** asked for an item (e.g. `max(["b", "a", "b"])` or with `key=`), it returns the **first** one it meets among equal ones. Claude's loop in `is_finishable` does the same, because it uses `>` and not `>=`, so a later equal pile never replaces the first.
  - Claude's version only tracks **which** pile is biggest because Version A's chunk check needs it (`blocked_pile`). Even there, a tie can't change the answer: if the blocked pile ties with another, the rest already holds at least L posts, so both checks pass.
  - **Trap for `constraint_check`:** with a dict, `max(pile_size)` compares the **keys**, not the sizes, so it returns `"youtube"`, the alphabetically last name. Use `max(pile_size.values())` and `sum(pile_size.values())` to get the numbers. (The user's `constraint_check` already avoids this: it copies the sizes into a list, `extract_size`, before calling `max`.)
- **"Once I have the max pile, how do I remove it from the `extract_size` list? I can't pop. Can I subtract?" (asked 2026-12-04)**
  - You can't subtract a number from a list. `extract_size - max_pile` crashes with `TypeError: unsupported operand type(s) for -: 'list' and 'int'`. `-` works on two numbers, not on a list and a number.
  - It doesn't need removing at all. The goal is a **number**, "all the other posts": `sum(extract_size) - max_pile`. It's the same line as stage 3. Example: `[30, 12, 5]` gives 47 − 30 = 17.
  - If you ever do need to remove by value, use `extract_size.remove(max_pile)`. `.remove(x)` deletes the first item **equal to** x, while `.pop(i)` deletes the item at **position** i. With a tie like `[30, 30, 5]`, `.remove(30)` takes out only one 30, which is correct. Then `sum(...)` of what's left gives the rest. That's two steps instead of one, so the subtraction is simpler.
  - Shortcut for building the list: `list(pile_size.values())` does what the `for` loop does.
  - **Two more things spotted in the same code (see next question for the rest):** `constraint_check` must end with `return` and the comparison (True or False), or it returns `None`, and `not None` is True. And in `generate_allowed_piles`, the `if not constraint_check(...)` branch was appending the pile and breaking. A failing pile should be **skipped** (`continue`). A pile is appended only after it passes every check. The fallback for "no pile allowed" belongs outside the function, when the returned list is empty.
- **"The weights are in the same order as the sources in `allowed_pile`. But how does `random.choices(allowed_pile, weights=weights)` link each weight to its source?" (asked 2026-12-04)**
  - Only by **position**. Item 0 of the weights belongs to item 0 of the options, item 1 to item 1, and so on. `random.choices` never sees the names and weights joined together; it trusts that the two lists are lined up. Two lists used like this are called **parallel lists**.
  - The user's `pile_weighting_algorithm` keeps them lined up, because it builds the weights by looping over `allowed_pile` itself, in order. Example: `allowed_pile = ["youtube", "rss"]` gives `pile_weights = [30, 57]`, so youtube has 30 tickets and rss has 57.
  - What would break it: building the weights in a different order, e.g. by looping over `pile_size` instead, which also includes piles that weren't allowed. The lists would then be out of line or of different lengths, and `random.choices` raises `ValueError` if the lengths differ, but says nothing if only the order is wrong.
  - A dict `{source: size}` would keep each pair together explicitly. `random.choices` still needs two lists, so you'd pass `list(d.keys())` and `list(d.values())`, which Python keeps in the same order.
- **Starting values for `last_pile` and `run_count`, and other issues in the first `generate_valid_reshuffle` draft (2026-12-04)**
  - `last_pile`: `None` is the convention for "nothing yet". `""` also works, because no source is called `""`, but `None` says it more clearly.
    - Because it can be `None`, the annotation became `last_pile: str | None`, which means "a string or None". With plain `str`, VS Code flagged the call as an error ("None is not assignable to str"). The script would still have run, because Python ignores annotations; only VS Code checks them.
  - `run_count`: start at `0`, because no posts have been placed. The update rule after each pick: same pile as last time → add 1; different pile → reset to 1.
  - **Outcome (2026-12-04):** the user wrote Version B in `reshuffle.py` mostly from memory, checking `ai_gen_greedy_reshuffle_algo.py` for some details, then asked Claude to finish it. That makes Version B the chosen one. Already right: `count_pile_size`, `copy_piles`, `constraint_check`, checks 1 and 2, the copy-and-subtract-1 test, the weights, `random.choices`, and the run-count update. Claude fixed the following: the inverted check-3 branch, the `while` condition, the stale `pile_size`, appending the pile's name instead of `piles[chosen].pop()`, the missing fallback, the missing `return`, the starting values, and the missing call. Claude also added a print of the order as letters. Offline test: 44,610 runs on fake 2- and 3-pile data, 0 failures.
  - **"How close was I, as a percentage?"** About 70%. Four of the six functions were fully right (`count_pile_size`, `copy_piles`, `constraint_check`, `pile_weighting_algorithm`), and `generate_allowed_piles` was right apart from the check-3 branch. The gaps were in the main loop, which is where the pieces get wired together.
  - **The user's misunderstanding about the fallback, and what corrected it.** The user had thought: "if any one pile fails the check, the order can't be finished, so give up and list the piles one after the other." But a failing check means only "taking from **this** pile **right now** would lead to a dead end". It says nothing about the other piles, and it's normal and common.
    - Example: 6 R and 1 Y. Taking Y now leaves 6 R and 0 Y, and 6 > 4 × 1, so Y fails. But R passes, so the right move is to take R. Giving up here would have ruined a perfectly solvable feed.
    - You're only truly stuck when **every** pile fails, which means the allowed list is empty. That's why the fallback goes in the main loop, which can see the whole list, and not inside the per-pile loop, which only sees one pile at a time. And it can only happen when the upfront stage 3 check already warned.
    - General rule: one candidate failing a check means "skip that candidate", not "the whole problem has failed".
- **"Testing was tedious: a function would cover some edge cases but not others, and I'd only find out when later code depended on it. Is there a more efficient way?" (asked 2026-12-04)**
  - This is the normal experience of building something with many moving parts. The fix is to find each function's problems **straight after writing it**, before anything depends on it.
  - **1. Before writing a function, write down what goes in and what comes out.** For example: "`constraint_check` takes a dict of sizes and returns True or False." Several of the draft's bugs were this kind of mismatch: the missing `return`, and appending a name where the caller needed an id.
  - **2. Straight after writing it, test it alone with tiny hand-made inputs, and write the expected answer down *before* running it.** If you work out the answer by hand first, a wrong result is obvious. Python's `assert` does this in one line: it does nothing if the condition is true, and crashes with `AssertionError` if it's false.
  - **3. Pick edge cases from a fixed checklist, rather than whatever comes to mind.** Example for `constraint_check`:
    - Normal: `{"rss": 6, "youtube": 1}` → True, because 6 ≤ 8.
    - Exactly on the limit: `{"rss": 4, "youtube": 0}` → True, because 4 ≤ 4.
    - One over: `{"rss": 5, "youtube": 0}` → False.
    - Empty: `{"rss": 0, "youtube": 0}` → True.
    - A tie: `{"rss": 3, "youtube": 3}` → True.
    - Three piles: `{"rss": 9, "youtube": 1, "x": 1}` → True, because 9 ≤ 12.
    - The checklist: normal, zero/empty, exactly on a limit, one past a limit, a tie, one item, an impossible case, more than two of something.
  - **4. Sketch the caller first, with the helpers left as stubs.** A **stub** is a function that exists but does nothing yet, e.g. its body is just `pass`. Writing the main loop first shows what each helper must take and return, before you write them. That prevents the "new function revealed what the old one needed" problem.
  - **5. For the whole algorithm, test properties rather than exact answers.** The output is random, so you can't predict it exactly. But you can check that it always holds, over many runs: every post is placed exactly once, and there's never a run of 5. That's how Claude's offline tests worked, and it's stage 5 of the plan.
  - **Follow-up, "how complex is this algorithm, from 1 to 10?" (asked 2026-12-04):** about 4. The code alone is about 3: loops, dicts and lists, with no advanced data structures. The reasoning is about 5: the pigeonhole formula, and the idea of only making picks that keep the problem finishable. Comparable interview problems are LeetCode 767 "Reorganize String" (no two equal letters side by side) and 1405 "Longest Happy String" (at most 2 in a row), both rated Medium. Hard problems usually need dynamic programming, graphs, or a proof of the best possible answer, not just any valid one.
  - **Course link:** this is what a **unit test** is (one function tested alone). Later, `pytest` runs a whole folder of these automatically, and ML pipelines are tested the same way: check the shapes and value ranges of the data at each step. Plain `assert`s in a test file are enough for now. Adding `pytest` is a cheap switch to make later.
  - Bugs in the draft: the `while` condition called `sum()` on the allowed list, which holds strings, so it raises `TypeError`, and the loop condition should be "posts are left" anyway (see the `while` question above). `weights=weights` named a variable that doesn't exist (it's `pile_weights`), so it raises `NameError`. And `pile_size` was counted once before the loop, so it went stale as posts were popped. It needs recounting every round.
- **"How did you test the algorithm after writing it?" (asked 2026-12-05)**
  - **No database.** The test script copied just the algorithm part of `reshuffle.py` (between the `ALGORITHMS START` and `END` markers) and fed it **fake piles** of made-up ids, such as `{"rss": [0..56], "youtube": [57..86]}`.
  - **Many starting sizes.** Every combination of 2 piles of 0–24 posts and 3 piles of 0–9, plus the named cases 57/30, 57/12, 6/1 and 40/5/5. Starts the formula calls impossible were skipped here and tested separately.
  - **Many runs each.** Each start was run 30 times per version, because the algorithm is random and one lucky run proves little. That's 89,100 runs in all.
  - **Three checks on every result:** (1) every id appears exactly once, so nothing was lost or duplicated; (2) the longest run of one source type is at most 4; (3) the "stuck" warning never printed.
  - **The impossible case on its own:** 100 R and 10 Y should print the warning and still place all 110 posts.
  - **Testing the test:** the chunk version was rerun with its stricter check switched off, and the test caught 16,613 failures. That proves the test can actually detect a broken algorithm, rather than passing everything.
  - This is the pattern for stage 5: fake data you control, many random runs, automatic checks rather than eyeballing, and one deliberately broken version to prove the checks work.
- **Switched to pytest unit tests (decided 2026-12-05)**
  - The user rejected the first test script as too complex. It copied code out of the algorithm file as text and ran it with `exec`, and it looped over thousands of generated inputs.
  - The user's requirements: real unit tests; 2 to 10 piles, so 9 tests for each kind of input; normal and edge-case inputs; and the ability to run one test, all tests, or all tests N times.
  - **How each requirement is met:**
    - `@pytest.mark.parametrize` turns one test function into 9 tests, one per pile count. `test_normal` and `test_edge` give 18 tests in all, named like `test_edge[3_piles]`.
    - One test: `python -m pytest "reshuffle_algorithm_tests.py::test_edge[3_piles]"`. A group: `-k edge`. All: no extra argument.
    - N times: `--count=N`, from the `pytest-repeat` plugin. Plain pytest has no repeat option. Repeats matter because the algorithm is random, so one passing run could be luck. 200 repeats (3,600 test runs) took about 17 seconds.
    - `assert condition, "message"` is the check: if the condition is false, pytest marks the test failed and shows the message.
    - `capsys` is a pytest **fixture**: a ready-made helper pytest passes in when a test asks for it by name. It captures what the algorithm prints, so the test can check that "stuck" never appeared.
  - **Choice of inputs:**
    - Normal: realistic sizes with the first pile biggest, e.g. `[57, 30, 10]`.
    - Edge: exactly at the limit, with no slack: every other pile has 1 post, and the biggest has `4 × (S + 1)`. For example, `[8, 1]` can only come out as `RRRR Y RRRR`. Any bad pick fails, so this is the hardest feasible input for each pile count.
  - **Importing instead of `exec`:** the tests use `from ai_gen_greedy_reshuffle_algo import build_order_one_at_a_time as build_order`. This only works if importing the file doesn't run anything else. So the demo at the bottom of that file now sits under `if __name__ == "__main__":`, and `import random` was added at its top (the old `exec` approach had been supplying `random` and hiding that it was missing).
  - For the user's own `reshuffle.py`: put the database read and write under `if __name__ == "__main__":` too, then change the import line in the test file. Otherwise importing it would connect to Supabase.
- **"The reshuffled list is just post ids, with no sources. Isn't that stupid?" (asked 2026-12-05)**
  - It's deliberate. The output's only job is stage 6: `UPDATE posts SET feed_position = %s WHERE id = %s`. That needs the id and its position in the list, nothing else.
  - The algorithm itself never needs to look up an id's source. It always knows the source at the moment it pops, because it pops from a pile chosen by source type, and it remembers that in `last_pile`.
  - Only **humans** (printing to eyeball it) and **tests** (counting runs) need id → source afterwards. For that, build a lookup dict once from the rows you already have, e.g. `source_of[post_id] = source_type`. That's what the test file's `longest_run` does.
  - This is a database idea from CSC343: store the **key** (the id), and look up its attributes (the source) when needed, rather than copying them around. The source already lives in the `posts` table, so copying it into the order would be a second copy that could drift.
  - The alternative, appending `(post_id, source_type)` tuples to the order, also works and is easier to print. But stage 6 and the tests would then have to unpack every tuple. Keeping plain ids is simpler.
- **Stage 6 (write) — first draft review and questions (2026-12-05)**
  - **"What does `enumerate` do?"** It hands out each item together with a counter: `enumerate(["a", "b"], start=1)` gives `(1, "a")`, then `(2, "b")`. Here that's `(feed_position, post_id)`. Without it you'd need your own counter variable, set before the loop and increased by 1 inside it. `start=1` makes the first post position 1 instead of 0.
  - **"To make all the updates roll back together, do I need an `except` or a `rollback()`?"** Neither. `with conn.transaction():` already does it: if any error escapes the block, psycopg rolls back **everything** in it and the error then stops the script. No row keeps a new position.
    - Adding `try/except` **inside** the loop would be wrong here. It would swallow the error, the block would end normally, and the other updates would commit: exactly the half-old, half-new feed we're avoiding. (`insert_posts.py` wanted partial success, so it caught errors per post; this script wants all or nothing.)
    - `conn.rollback()` by hand is only needed without `with` blocks.
  - **Bugs in the first draft:**
    - `UPDATE ... VALUES (...)` mixes in INSERT syntax. UPDATE's shape is `UPDATE posts SET feed_position = %s WHERE id = %s`.
    - ★ Without `WHERE id = ...`, an UPDATE changes **every row** in the table. Each loop would overwrite all 87 rows, and every post would end up with the last position.
    - `cur.execute(sql, post_id)` passes a bare number. The second argument must be a tuple (or dict) of values, one per `%s`, in order: `(position, post_id)`. A one-value tuple needs a trailing comma: `(post_id,)`.
- **Suggested structure:** one `with connect` block to read, then the piles and the algorithm as plain Python outside any database block, then a second `with connect` block to write. The connection is only open while it's needed, and the algorithm can be tested without the database.

## 8. Backend
[↑ Back to contents](#contents)

### Backend — what FastAPI is and the plan (2026-12-07)
[↑ Back to contents](#contents)
- **Question: "wtf is FastAPI?"**
  - Until now, every script ran once and stopped (`fetch_rss.py`, `insert_posts.py`, `reshuffle.py`). A **backend** is different: it starts and then **waits**, answering requests for as long as it runs.
  - The website can't talk to Supabase itself, because that would put the database password in every visitor's browser. So the website asks the backend, and only the backend holds the password.
  - FastAPI is the Python library for writing that waiting program. You write a normal function and put a **decorator** such as `@app.get("/posts")` on top (LEARNING: [Decorators](LEARNING.md#decorators)). Visiting `/posts` then runs that function, and whatever it returns is sent back as JSON.
  - **Type annotations matter here.** In the reshuffle script they were optional decoration. FastAPI actually reads them: `page: int` means `?page=abc` is rejected with a **422** error (the HTTP code for "your request was the wrong shape") before your function even runs.
  - **Pydantic** is the library FastAPI uses for those checks.
  - **Uvicorn** is the server program that holds the network port open and passes each request to FastAPI. `fastapi dev main.py` starts Uvicorn for you and restarts it whenever you save.
  - `/docs` is a page FastAPI builds automatically, listing every endpoint with a "Try it out" button (LEARNING: [URLs](LEARNING.md#urls-localhost-ports-paths-and-query-parameters)).
- **How it links to what you're learning:**
  - CSC343: the endpoint is a thin wrapper around one SQL query. `ORDER BY feed_position` uses the index from Phase C, and `LIMIT`/`OFFSET` is the pagination decided under A2.
  - Phase 3 Applied ML: FastAPI is the most common way to serve an ML model. A `/predict` endpoint is the same shape as `/posts`: take input, run something, return JSON. The topic filter could later sit behind an endpoint like this.
- **The plan (proposed 2026-12-07):** 0. commit the reshuffle work; 1. install FastAPI; 2. a hello-world endpoint; 3. decide the response shape (**cheap now, painful later**, because the React code is written against it); 4. the endpoint; 5. edge cases (a page past the end, `page=0`, posts with no `feed_position`); 6. test by hand in `/docs`.

### Backend — setup and environment problems (2026-12-07)
[↑ Back to contents](#contents)
- **Steps 1–2 counted as setup, so Claude did them.** Installing packages and editing `requirements.txt` is clearly setup. The hello-world `main.py` is borderline, because it's code, but it's the same few lines in every FastAPI project and the user asked. Installed `fastapi[standard]==0.165.2` (with Uvicorn); `/` returned `{"hello": "world"}` and `/docs` loaded.
- What each line of the hello-world `main.py` does: `app = FastAPI()` creates the application object, which `fastapi dev` looks for by name; `@app.get("/")` registers the function below for GET `/`; the function returns a dict, which FastAPI turns into JSON.
- The step-0 commit was already done in `b54f634`. Next time, check `git log` before suggesting a commit.
- **The reload loop:** the first run crashed over and over with `KeyboardInterrupt` and "WatchFiles detected changes in venv". The auto-reload watcher saw OneDrive touching thousands of files in `venv` and kept restarting the server. A `--reload-exclude` workaround (it needs an **absolute** path) worked; the real fix was moving the project out of OneDrive, after which plain `fastapi dev main.py` stayed up. Full write-up: LEARNING, "★ Venv inside OneDrive made the dev server restart in a loop".
- **"Why isn't FastAPI in my venv's requirements?"** It was: `requirements.txt` is a hand-kept file, not part of the venv, and FastAPI was both listed and installed. VS Code had been pointed at the global Python. (LEARNING: [requirements.txt vs the venv](LEARNING.md#requirementstxt-vs-the-venv).)
- **Changed (2026-12-07): the venv uses Python 3.13.** The rebuild after the move had picked up 3.15 from the PATH. It was recreated with `C:\Users\khush\AppData\Local\Programs\Python\Python313\python.exe -m venv venv`, giving 3.13.17, and everything still works.

### Backend — the `/posts` endpoint (2026-12-07)
[↑ Back to contents](#contents)
- **Written by Claude, at the user's request**, rather than by the user after steps 1–2.
- **Decision: the response is a wrapper, not a bare list:** `{"page": 2, "posts": [...], "has_more": true}`.
  - Rejected: a bare list `[...]`. The website could only guess it had reached the end when a page came back short or empty, and nothing could be added later without breaking the React code.
  - Adding a field to the wrapper later (say `"total"`) doesn't break anything, because old code ignores fields it doesn't read.
- **Decision: which columns are sent.** The query names each column instead of using `SELECT *`.
  - Sent: `id`, `type`, `source_type`, `source`, `title`, `url`, `author`, `body`, `published_at`, `video_id`, `view_count`, `like_count`, `comment_count`.
  - Not sent: `fetched_at` (internal bookkeeping), `feed_position` (the order of the list already shows it) and `channel_id` (not shown on the site).
  - Naming columns is SQL **projection** from CSC343: choosing which columns come back. A column added to the table later won't leak into the website by accident.
- **Decision: posts with no `feed_position` are hidden** (`WHERE feed_position IS NOT NULL`).
  - New posts inserted after the last reshuffle have a NULL position. Postgres sorts NULLs last, so without the `WHERE` they'd pile up at the end of the feed in no particular order.
  - Rejected: showing them at the end. Hiding them keeps the feed-mixing rule true for everything on screen. Running `reshuffle.py` puts them in the feed.
- **The big picture:** the browser thinks in **pages** ("give me page 3"), but the database only knows **rows**. The endpoint translates "page 3" into "rows 41 to 60, in feed order".
- **How it works, line by line** (these were also the user's questions, asked "as if building it from scratch"):
  - `PAGE_SIZE = 20` is a **constant**, so 20 isn't typed in three places.
  - **`page: int = Query(default=1, ge=1)`:** `page` must match the URL's `?page=` by name; `int` converts `"3"` to 3 or rejects `abc` with a 422; `default=1` makes `/posts` alone page 1; `ge=1` ("greater than or equal to 1") rejects `page=0` with a clear 422 instead of letting Postgres fail on a negative OFFSET with a confusing 500. `page: int = 1` alone would give the conversion and default but not the `ge=1` rule.
  - **`offset = (page - 1) * PAGE_SIZE`:** how many posts come **before** the requested page. Page 1 → 0, page 2 → 20, page 5 → 80. It's `page - 1` because pages start at 1 but skipping starts at 0.
  - **`LIMIT %s OFFSET %s`:** `OFFSET n` skips the first `n` rows of the sorted result; `LIMIT n` returns at most `n` after that. The order is filter (`WHERE`), sort (`ORDER BY`), skip (`OFFSET`), take (`LIMIT`); skipping only makes sense after sorting. With 87 posts, `LIMIT 20 OFFSET 80` gives positions 81–87. Placeholders are used as always (A6), even for numbers FastAPI has checked.
  - **`row_factory=dict_row`:** psycopg normally returns each row as a **tuple** (values only, like `(20, 'video', ...)`), which FastAPI would turn into a JSON list where React must know that position 4 is the title. `dict_row` builds a **dict** keyed by column name instead (`{"id": 20, "title": ...}`). A **row factory** is the function psycopg uses to build each row.
  - **The "+1 trick":** it asks for 21 rows. If 21 come back, there's another page, so `has_more` is true; `rows[:PAGE_SIZE]` keeps the first 20. This avoids a second `SELECT COUNT(*)` query.
  - The `with` blocks close the connection when the request is done, so connections don't pile up.
  - FastAPI converts the returned dict to JSON, including `published_at`, which becomes text like `"2026-10-17T16:09:26+00:00"`.
- **Test results (real database, 87 posts):** pages 1–4 gave 20 posts each with `has_more: true`, page 5 gave 7 with `has_more: false`, `page=0` and `page=abc` gave 422, and `/posts` with no page gave page 1.
- **Deliberately not doing yet:** a **connection pool** (reusing open connections between requests), `async` functions, **cursor pagination**, login, automated API tests. One connection per request is slower but simple, and fine for one user on a laptop.
  - Seen on 2026-12-12: each request takes 3–6 seconds. The new connection per request is the likely cause; it's in REFERENCE's TODO for before going public.

### Backend — CORS (added 2026-12-10)
[↑ Back to contents](#contents)
- Added when the React site first called the backend and the browser blocked it (NOTES §9, tree 1, path A1). How CORS works: LEARNING: [CORS and origins](LEARNING.md#cors-and-origins).
- **Written by Claude, as setup work:** `main.py` adds FastAPI's `CORSMiddleware` with `allow_origins=ALLOWED_ORIGINS` (a list holding only `http://localhost:5173`) and `allow_methods=["GET"]`. Checked with `curl`: the `Access-Control-Allow-Origin` header is present.
- **Rejected: allowing every origin (`["*"]`).** It would work, but any website could then read the feed through visitors' browsers. Listing one address is just as easy.
- **Why the addresses live in one list:** when the site is public, the deployed site's address is added there, and the `fetch` URL in React changes to the hosted backend. Nothing else about the connection changes.

## 9. Frontend
[↑ Back to contents](#contents)

### Frontend — tools and setup (2026-12-07)
[↑ Back to contents](#contents)
- **What the frontend is:** the page the visitor sees and scrolls. A browser only understands HTML, CSS and JavaScript; React is a JavaScript library that makes building a page like a feed manageable (LEARNING: [React](LEARNING.md#5-react)).
- **The tools, matched to the Python ones:**

| Python side | JavaScript side | What it is |
|---|---|---|
| Python | Node.js | Runs the language on your computer |
| pip | npm | Installs packages |
| `requirements.txt` | `package.json` | The list of packages the project needs |
| `venv` | `node_modules` | Where the installed packages live (not in Git) |
| `fastapi dev` | `npm run dev` (Vite) | Dev server that reloads when you save |

- **Question: "Is it React and Vite? And what are Create React App and Next.js?"**
  - React and Vite aren't alternatives; you use **both**. **React** is what you write the page with (components, JSX, `useState`). **Vite** creates the starter project, **translates** JSX into plain JavaScript the browser can run, and runs a dev server on port 5173 (and later builds the final files for hosting).
  - The Python parallel: React is like FastAPI (the library), Vite is like `fastapi dev`/Uvicorn (what runs it).
  - **Create React App** was the old official tool for Vite's job; it's no longer maintained. If a tutorial says `npx create-react-app`, use Vite; the React parts still apply.
  - **Next.js** is a bigger framework that adds its own server, i.e. a frontend and a backend in one. This project already has FastAPI, so it would mean two backends.
- **Decided (2026-12-07):** Vite; **plain JavaScript, not TypeScript** (TypeScript adds type annotations and catches mistakes earlier, but it's a second new thing on top of JavaScript and React; it can be added file by file later, mildly "cheap now, annoying later"); and a **`frontend/` folder** inside the project, so backend and frontend share one Git repo and one commit can change both.
- **Steps 1–2, set up by Claude at the user's request:**
  - Node.js 26.14.0 **LTS** (long-term support: the version that gets fixes for years) with `winget install --id OpenJS.NodeJS.LTS`, bringing npm 11.21.3. A terminal opened before the install won't find `node` until it's reopened.
  - `npm create vite@latest frontend -- --template react` (`react` = plain JavaScript; `react-ts` would be TypeScript), then `npm install`, which put React 19.3 and Vite 8.4 into `node_modules`.
  - `package-lock.json` records the **exact** version of every installed package, so a reinstall is identical. Commit it. (`package.json` only says `^19.3.1`: "19.3.1 or any newer 19.x".)
  - What Vite created: `index.html`, `src/main.jsx`, `src/App.jsx` (the starter page, to be replaced by the feed), CSS files and `vite.config.js`. How they fit together: LEARNING: [How a React page starts](LEARNING.md#how-a-react-page-starts).
- **Problem found: the `#` in `build#1`.** `npm run build` failed with `Could not load src/assets/hero.png`. The image was fine; Vite handles files internally as URLs, and in a URL `#` starts a bookmark, so the path got cut off at `build`.
  - **Decision (2026-12-07): rename the folder to `build1`.** Rejected: leaving it until deployment, since more things depend on the path over time (the venv, VS Code settings, Claude's chat history).
  - Claude's rename failed because VS Code had the folder open; Windows won't rename an open folder. The user renamed it with VS Code closed. The venv was rebuilt (a venv stores its own full path; see LEARNING, "`pip.exe` broken after moving the project folder"); `node_modules` didn't need rebuilding. `npm run build` now succeeds.
- **Step 3: trimming the Vite starter (2026-12-08).** The user found the counter example pointless. It's thrown away, but it's the feed in miniature: `count` becomes `posts`, `setCount` becomes `setPosts`, and the button becomes Load more.
- **"The console shows lots of errors for my trimmed `App.jsx`."** They were old messages from earlier, half-edited saves (`500`, `Failed to reload`, `viteLogo is not defined` from deleting an import before the `<img>` that used it). The current file compiled fine. See LEARNING: [Using the browser's DevTools](LEARNING.md#using-the-browsers-devtools).
- **How this links to your learning:** honestly, not much to CSC343; the database work is all behind the backend now. For Phase 3 Applied ML, a simple React page is a common way to demo a model that sits behind a FastAPI endpoint.

### Frontend — how the frontend and backend connect (2026-12-07)
[↑ Back to contents](#contents)
- **Question: "How do I connect the React frontend to the Python backend?"**
  - They aren't connected in code. They're two separate programs that **talk over HTTP**, passing JSON (LEARNING: [JSON and parsing](LEARNING.md#json-and-parsing)).
  - Python runs on **the server** (for now, the laptop on port 8000) and is the only one holding the database password. React's JavaScript is downloaded and runs **inside the visitor's browser**.
  - The trip: the browser loads the React code from Vite (5173) → React calls `fetch("http://127.0.0.1:8000/posts?page=1")` → FastAPI runs `get_posts`, queries Supabase and returns JSON → React parses it, stores the posts in state, and draws them → on scroll, the same with `page=2`.
  - **JSON is the contract between the two sides.** That's why the response shape (backend step 3) mattered.
  - **CORS** is the one extra piece: see Backend — CORS.
- **Question: "So the backend stores data and the frontend always just queries the database?"** Half right. Corrections:
  1. **The frontend never queries the database.** The chain is always browser → backend → database. If the browser could query the database, anyone could open DevTools and run `DELETE FROM posts`.
  2. **This backend doesn't store anything; it only reads.** Writing is done by the pipeline scripts (`fetch_*.py` → `insert_posts.py` → `reshuffle.py`), run on a schedule. A "like" button would be the first write endpoint (`POST /posts/5/like` running an `UPDATE`).
  3. **A backend doesn't always have a database behind it.** Its answer can come from a database, another service's API (e.g. an LLM), or pure computation (e.g. an ML model behind `POST /predict`).
  - **The frontend has logic too:** which pages are loaded, noticing the bottom of the page, choosing the card for each `type`, playing videos. Rule of thumb: the frontend handles **what the visitor sees and does**; the backend handles **anything secret, shared or trusted**.

### Frontend — the plan and how it's being built (2026-12-07 to 12-15)
[↑ Back to contents](#contents)
- **Load more first, then infinite scroll (decided 2026-12-09).** The user asked when the goal had switched from infinite scroll to a button. It hadn't: the button is a temporary build step, and that wasn't made clear.
  - It was never "one page at a time" either. Each page is **added to the end** of one list; "pages" only exist between the website and the backend.
  - Both run the same "fetch the next chunk and add it" code; only the **trigger** differs (a click, or reaching the bottom). Building the button first separates "can I load page 2" from "can I detect the bottom".
  - Rejected: going straight to infinite scroll, which mixes two new things in one step.
- **The teaching order (2026-12-08):** the user said React pieces like `useEffect` were being handed over as random instructions, and asked for architecture first, then the logic, then the React implementation, explained from the vanilla JavaScript they know. Their JavaScript had stopped at event listeners, so they went through a vanilla version line by line first (next section).
- **Decision: who writes what (2026-12-09, changed the same day).** The user first chose to write all the React code. They then asked whether that was worth the time, since the reference version is only about 100 lines.
  - The answer: short code isn't the same as little to learn; many lines exist to prevent one specific bug. But the user's formal learning is databases (CSC343) and applied ML, so only the parts with ideas that transfer are worth the effort.

  | Part | Who writes it | Why |
  |---|---|---|
  | Fetch + `useEffect` + state + Load more | **The user** | Async code, state and "when does this run?" come up everywhere, including ML work. |
  | `PostCard` (the card layout) | Claude, once the user's part works | Mostly HTML in JSX, which the user already knows. |
  | Styling | Claude | CSS the user mostly knows; doesn't build toward their goals. |
  | Infinite scroll | The user if the first part went well, otherwise Claude | Same fetch logic, different trigger. |

- **The reference file:** at the user's request, Claude's full version is in `frontend/src/ai_gen_app.jsx`, which the user doesn't look at while writing `App.jsx`. Nothing imports it.
- **Decision: hints as a "tree of paths" (2026-12-09).**
  - The user's reasoning: numbered step-by-step hints lead you down the one right path, so you never learn why the others are wrong. People learn by trial and error, but need a foundation to experiment on.
  - **How it works:** (1) foundation hints for the setup code, with why each piece exists; (2) for the logic, a tree of the main ways the code could be written; (3) the user follows a path, runs it, reports what they saw, and Claude explains why the page behaved that way.
  - **Which paths go in:** the ones that teach the most; dead ends that only waste time are left out.
  - **Is it useful?** Yes. It's close to the research idea of **productive failure**: trying and failing before being shown the solution tends to give deeper understanding. It works when failures are fast and visible (a React save updates the page in a second), and badly when they're slow or silent. It costs more time, so it's for core logic, not boilerplate.
- **Rabbit-hole alerts (decided 2026-12-15).** After the cleanup-function deep dive, the user asked whether the time had been wasted. The answer: callbacks, closures and "ignore late results" (race conditions) are foundational and transfer to Python, ML frameworks and concurrent transactions; the step-by-step StrictMode timing was React trivia, about a day deeper than needed. The user asked to be warned in future. The rule, in `CLAUDE.md`: one line saying what's worth knowing and what's safe to skip, raised once per topic, never against topics learned on purpose.
- **Lesson about the method (2026-12-15):** the cleanup function had only been mentioned in passing before a branch asked the user to write one. The user called this out, fairly. A new idea gets a short, proper introduction before a tree branch depends on it.

### Frontend — the feed's logic, from vanilla JS to React (2026-12-08 to 12-09)
[↑ Back to contents](#contents)
- **What the feed has to do, in plain steps:**
  1. When the page opens, request page 1 from `/posts?page=1`.
  2. When the answer arrives, keep its posts and show them.
  3. Remember the next page number, and whether `has_more` is true.
  4. When the user clicks Load more, request the next page and **add** its posts to the end of the list.
  5. When `has_more` is false, hide the button.
- **The same logic in vanilla JavaScript** (an illustration the user studied line by line, not project code):

  ```js
  let posts = [];       // everything loaded so far
  let page = 1;
  let hasMore = true;

  function loadPage() {
    fetch(`http://127.0.0.1:8000/posts?page=${page}`)
      .then(response => response.json())
      .then(data => {
        posts = posts.concat(data.posts);  // add, don't replace
        page = page + 1;
        hasMore = data.has_more;
        render();                          // YOU must redraw by hand
      });
  }

  function render() {
    feed.innerHTML = "";                   // wipe and rebuild
    posts.forEach(p => {
      const card = document.createElement("div");
      card.textContent = p.title;
      feed.appendChild(card);
    });
    button.hidden = !hasMore;
  }

  loadPage();                                    // once, when the script starts
  button.addEventListener("click", loadPage);
  ```

  - Every piece of it is explained in LEARNING: [template literals](LEARNING.md#template-literals), [fetch and `.then`](LEARNING.md#fetch-promises-and-then), [arrow functions](LEARNING.md#arrow-functions-the-two-forms), [callbacks](LEARNING.md#callbacks), [`concat` and `forEach`](LEARNING.md#lists-concat-foreach-and-map) and [`innerHTML`, `createElement` and `appendChild`](LEARNING.md#changing-the-page-by-hand-the-dom). The example also skipped finding `feed` and `button` with `getElementById`.
  - **"How do we make sure we show the new posts, not the old ones?"** Two jobs: `page = page + 1` makes the backend return posts 21–40 (no overlap, because the order is fixed by `feed_position`); `render()` then wipes the feed and redraws **all** 40. The wipe is what prevents duplicates. Rebuilding everything to add 20 is wasteful, and roughly the problem React handles for you.
- **The user's summary of the logic, checked (2026-12-09):** "send a GET request to FastAPI, which runs the SQL and returns the posts; parse the JSON; loop over the posts and add a card for each to the feed div, putting each field in the right place."
  - The core flow is right. Two wording fixes: GET is an HTTP method that performs a Read (LEARNING: [HTTP methods and CRUD](LEARNING.md#http-methods-and-crud)); and most fields go in as text, not HTML **attributes** (only `url` → `href` and `video_id` → the player's `src` do).
  - **Missing pieces, which became the React code's job:** which page to ask for next; keeping the old posts and adding each new page; what triggers a fetch (page load, then each click); and when to stop (`has_more`).
- **The React version maps onto the vanilla one piece by piece:** see the table in LEARNING: [Imperative vs declarative](LEARNING.md#imperative-vs-declarative).

### `App.jsx` — foundation (2026-12-09 to 12-10)
[↑ Back to contents](#contents)
- **Stage 1 of the hint method:** the setup code, written before experimenting.
- Clean out the starter first. Scratch lines left below `export default App` (a `useState` call outside any component) were breaking the page.
- **Three pieces of state, from the "missing pieces" above:**

  | State | Starting value | Why that value |
  |---|---|---|
  | `posts` | `[]` | Nothing loaded yet. An empty list, not `null`, because later code loops over it and adds to it, and both crash on `null`. |
  | `page` | `1` | The backend's pages start at 1 (`page=0` is a 422). |
  | `hasMore` | `true` | Assume there's more until the first answer says otherwise; `false` would hide the button from the start. |

- **The page skeleton:** a heading; a temporary **debug line** showing the state values (e.g. "0 posts · next page 1 · more: yes"), the easiest way to see what each tree path did; and a Load more button with no `onClick` yet.
- **What went wrong on the way**, each explained in LEARNING:
  - a blank page from a component with no `return`, then a compile error from tags side by side without one wrapper ([Components and JSX](LEARNING.md#components-and-jsx))
  - `length(posts)` instead of `posts.length`, and `Null` instead of `null` ([syntax compared with Python](LEARNING.md#javascript-syntax-compared-with-python))
  - `{hasMore}` showing nothing, fixed with a ternary ([the ternary](LEARNING.md#expressions-statements-and-the-ternary))
- **Done (2026-12-10):** the page showed the heading, "Next page : 1", "Post List length: 0", "Has more? yes" and a button that did nothing.

### `App.jsx` — tree 1: getting page 1 into `posts` (2026-12-10 to 12-12)
[↑ Back to contents](#contents)
- **Goal:** page 1's posts end up in `posts`, so the debug line says 20.
- **Hints given:** the fetch chain from the vanilla code, and the shape `useEffect(() => { ...code... }, secondArgument)`.
- **The tree:**
  ```
  GOAL: page 1's posts end up in `posts`   (debug line: "Post List length: 20")
  │
  ├── QUESTION 1: WHERE does the fetch code live?
  │   ├── A. Directly inside App, above the `return`
  │   │     ├── A1. the last .then only does console.log(data)     ◄ START HERE
  │   │     └── A2. the last .then calls setPosts(...)
  │   ├── B. Inside the button's onClick={() => { ...fetch... }}
  │   └── C. Inside useEffect(() => { ...fetch... }, ???)
  │         ├── C1. no second argument at all
  │         ├── C2. []
  │         └── C3. [page]
  │
  └── QUESTION 2: once you call setPosts, WHAT do you pass it?
        ├── i.   data
        ├── ii.  data.posts
        ├── iii. posts.concat(data.posts)
        └── iv.  old => old.concat(data.posts)
  ```
- **Checklist after each run:** the debug line, the Console (what's logged, how many times) and the Network tab (how many requests, and their URLs).
- **What each path showed:**

  | Path | What happened | Why (LEARNING) |
  |---|---|---|
  | A1, first run | CORS error: `Failed to fetch` beside `200 (OK)` | The browser blocked the answer; fixed in `main.py` (Backend — CORS). [CORS and origins](LEARNING.md#cors-and-origins) |
  | A1, after CORS | The data logged **twice**, two requests, then nothing | Code in the component body runs on every draw, and StrictMode draws twice. [StrictMode](LEARNING.md#strictmode) |
  | A2 | A run of crashes, never seen running cleanly: `Assignment to constant variable` (`setPosts = ...`), `data is not defined` in the JSX, `Objects are not valid as a React child`, `Cannot read properties of undefined (reading 'title')`, and React's own hint "Move this work to useEffect instead" | [State and setters](LEARNING.md#state-and-setters), [scope](LEARNING.md#scope-and-closures), [JSX](LEARNING.md#components-and-jsx), [side effects](LEARNING.md#side-effects-and-what-belongs-in-a-component) |
  | C, first try | `create is not a function` | The fetch was passed to `useEffect` already called. [useEffect](LEARNING.md#useeffect-and-its-second-argument) |
  | C1 | The page looked right, but requests never stopped | An effect after every draw that changes state loops. A2 would have looped the same way. [useEffect](LEARNING.md#useeffect-and-its-second-argument) |
  | C2, first try | Still endless | The `[]` had gone inside `setPosts(...)`, which ignores it |
  | C2 | Two requests (StrictMode), then none; 20 posts | `[]` runs the effect after the first draw only |
  | C3 | Same as C2 for now | `page` never changes yet; it matters for tree 2 |

- **Side findings:** the Network tab only records while it's open; extension noise; each request took 3–6 seconds (a TODO, see Backend); `data.posts` and `data["posts"]` are the same thing ([objects](LEARNING.md#objects-and-dot-access)).
- **Result (2026-12-12):** the fetch lives in `useEffect` with a second argument, so it runs once instead of looping. B was skipped as optional. Question 2's "add instead of replace" options moved to tree 2, where adding is needed.

### `App.jsx` — tree 2: the Load more button (2026-12-12 to 12-15)
[↑ Back to contents](#contents)
- **Goal:** each click adds the next 20 posts **below** the ones already there; the button disappears when `has_more` is false.
- **The tree** (Questions 5 and 6 were added on 2026-12-15, after the user pointed out that the cleanup and the disabled button had come up in chat but weren't drawn; 5d was added when the user asked why a plain conditional wouldn't do):
  ```
  GOAL: each click adds the next 20 posts below; the button vanishes at the end
  │
  ├── QUESTION 1: WHAT does the button's onClick do?
  │   ├── A. Runs a fetch itself, inside onClick
  │   └── B. Only calls setPage(page + 1), and leaves the fetching to the effect   ◄ START HERE
  │
  ├── QUESTION 2: HOW does the fetch know which page to ask for?
  │   ├── i.  the API_URL constant (?page=1 written in)                           ◄ START HERE
  │   └── ii. a URL built from `page` with a template literal
  │
  ├── QUESTION 3: WHAT do you pass to setPosts?
  │   ├── i.   data.posts
  │   ├── ii.  posts.concat(data.posts)
  │   └── iii. old => old.concat(data.posts)
  │
  ├── QUESTION 4: HOW does the button disappear at the end?
  │   ├── a. store data.has_more with the hasMore setter, and draw the button only when hasMore is true
  │   └── b. leave the button always drawn
  │
  ├── QUESTION 5: HOW do you stop StrictMode's duplicate run from adding page 1 twice?
  │   ├── a. go back to posts.concat(data.posts)
  │   ├── b. remove <StrictMode> from main.jsx
  │   ├── c. a cleanup function that marks the old run "ignore my answer"
  │   └── d. a variable outside App that remembers the last page fetched
  │
  └── QUESTION 6: HOW do you stop two Load more requests from overlapping?
      ├── a. do nothing, and click Load more several times quickly
      ├── b. a `loading` state, and disabled={loading} on the button
      └── c. hide the button while loading
  ```
- **What each path showed:**

  | Path | What happened | Why (LEARNING) |
  |---|---|---|
  | B + i | `page` went up, but the posts never changed | The effect **did** run per click (the Network tab showed it), but always fetched page 1 and replaced the list. [DevTools](LEARNING.md#using-the-browsers-devtools) |
  | B + i + 3ii | The count grew to 60, all copies of page 1; request counts didn't match clicks | Still `?page=1`; saves kept state through Fast Refresh. [Fast Refresh](LEARNING.md#vites-dev-server-hmr-and-fast-refresh) |
  | 2ii | The user's idea: a URL **function** outside `App`, called with `page`. The first attempt had no parameter, no `return`, `{page}` instead of `${page}`, and wasn't stored in a variable. The second, ``const postsUrl = (appPage) => `...?page=${appPage}` ``, was right. | [Template literals](LEARNING.md#template-literals), [functions are values](LEARNING.md#functions-are-values-storing-passing-and-returning-them) |
  | B + ii + 3ii | **Working:** `page=1` twice (StrictMode), then `page=2`, `page=3` | 3ii avoided the duplicate only by accident. [StrictMode](LEARNING.md#strictmode) |
  | 3iii | First a blank page (a debug line reading `posts[40].title` with a `posts.length > 0` check), then **40** posts at load | The setter function gets the latest list, so StrictMode's second answer is added on top. [State and setters](LEARNING.md#state-and-setters) |
  | 5c | Two attempts: Python `if` syntax with `ignore` checked before the fetch; then the check in the right place but no cleanup | [Cleanup functions](LEARNING.md#cleanup-functions), [closures](LEARNING.md#scope-and-closures) |

- **Overlapping requests matter for this project:** `old => ...` keeps every page but not their order, and the feed order comes from `feed_position`, which `reshuffle.py` arranged deliberately. See LEARNING: [Race conditions](LEARNING.md#race-conditions).
- **5c finished by Claude, at the user's request (2026-12-15).** The user asked whether this was worth the time. Answer: the duplicate only happens in development, and once requests can't overlap (6b), the cleanup protects against little in this app; the concept is worth recognising, not mastering. Claude added `return () => { ignore = true }` and removed an `ignore = true` and `else` that did nothing.
- **Tree 2 finished (2026-12-15):** Q4 with a ternary around the button (`hasMore ? <button>...</button> : null`), and Q6b with `loading` switched on at the start of the effect and off inside `if (!ignore)`, next to the other setters. The user built these from an explanation of the reference code rather than by trying every branch.
- **Q4 and Q6b explained from the reference code, at the user's request (2026-12-15).** The user read `ai_gen_app.jsx` and asked how `loading` is updated.
  - `setLoading(true)` sits at the **start of the effect**, not in `onClick`, so the very first load counts as loading too.
  - `setLoading(false)` sits **inside the ignore check**, next to the other setters. If it were outside, StrictMode's ignored run 1 answer could switch loading off while run 2's request is still in flight.
  - `if (ignore) return` at the top of the callback is the same check as wrapping the setters in `if (!ignore) { ... }`, written as an early exit.
  - The button is drawn only when `hasMore` is true (`hasMore && ...`), is `disabled={loading}`, and its label shows "Loading…" while a page is on its way.
- **Introduced before the last two branches (2026-12-15), following the "introduce first" rule:** a ternary can return JSX elements, not just text; the HTML `disabled` attribute, written in JSX as `disabled={true/false}`; and a `loading` state's life cycle (true when a request starts, false when its answer is stored). Question 6b was split into where `loading` is switched on (in `onClick`, or at the start of the effect) and where it's switched off (inside `if (!ignore)`, or outside it).

### `App.jsx` — `PostCard`, styling and infinite scroll (2026-12-16)
[↑ Back to contents](#contents)
- **The user asked Claude to build everything left** (error handling, the cards, styling and infinite scroll) and then explain the logic. This settles the open question of who writes infinite scroll: Claude, so the user could reach the milestone without another deep dive.
- **Decision: infinite scroll replaces the Load more button, using a sentinel and an `IntersectionObserver`** (how those work: LEARNING [IntersectionObserver](LEARNING.md#intersectionobserver-noticing-when-something-is-on-screen) and [useRef](LEARNING.md#useref-pointing-at-a-real-element)).
  - The idea: put an invisible marker (the **sentinel**) after the last card, ask the browser to say when it comes near the screen, and treat that like a click on Load more. Everything the user built for the button (the `page` state, the fetch effect watching `[page]`, adding with `old => old.concat(...)`, the `ignore` cleanup) is reused unchanged; only the **trigger** is new.
  - **Rejected: listening to the `scroll` event** and measuring how far down the page the visitor is. It fires dozens of times per second and needs the maths done by hand. The observer is built for exactly this question and only reports changes.
  - **The sentinel is drawn only when `hasMore && !loading && !error`.** That one condition replaces the button's `disabled={loading}` and the `hasMore` check: no sentinel, nothing to see, no request. It also prevents the race condition from tree 2, since a new page can't be asked for while one is loading.
  - **The observer effect watches `[hasMore, loading, error]`.** Each time a page finishes loading, the sentinel reappears, the effect re-runs and starts a fresh observer on it. A new observer reports straight away whether the sentinel is already visible, so if 20 posts don't fill a tall screen, the next page loads by itself.
  - **`rootMargin: '600px'`** makes the sentinel count as visible 600 px before it's actually on screen, so the next page is usually ready before the visitor reaches the bottom.
  - **`loading` moved.** It now starts as `true`, because page 1 loads from the first draw, and the observer sets it when it asks for the next page, together with `setPage`. Before, it was switched on at the start of the fetch effect, which the linter flags: setting state inside an effect causes an extra redraw, and it's cleaner to set it in the event that causes the change. Starting it as `true` matters for the sentinel too: if it started `false`, the sentinel would be drawn on the empty first page, be visible at once, and ask for page 2 before page 1 had arrived.
- **Decision: RSS bodies are converted from HTML to plain text in the browser.**
  - Found while building: the `body` column holds the feeds' raw HTML, e.g. `<p class="wp-block-paragraph">…</p>`, `<img …>` and `&#x2019;` for an apostrophe.
  - **Rejected: inserting it as HTML** (React's `dangerouslySetInnerHTML`). The HTML comes from other websites, so a feed could include a script that runs on our page, an attack called **XSS** (cross-site scripting). Images and odd site styling would also break the card layout.
  - **Chosen: `DOMParser`**, the browser's own HTML reader. It builds the elements in memory without running anything, and `textContent` keeps only the words. Then CSS shows the first 4 lines.
  - **Better later:** clean the text once, in the pipeline's normalize step, so it's stored as plain text and the first image can be kept for image cards. Added to REFERENCE's TODO. Cheap now in the browser; worth moving before going public.
- **Decision: what a card shows.** A "Satire" label on every card (the content policy says everything is labelled), the source's readable name, and the date. Text cards: title, the first 4 lines and "Read the full article". Video cards: the YouTube player, the title and "Watch on YouTube". Video descriptions aren't shown, because they're mostly hashtags (`#dogshorts #aishorts …`).
- **Error handling.** `.catch` shows "Could not load posts. Is the backend running?". The chain also checks `response.ok` first, because `fetch` only fails by itself when the network fails; a 500 from the backend counts as a successful fetch, and would otherwise crash later on unreadable JSON. A failed page isn't retried automatically, because the sentinel stays hidden while there's an error.
- **Styling:** one column 470 px wide (Instagram's width), white cards with a thin border on a light grey background, and a dark version for dark-mode systems. Videos keep a 16:9 shape with CSS `aspect-ratio`. The iframes use `loading="lazy"`, so 30 YouTube players aren't all loaded at once.
- **Checked:** `npm run build` and `npm run lint` both pass. Not yet checked in a browser at the time of writing.

## 10. Project history
[↑ Back to contents](#contents)

- **2026-09-18:** planned as an aggregator of existing content from Reddit, Instagram, TikTok and Facebook.
- **2026-09-19:** switched to generating content with AI, after every major platform turned out to block access (§4). YouTube was kept for video.
- **2026-09-23:** added RSS, after confirming it isn't blocked like the platforms. Decided to do all three kinds of text post. Wrote the content policy. Researched RSS sources.
- **2026-10-01:** RSS fetching working, in two stages. Drafted the database plan.
- **2026-10-02 to 10-07:** decided A1 to A3 and the feed ordering rule.
- **2026-11-14:** returned after about 5 weeks and found the chat history had been deleted automatically. Set up Git and GitHub. Decided A4 and A5.
- **2026-11-15:** decided A6. Connected to Supabase. Added Instagram and web images to the plan. Split the old build log into REFERENCE, LESSONS and NOTES.
- **2026-11-18:** kept the Ireland region. Wrote and ran `schema.sql`. Chose to filter bad posts in Python. Rewrote REFERENCE and NOTES so REFERENCE holds the one-line decisions and NOTES holds the full context.
- **2026-11-24 to 11-27:** wrote and ran `insert_posts.py` (Phase D) and checked the result (Phase E).
- **2026-11-27 to 12-05:** designed, wrote and tested the reshuffle algorithm, and wrote `feed_position` for every post.
- **2026-12-07:** built the FastAPI backend. Moved the project out of OneDrive and renamed `build#1` to `build1`. Created the React project.
- **2026-12-08 to 12-15:** learned React through the vanilla JS version and the "tree of paths" method. Load more working on 2026-12-13.
- **2026-12-16:** first milestone reached: the infinite-scroll feed works on the user's computer (Claude wrote the cards, styling and scroll detection).
- **2026-12-15:** consolidated the docs. General programming explanations were gathered in one place, then merged with LESSONS.md into LEARNING.md.

## 11. Future ideas
[↑ Back to contents](#contents)

These were explored out of interest. None are part of the first version.
- **Search by meaning (RAG-style semantic search):** convert each post's text into an **embedding** (a list of numbers representing its meaning), store those in a vector database such as Chroma, and let visitors search by meaning rather than exact words. This is the best fit of these ideas, at roughly 1–2 extra days.
- **An AI duplicate checker:** catch the same meme or image arriving from different sources, which `UNIQUE (url)` can't detect (see A5).
- **An AI agent that picks topics:** a program that decides what satire topics to generate each week. It would need careful limits.
- **Prompt testing:** once an LLM is chosen, compare different instructions (prompts) to see which produce the funniest results, and keep track of versions. This is directly relevant once AI generation is built.
- **Fine-tuning a model:** training a model on examples of what's funny. This is the weakest fit, because it needs a large labeled dataset and expensive hardware. Skipped.

## 12. Timeline estimate
[↑ Back to contents](#contents)

- Written on 2026-09-18, before the switch to AI generation: about 3 to 6 focused days for the first version.
- The biggest risk was judged to be putting the site online (deployment), not writing the code. That still seems true.
- Switching to AI generation removed the work of connecting to Reddit, but added the work of connecting to AI services. Revisit the estimate once those services are chosen.
- The current percentage is in REFERENCE's Status section. A per-part breakdown written on 2026-11-27 was deleted on 2026-12-15 as out of date.
