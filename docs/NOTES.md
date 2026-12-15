# Satire Feed — Notes

## How to use this file
[↑ Back to contents](#contents)

- This file holds **the full context behind every decision** in [REFERENCE.md](REFERENCE.md): why each choice was made, which options were rejected, and examples.
- Sections §1 to §6 have the same numbers and titles as REFERENCE.md, so a one-line decision there has its explanation in the matching section here.
- §7 to §9 cover things REFERENCE doesn't need: the project's history, future ideas, and the original time estimate.
- Mistakes and wrong assumptions are written up in detail in [LESSONS.md](LESSONS.md). This file links to them rather than repeating them.
- Technical terms are explained the first time they appear. The [glossary](#glossary) at the end collects all of them.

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
  - [Reshuffle — the feed ordering rule (decided 2026-10-07)](#reshuffle--the-feed-ordering-rule-decided-2026-10-07)
  - [Reshuffle — the algorithm (decided 2026-11-27 to 11-28)](#reshuffle--the-algorithm-decided-2026-11-27-to-11-28)
  - [Reshuffle — the script plan (`reshuffle.py`, planned 2026-11-28)](#reshuffle--the-script-plan-reshufflepy-planned-2026-11-28)
  - [Reshuffle — questions that came up while writing it (2026-11-28)](#reshuffle--questions-that-came-up-while-writing-it-2026-11-28)
  - [Backend — what FastAPI is and the plan (2026-12-07)](#backend--what-fastapi-is-and-the-plan-2026-12-07)
  - [Frontend — what React is and the plan (2026-12-07)](#frontend--what-react-is-and-the-plan-2026-12-07)
  - [Frontend — architecture, logic and implementation, explained from vanilla JS (2026-12-08)](#frontend--architecture-logic-and-implementation-explained-from-vanilla-js-2026-12-08)
    - [Part 1 — Architecture](#part-1--architecture)
    - [Part 2 — The logic (no React yet)](#part-2--the-logic-no-react-yet)
    - [Part 3 — The same thing in React](#part-3--the-same-thing-in-react)
  - [`App.jsx` — foundation hints (2026-12-09)](#appjsx--foundation-hints-2026-12-09)
  - [`App.jsx` — tree 1: getting page 1 into `posts` (2026-12-10)](#appjsx--tree-1-getting-page-1-into-posts-2026-12-10)
  - [`App.jsx` — tree 2: the Load more button (2026-12-12)](#appjsx--tree-2-the-load-more-button-2026-12-12)
- [7. Project history](#7-project-history)
- [8. Future ideas](#8-future-ideas)
- [9. Timeline estimate](#9-timeline-estimate)
  - [Progress estimate (2026-11-27): about 30% done](#progress-estimate-2026-11-27-about-30-done)
- [Glossary](#glossary)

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
- More detail: LESSONS → "Content policy 'no real names' was too broad".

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
- Full numbers and reasoning: LESSONS → "Tag-based political filter would have deleted good articles".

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
  - **ClickHole** writes absurd general-culture satire. Its headlines looked clean, but the full articles turned out to contain explicit sexual jokes and body horror. It stays in only if the content safety filter handles it. (LESSONS → "ClickHole cruder than its headlines suggested".)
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
- **Use `encoding="utf-8"`.** An **encoding** is the rule for turning characters into bytes in a file. Windows defaults to an older encoding (cp1252) that can't handle every character. Saying `utf-8` explicitly makes sure curly quotes and dashes are saved correctly. (LESSONS → "Console shows `?` for curly quotes and dashes".)

### Why article text comes in only two shapes
[↑ Back to contents](#contents)
- We expected three levels: the full article, a short summary plus a link, or the title only.
- When we properly parsed the feeds with code, 4 of 5 sources gave the full article, and Reductress gave the title only. Nobody gave a summary.
- This is why the database has just one `body` column that's allowed to be empty, and why the website needs only two card designs. (LESSONS → "'Three tiers' of content depth".)

### YouTube details
[↑ Back to contents](#contents)
- **Why 30 videos per run:** the feed's mixing rule (§6) says no more than 4 articles in a row. That only works if at least 1 post in 5 (20%) is a video. With about 57 articles, 30 videos gives about 34%, which is comfortably enough. With the original 10 videos it was only 15%, which didn't work. (LESSONS → "YouTube share too low for the mixing rule".)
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
- The first version of the script cached the **normalized** output instead. That meant changes to the normalize step silently had no effect, because the old cached result kept being reused. (LESSONS → "Stale cache of normalized output".)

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
- **We measured it, and it failed.** RSS articles are a few days old, but YouTube search returns videos that are 1 to 3 years old. Sorted by date, all 10 videos landed at positions 58 to 67, the very bottom of the feed. (LESSONS → "Sorting the feed by `published_at`".)
- **A popularity score didn't work either.** Only YouTube videos come with numbers (views, likes). Articles have none, so there's nothing to compare them by.
- **Ranking by likes on our own site** would be fair to every source, but a brand-new site has no likes yet, so it would give no ordering at all.
- **The chosen approach** is to mix the sources deliberately (see "Feed ordering" below) and store each post's position in a `feed_position` column.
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
- Full story: LESSONS → "`""` vs NULL under a UNIQUE constraint".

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
  - When copying Supabase's template, remove the square brackets around `[YOUR-PASSWORD]`. They mark the spot to fill in, and aren't part of the address. (LESSONS → "`[ ]` left around the Supabase password".)
- **The region:**
  - The project ended up in `eu-west-1`, which is Ireland.
  - Each request travels across the Atlantic and back, adding about 80–100 milliseconds compared with a Canadian server.
  - Supabase can't move a project to another region, so switching means creating a new project and moving the data. That was cheap while the database was empty.
  - We chose to keep Ireland (2026-11-18). The delay is too small to notice in scripts, and may only matter later if the backend runs several queries per page load.
- **`.env` and environment variables:**
  - The connection address is stored in `.env` as `DATABASE_URL`. `.env` is listed in `.gitignore`, so it's never uploaded to GitHub.
  - An **environment variable** is a named setting that a terminal keeps in memory and passes to every program started from it.
  - VS Code can copy `.env` into a terminal's environment variables when the terminal opens. Editing `.env` afterwards doesn't update that terminal, and `load_dotenv()` doesn't overwrite a variable that's already set. That's why you open a new terminal after editing `.env`, or use `load_dotenv(override=True)`. (LESSONS → "Terminal kept a stale `DATABASE_URL`".)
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
  - See LESSONS: "Closing the connection without committing silently discards every insert".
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
  - See LESSONS: "psycopg's docs never say how to make a savepoint".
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

### Backend — what FastAPI is and the plan (2026-12-07)
[↑ Back to contents](#contents)
- **Question: "wtf is FastAPI?"**
  - Until now, every script ran once and stopped (`fetch_rss.py`, `insert_posts.py`, `reshuffle.py`). A **backend** is different: it starts and then **waits**, answering requests for as long as it runs.
  - The website can't talk to Supabase itself, because that would put the database password in every visitor's browser. So the website asks the backend, and only the backend holds the password.
  - FastAPI is the Python library for writing that waiting program. You write a normal function and put a **decorator** (a line starting with `@` above a function, which registers it somewhere) such as `@app.get("/posts")` on top. Now visiting `/posts` runs that function.
  - Whatever the function returns (a list of dicts, say) is sent back as JSON.
  - **Type annotations matter here.** In the reshuffle script they were optional decoration. FastAPI actually reads them: `page: int` means `?page=abc` is rejected with a **422** error (the HTTP code for "your request was the wrong shape") before your function even runs.
  - **Pydantic** is the library FastAPI uses for those checks. You can describe a post as a class with typed fields, and FastAPI uses it to check and shape the JSON going out.
  - **Uvicorn** is the server program that holds the network port open and passes each request to FastAPI. `fastapi dev main.py` starts Uvicorn for you and restarts it whenever you save.
  - `/docs` is a page FastAPI builds automatically, listing every endpoint with a "Try it out" button. It's how you'll test before the React site exists.
- **How it links to what you're learning:**
  - CSC343: the endpoint is a thin wrapper around one SQL query. `ORDER BY feed_position` uses the index from Phase C, and `LIMIT`/`OFFSET` is the pagination decided under A2.
  - Phase 3 Applied ML: FastAPI is the most common way to serve an ML model. A `/predict` endpoint is the same shape as `/posts`: take input, run something, return JSON. The topic filter could later sit behind an endpoint like this.
- **The plan, step by step (proposed 2026-12-07, nothing decided yet beyond what's in A2):**
  0. Commit the stage 6 reshuffle work, so the backend starts from a clean commit.
  1. Install: `pip install "fastapi[standard]"` in the venv, then add the version to `requirements.txt`. `[standard]` brings Uvicorn and the `fastapi` command with it.
  2. Hello world: a `main.py` with one endpoint that returns `{"hello": "world"}`. Run `fastapi dev main.py`, open `http://127.0.0.1:8000/docs`. This proves the setup works before any database code is added.
  3. Response shape (**cheap now, painful later**: the React code will be written against it):
     - Which columns to send. `id`, `type`, `source`, `title`, `url`, `author`, `body`, `published_at`, `video_id` and the counts are useful to the website. `fetched_at`, `feed_position` and `channel_id` probably aren't.
     - Whether to send a bare list or a wrapper like `{"page": 2, "posts": [...], "has_more": true}`. The wrapper lets infinite scroll know when to stop, and adding fields to it later doesn't break anything. A bare list can't grow like that.
  4. The endpoint: connect with the same `.env` connection string as the other scripts, run the SELECT with `%s` placeholders for limit and offset, turn the rows into dicts, return them.
  5. Edge cases:
     - A page past the end should return an empty list, not an error. The website treats empty as "no more posts".
     - `page=0` or `page=-1` would make a negative offset. FastAPI can reject it with a minimum value on the parameter.
     - New posts inserted after the last reshuffle have `feed_position` NULL. Postgres sorts NULLs **last** in ascending order, so they'd quietly appear at the end. Decide: hide them with `WHERE feed_position IS NOT NULL`, or accept that.
  6. Test by hand in `/docs`: page 1, page 5 (should be empty with 87 posts), `page=0`, `page=abc`.
- **Steps 1–2 done (2026-12-07):**
  - The user asked whether the FastAPI setup counts as boilerplate under the "setup work is fine for Claude to write" rule. Answer: installing packages and editing `requirements.txt` clearly does. The hello-world `main.py` is borderline, because it's code, but it's the same few lines in every FastAPI project and the user explicitly asked. The `/posts` endpoint (steps 3–6) is real project code, so the user writes it.
  - Installed `fastapi[standard]==0.165.2` (with Uvicorn 0.55.0). Checked with FastAPI's test client: `/` returned `{"hello": "world"}` and `/docs` loaded.
  - What each line of `main.py` does:
    - `from fastapi import FastAPI` loads the library.
    - `app = FastAPI()` creates the application object. Every endpoint gets attached to it, and `fastapi dev main.py` looks for a variable called `app`.
    - `@app.get("/")` is the decorator. It means: when a browser sends a GET request to `/`, run the function below.
    - `def hello(): return {"hello": "world"}` is a normal function. FastAPI turns the dict it returns into JSON.
  - The step-0 commit was already done in `b54f634`. The TODO list hadn't been updated, so Claude suggested committing again; next time, check `git log` before suggesting a commit.
- **Question: "I'm getting some error" (2026-12-07).** The error was a `KeyboardInterrupt` traceback plus "WatchFiles detected changes in venv\Lib\site-packages\rich\...".
  - The traceback isn't a bug in `main.py`. It's the server being killed partway through starting up, over and over.
  - `fastapi dev` turns on **auto-reload**: a watcher (a library called WatchFiles) looks at every `.py` file in the project folder, and restarts the server when one changes.
  - "Every `.py` file in the project folder" includes the thousands inside `venv`.
  - The project lives in OneDrive, which syncs files in the background and touches them as it goes. That was busiest right after `pip install`, because it had just added new packages like `rich`. Each touch looks like a change, so the server restarted, and a restart that lands mid-import shows up as `KeyboardInterrupt`.
  - Fix: tell the watcher to ignore `venv`. `fastapi dev` only has `--reload-dir` (watch only these folders), and `main.py` sits in the same folder as `venv`. So we run uvicorn directly instead, which also has `--reload-exclude`:
    - `uvicorn main:app --reload --reload-exclude "$PWD\venv"`
    - `main:app` means "in the file `main.py`, use the variable `app`".
    - `$PWD` is PowerShell's current folder, so this becomes the full path to `venv`.
  - Why the path must be absolute: uvicorn stores a bare `venv` as a relative path and compares it against each changed file's full parent folders (`C:\Users\...\build#1\venv\...`). A relative path never equals an absolute one, so nothing is excluded and you get no warning. Tested: with plain `venv` the server still reloaded on a venv change. With the absolute path, it ignored venv changes and still reloaded when `main.py` was saved.
  - The deeper cause is having the venv inside OneDrive. Moving the project out of OneDrive is the full fix, but the exclude flag is enough for now.
  - **What changed (2026-12-07):** the user moved the whole project out of OneDrive and rebuilt the venv. Plain `fastapi dev main.py` then stayed up with no reload loop, so it's the start command again, and the `--reload-exclude` workaround is retired. Written up in LESSONS as "★ Venv inside OneDrive made the dev server restart in a loop".
- **Question: "wtf does `@app.get("/")` mean?" (2026-12-07)**
  - It's three pieces: `@`, `app.get`, and `"/"`.
  - `"/"` is the **path**: the part of the address after the server name. `http://127.0.0.1:8000/` has path `/`. `http://127.0.0.1:8000/posts?page=2` has path `/posts`; the `?page=2` is a separate **query parameter**, not part of the path.
  - `get` is the **HTTP method**: the kind of request. GET means "give me something" and is what a browser sends when you type an address. Others exist (POST = "here's new data", DELETE = "remove this"), and `app.post(...)` would register a function for those instead. The feed only reads, so it only needs GET.
  - `app` is the FastAPI object made on the line above, `app = FastAPI()`. It keeps a list of "this method + this path → run this function".
  - `@` makes it a **decorator**: it applies to the function defined directly below it. Here it means "add `hello` to `app`'s list, under GET `/`". It doesn't run `hello`; it just registers it.
  - So the whole thing reads: "when a GET request arrives for `/`, call `hello()` and send back what it returns."
  - What it's short for: `@app.get("/")` above `def hello()` is the same as writing `def hello(): ...` and then `hello = app.get("/")(hello)` underneath. `app.get("/")` builds a registering function, and that function is then called with `hello`. The `@` line is just the readable way to write that.
  - The function name `hello` doesn't matter to the browser; only the path does. It shows up as the label on `/docs`.
  - For `/posts`, the line will be `@app.get("/posts")`, and `page` becomes a parameter of the function below it.
- **Question: "Where is the requirements folder for my virtual environment, and why isn't FastAPI part of it?" (2026-12-07, after moving out of OneDrive)**
  - Misunderstanding: `requirements.txt` is a **file** in the project folder, not a folder inside the venv. The venv doesn't read it or update it.
  - Two separate things:
    - `requirements.txt` is a **shopping list** you keep by hand: which packages, at which versions. It's committed to Git so the venv can be rebuilt anywhere.
    - The venv's `venv\Lib\site-packages` folder is **what's actually installed**. It's not in Git and can be deleted and rebuilt at any time.
  - `pip install fastapi` changes only the second one. You have to add the line to `requirements.txt` yourself (that's what was done for `fastapi[standard]==0.165.2`).
  - `pip install -r requirements.txt` goes the other way: it reads the list and installs everything on it. That's how the venv was rebuilt after the move.
  - Checked: FastAPI **was** on the list and **is** installed in the new venv. Both the 3.15 and 3.13 global Pythons don't have it.
  - So "FastAPI is missing" means the tool showing it was looking at a global Python. VS Code had just saved `"python-envs.defaultEnvManager": "ms-python.python:system"` to `.vscode/settings.json`, which points it at system Python. The fix is "Python: Select Interpreter" → the `venv` one.
  - Side notes from the check: the rebuilt venv uses Python 3.15.2, not 3.13 like before, and everything imports fine.
  - **Changed (2026-12-07):** the user wants the venv on Python 3.13, the version it used before the move.
    - It was deleted and recreated with `C:\Users\khush\AppData\Local\Programs\Python\Python313\python.exe -m venv venv`, then `pip install -r requirements.txt`.
    - Result: Python 3.13.17, every package imports, and the hello endpoint still returns `{"hello": "world"}`.
    - Why it came out as 3.15 the first time: plain `python -m venv venv` uses whichever Python comes first on the **PATH** (the list of folders Windows searches for a command), and that's 3.15.
    - To choose a version, run that version's `python.exe` by its full path, or use `py -3.13 -m venv venv` if the Python launcher is installed. Uvicorn came in as 0.56.0 rather than 0.55.0, because only FastAPI is pinned and it accepts a range of Uvicorn versions.
- **Question: "What's the difference between `http://127.0.0.1:8000` and `http://127.0.0.1:8000/docs`?" (2026-12-07)**
  - They're the same server. Only the **path** (the part after the port) differs, and each path runs something different.
  - `127.0.0.1` means "this computer". It's also called **localhost**. Nobody else can reach it, which is fine while building.
  - `8000` is the **port**: a numbered door on the computer. The server listens on door 8000, so the URL has to name it.
  - `/` (the first link) runs **your** endpoint, the `@app.get("/")` function in `main.py`. The browser shows the raw JSON it returned: `{"hello": "world"}`. This is what the React site will call, e.g. `/posts?page=1`.
  - `/docs` is a page **FastAPI builds for you**. You didn't write it. It lists every endpoint in `main.py`, and its "Try it out" button sends a real request and shows the response. It's for you, the developer, not for visitors.
  - When you add `/posts`, it appears on `/docs` automatically, with a box for typing `page`.
- **Steps 3–6: the `/posts` endpoint (written by Claude at the user's request, 2026-12-07)**
  - The user asked Claude to write the endpoint, rather than writing it themselves after steps 1–2.
  - **Decision: the response is a wrapper, not a bare list.** It looks like `{"page": 2, "posts": [...], "has_more": true}`.
    - Rejected: a bare list `[...]`. The website could only guess it had reached the end when a page came back short or empty, and nothing could be added later without breaking the React code.
    - Adding a field to the wrapper later (say `"total"`) doesn't break anything, because old code just ignores fields it doesn't read.
  - **Decision: which columns are sent.** The query names each column instead of using `SELECT *`.
    - Sent: `id`, `type`, `source_type`, `source`, `title`, `url`, `author`, `body`, `published_at`, `video_id`, `view_count`, `like_count`, `comment_count`.
    - Not sent: `fetched_at` (internal bookkeeping), `feed_position` (the order of the list already shows it) and `channel_id` (not shown on the site).
    - Naming columns is SQL **projection** from CSC343: choosing which columns come back. It also means a column added to the table later won't leak into the website by accident.
  - **Decision: posts with no `feed_position` are hidden** (`WHERE feed_position IS NOT NULL`).
    - New posts inserted after the last reshuffle have a NULL position. Postgres sorts NULLs last in ascending order, so without the `WHERE` they'd pile up at the end of the feed in no particular order.
    - Rejected: showing them at the end. Hiding them keeps the feed-mixing rule true for everything on screen. Running `reshuffle.py` puts them in the feed.
  - **How it works, line by line:**
    - `load_dotenv()` and `os.getenv("DATABASE_URL")` are the same two lines as in `reshuffle.py`.
    - `PAGE_SIZE = 20` is a **constant** (a name for a value that never changes), so 20 isn't typed in three places.
    - `page: int = Query(default=1, ge=1)`: `page` comes from the `?page=` part of the URL. `int` means FastAPI converts the text `"2"` into the number 2, or rejects `abc`. `default=1` means `/posts` alone is page 1. `ge=1` means "greater than or equal to 1", so `page=0` is rejected with a 422 before the function runs.
    - `offset = (page - 1) * PAGE_SIZE`: page 1 skips 0 rows, page 2 skips 20, page 3 skips 40.
    - `row_factory=dict_row`: psycopg normally returns each row as a tuple, like `(20, 'video', ...)`. With `dict_row` it returns `{"id": 20, "type": "video", ...}` instead, which FastAPI can turn straight into JSON with the right names.
    - `LIMIT %s OFFSET %s` with `(PAGE_SIZE + 1, offset)`: placeholders as always (A6 safety rule), even though these values are numbers FastAPI has already checked.
    - **The "+1 trick":** it asks for 21 rows. If 21 come back, at least one post exists after this page, so `has_more = True`. `rows[:PAGE_SIZE]` then keeps only the first 20. This avoids a second query like `SELECT COUNT(*)` just to know whether there's more.
    - The `with` blocks close the connection when the request is done, so connections don't pile up.
    - The return value is a plain dict. FastAPI converts it to JSON, including `published_at`, which becomes text like `"2026-10-17T16:09:26+00:00"`.
  - **Test results (real database, 87 posts):** pages 1–4 gave 20 posts each with `has_more: true`, page 5 gave 7 with `has_more: false`, `page=0` gave 422 "greater than or equal to 1", `page=abc` gave 422 "valid integer", and `/posts` with no page gave page 1.
  - **Still to come:** CORS, when the React site first calls the backend.
- **Questions about the `/posts` code, asked "as if building it from scratch" (2026-12-07)**
  - **The big picture behind all four:** the browser thinks in **pages** ("give me page 3"), but the database only knows **rows**. The endpoint's job is to translate "page 3" into "rows 41 to 60, in feed order". `offset`, `OFFSET`, `Query` and `dict_row` are the pieces of that translation.
  - **"What does `OFFSET %s` do in the query?"**
    - `OFFSET n` tells Postgres to skip the first `n` rows of the sorted result before returning any. `LIMIT n` says to return at most `n` after that.
    - They work together. With the 87 posts sorted by `feed_position`: `LIMIT 20 OFFSET 0` is positions 1–20, `LIMIT 20 OFFSET 20` is 21–40, and `LIMIT 20 OFFSET 80` is 81–87 (only 7 are left).
    - The order of operations is: filter (`WHERE`), sort (`ORDER BY`), skip (`OFFSET`), then take (`LIMIT`). Skipping only makes sense after sorting, otherwise "the first 20" could be any 20.
    - `%s` is the usual placeholder. The actual number is passed in the tuple after the SQL.
  - **"What's `offset = (page - 1) * PAGE_SIZE` doing?"**
    - It works out the number for `OFFSET`: how many posts come **before** the requested page.
    - Page 1 → (1 − 1) × 20 = 0, so skip nothing. Page 2 → 20. Page 3 → 40. Page 5 → 80.
    - It's `page - 1` because pages start at 1 but skipping starts at 0. Before page 3 there are two full pages, not three.
  - **"What is `page: int = Query(default=1, ge=1)` doing?"**
    - Read it in three parts:
      - `page` is the name, and it must match the URL: `/posts?page=3` fills in `page`. FastAPI matches them by name.
      - `: int` tells FastAPI to convert the text `"3"` from the URL into the number 3, and to reject `?page=abc` with a 422.
      - `= Query(default=1, ge=1)` is the default value plus extra rules. `default=1` means plain `/posts` is page 1. `ge=1` means "greater than or equal to 1".
    - Why `ge=1` matters: `page=0` gives an offset of −20. Postgres refuses a negative OFFSET, so the user would get a confusing 500 "server error" instead of a clear 422 "page must be at least 1".
    - Simpler version: `page: int = 1` alone gets the conversion and the default. `Query(...)` is only needed for the extra `ge=1` rule. The alternative, an `if page < 1:` check inside the function, works too but takes more code.
  - **"What is `dict_row`?"**
    - By default, psycopg gives each row back as a **tuple**: values only, no names. In `reshuffle.py` that's why rows looked like `(5, 'rss')` and you used `row[0]` and `row[1]`.
    - FastAPI would turn a tuple into a JSON list like `[20, "video", "youtube", "clipsAI", "Gangster Dog", ...]`. React would have to know that position 4 is the title, and adding a column would shift every position.
    - `row_factory=dict_row` tells psycopg to build each row as a **dict** instead: `{"id": 20, "type": "video", "title": "Gangster Dog", ...}`. The keys are the column names from the `SELECT`.
    - A **row factory** is just "the function psycopg uses to build each row". `dict_row` is one that comes with psycopg (`from psycopg.rows import dict_row`).
    - Without it, you'd have to build each dict yourself in a loop, pairing each column name with its value.
- **Deliberately not doing yet:** a connection pool (reusing open connections between requests), `async` functions, cursor pagination, login, automated API tests. One connection per request is slower but simple, and fine for one user on a laptop.

### Frontend — what React is and the plan (2026-12-07)
[↑ Back to contents](#contents)
- **What React is, compared with what you already know:**
  - The backend is a program that answers requests. The frontend is the page the visitor actually sees and scrolls.
  - A browser only understands HTML (structure), CSS (looks) and JavaScript (behaviour). React is a JavaScript library that makes building a page like a feed manageable.
  - **Components:** you build the page from functions. A `Post` function takes one post and returns its card, and a `Feed` function returns a list of `Post` cards. It's like writing a Python function once and calling it 87 times.
  - **JSX:** inside those functions you write HTML-like tags, e.g. `<h2>{post.title}</h2>`. The `{ }` drops a JavaScript value into the HTML, a bit like an f-string.
  - **Props:** the inputs passed into a component, like function arguments. `<Post post={...} />` passes one post in.
  - **State (`useState`):** a variable React watches. The feed keeps "posts loaded so far" and "next page number" in state. When you add page 2's posts to it, React redraws the feed without you touching the page by hand.
  - **Effects (`useEffect`):** code that runs after the page appears, e.g. "fetch page 1 when the feed first shows up".
- **The tools, matched to the Python ones:**

| Python side | JavaScript side | What it is |
|---|---|---|
| Python | Node.js | Runs the language on your computer |
| pip | npm | Installs packages |
| `requirements.txt` | `package.json` | The list of packages the project needs |
| `venv` | `node_modules` | Where the installed packages actually live (not in Git) |
| `fastapi dev` | `npm run dev` (Vite) | Dev server that reloads when you save |

- **Why the CORS error will happen in step 4:** the site is served from `http://localhost:5173` and asks `http://127.0.0.1:8000`. The browser counts a different port as a different site, and by default refuses to let one site read another's answers. This protects people: otherwise any website you visit could quietly read data from other sites you're logged into. The fix goes in the **backend**: FastAPI's `CORSMiddleware` lists `http://localhost:5173` as allowed. (It's safe to leave out until then, which is why it was postponed.)
- **Proposals still to be decided:**
  - **Vite** to create and run the project. It's the current standard starter. Create React App, which older tutorials use, is deprecated. Next.js is a bigger framework that also does server-side work this project already has a backend for, so it would be overkill for now.
  - **Plain JavaScript, not TypeScript.** TypeScript adds type annotations to JavaScript, like Python's, and catches mistakes earlier. But it's a second new thing on top of JavaScript and React. It can be added later, file by file. Being honest: this is mildly "cheap now, annoying later", but learning one language at a time matters more here.
  - **A `frontend/` folder inside `build#1`,** so backend and frontend live in one Git repo and one commit can change both. The Python files stay where they are for now; moving them into a `backend/` folder is tidy but not needed yet.
  - **A "Load more" button before true infinite scroll.** The button uses the same fetching code, so getting it working first separates "can I load page 2" from "can I tell when the user reached the bottom".
  - **Question: "When did we switch from an infinite scroll feed to showing one page at a time with a Load more button? That was never the goal." (2026-12-09)**
    - The goal never changed: the finished feed is infinite scroll. The button was only proposed as a temporary build step, and that wasn't made clear enough.
    - It was never "one page at a time" either. Each new page is **added to the end** of the same list, so the visitor sees one continuous feed. "Pages" only exist between the website and the backend, as 20-post chunks; the visitor never sees page numbers.
    - Infinite scroll and a Load more button run the **same** "fetch the next chunk and add it" code. The only difference is the **trigger**: a click, or the visitor scrolling near the bottom.
    - Why the button was suggested first: if loading page 2 doesn't work, a button shows whether the fault is in fetching or in detecting the scroll. It's a debugging aid, not a feature.
    - **Decision (2026-12-09):** the user chose the button first, then swapping it for infinite scroll. Rejected: going straight to infinite scroll, which mixes two new things (fetching more, and detecting the bottom) in one step.
- **Decided 2026-12-07:** the user chose plain JavaScript and a separate `frontend/` folder, as proposed. Vite was still waiting on the explanation below.
- **Question: "What the hell is this, is it React and Vite? And what are Create React App and Next.js?" (2026-12-07)**
  - Misunderstanding: React and Vite aren't alternatives, and they aren't the same thing. You use **both**, and they do different jobs.
  - **React is what you write your page with.** It's a library: `useState`, components and JSX all come from React.
  - **Vite is the tool that runs it.** It does three jobs React doesn't:
    - It creates the starter project (folders, `package.json`, a first component).
    - It **translates** your code. Browsers don't understand JSX (`<h2>{post.title}</h2>` inside JavaScript), so Vite converts it into plain JavaScript the browser can run.
    - It runs a **dev server** on port 5173 that reloads the page when you save, and later builds the final files for hosting.
  - The Python parallel: **React is like FastAPI** (the library your code uses), and **Vite is like `fastapi dev` / Uvicorn** (the thing that runs it and reloads it). You need both.
  - **Create React App (CRA)** was the old official tool for Vite's job. It's no longer maintained, but many tutorials from before 2023 still say `npx create-react-app`. If a tutorial says that, use Vite instead; the React parts of the tutorial still apply.
  - **Next.js** is a bigger **framework** built on top of React. It adds its own server: it can run code and serve data, i.e. it's a frontend and a backend in one. This project already has a backend (FastAPI), so Next.js would mean two backends, or rewriting `main.py` in JavaScript. It also adds its own rules (file-based routing, server components) to learn on top of React.
  - So: **React + Vite** = the page plus a lightweight tool to run it, with FastAPI as the backend. That's the setup.
- **Steps 1–2 done, set up by Claude at the user's request (2026-12-07):**
  - Node.js 26.14.0 LTS installed with `winget install --id OpenJS.NodeJS.LTS`. **LTS** (long-term support) is the version that gets bug fixes for years, the safe choice. It brought npm 11.21.3.
  - A terminal that was already open won't find `node` until it's reopened, because it read the PATH before Node was installed.
  - `npm create vite@latest frontend -- --template react` created the `frontend/` folder. `--template react` means plain JavaScript; `react-ts` would have been TypeScript.
  - `npm install` read `package.json` and put React 19.3 and Vite 8.4 into `node_modules`, the same way `pip install -r requirements.txt` fills `venv`.
  - `package-lock.json` records the **exact** version of every package installed, including the packages those packages need. It **should** be committed, so that a reinstall gets identical versions. (`package.json` only says `^19.3.1`, meaning "19.3.1 or any newer 19.x".)
  - What Vite created: `index.html` (the one HTML page, with an empty `<div id="root">`), `src/main.jsx` (puts the `App` component into that div), `src/App.jsx` (the starter page, which you'll replace with the feed), CSS files, and `vite.config.js`.
  - Tested: the dev server started and served the page and all its files.
- **Problem found: the `#` in `build#1` (2026-12-07)**
  - Vite warned on every start: `The project root contains the "#" character ... which may not work`.
  - The dev server worked, but `npm run build` (which makes the final files for hosting) failed with `Could not load src/assets/hero.png`. That error points at the image, but the image is fine. The real cause is the folder name.
  - Why `#` causes trouble: Vite handles files internally as URLs, and in a URL `#` means "the rest is a bookmark within the page". So `.../build#1/frontend/src/...` gets cut off at `build`, and the file can't be found.
  - The build will be needed for hosting (deployment), so this has to be fixed before then.
  - **Decision (2026-12-07): rename the folder to `build1`.** The user chose `build1` (no `#`, no dash).
    - Rejected: leaving it until deployment. The dev server works, but every Vite start warns, other tools may also trip on `#`, and more things depend on the path over time (the venv, VS Code settings, Claude's chat-history folder).
    - Claude's attempt to rename it failed: "The process cannot access the file because it is being used by another process." VS Code had the folder open, and Windows won't rename a folder that a program has open. So the user renames it with VS Code closed.
    - After the rename, the venv must be rebuilt, because a venv stores its own full path (see LESSONS, "`pip.exe` broken after moving the project folder"). `node_modules` doesn't need rebuilding; it doesn't store its path.
    - Claude's chat history was copied ahead of time to the folder name the new path will use, so `/resume` works there.
    - **Done (2026-12-07):** the user renamed the folder. The venv was rebuilt on Python 3.13.17 (pip took over 10 minutes this time, slow but not stuck), `/posts?page=5` still returns 7 posts, and `npm run build` succeeds with no `#` warning.
- **Step 3 — how the Vite starter fits together (walkthrough, 2026-12-08)**
  - Three files, in the order the browser uses them:
    1. `index.html` is the only HTML page. Its body is just an empty `<div id="root"></div>` and a `<script>` tag that loads `src/main.jsx`.
    2. `src/main.jsx` finds that div (`document.getElementById('root')`) and tells React to draw the `App` component inside it. You'll rarely touch this file.
    3. `src/App.jsx` is the `App` component, which is everything you see. This is the file you'll replace with the feed.
  - **New JavaScript syntax in `App.jsx`, with the Python equivalent:**
    - `import { useState } from 'react'` is like `from react import useState`.
    - `function App() { ... }` is like `def App():`. Curly braces replace indentation.
    - `export default App` makes `App` importable by other files. Python does this automatically; JavaScript needs it said.
    - `const` declares a variable that won't be reassigned. (`let` is for ones that will.)
    - `const [count, setCount] = useState(0)` is **destructuring**, like Python's `a, b = some_tuple`. `useState(0)` gives back two things: the current value (`count`, starting at 0) and a function to change it (`setCount`).
    - `() => count + 1` is an **arrow function**, a short nameless function, like Python's `lambda: count + 1`.
  - **How JSX differs from HTML:**
    - `className="hero"` instead of `class="hero"`, because `class` is a reserved word in JavaScript.
    - `{count}` or `src={heroImg}` drops a JavaScript value in.
    - `onClick={...}` is given a function to run when clicked, not a string.
    - `<> ... </>` is a **fragment**: an invisible wrapper. A component must return one thing, so the fragment groups several elements without adding an extra box to the page.
  - **Why the counter updates on its own:** clicking calls `setCount`, which changes the state. React then runs `App()` again and redraws whatever changed. You never update the page by hand. Changing a normal variable (`count = count + 1`) would do nothing on screen, which is the most common beginner bug.
  - **HMR (hot module replacement):** when you save a file, Vite swaps in the new code without reloading the whole page. It's the frontend's version of `fastapi dev`'s auto-reload.
- **Question: "What file do I run to see the code changes I'm making?" (2026-12-08)**
  - Misunderstanding: with Python you run a file (`python reshuffle.py`). With React you don't run any file. You start the **dev server** once, and then look at the browser.
  - The steps: open a terminal, `cd frontend`, run `npm run dev`, and open `http://localhost:5173`. Leave that terminal running.
  - `npm run dev` doesn't name a file because it runs a **script** from `package.json`: the `"scripts"` section says `"dev": "vite"`, so `npm run dev` just starts Vite.
  - Vite then serves `index.html`, which loads `main.jsx`, which loads `App.jsx`. Every time you save any of them, the browser updates by itself (HMR). No re-running.
  - Same idea as the backend: you start `fastapi dev main.py` once and it picks up your saves. The difference is where you look: the backend's output is at `127.0.0.1:8000`, the frontend's is the page at `localhost:5173`.
  - If the page doesn't change after saving: check the terminal running `npm run dev` for errors, and the browser console (F12 → Console).
- **Question: "What are you making me do? It all seems pointless." (2026-12-08, after trimming the starter)**
  - Fair: the counter itself gets thrown away. But it's the feed's skeleton in miniature:
    - `count` (state) becomes `posts`, the list of posts loaded so far.
    - `setCount(...)` becomes `setPosts(...)`, called when a page of posts arrives. React redraws the feed, exactly as it redraws the counter.
    - The button becomes the "Load more" button. Instead of adding 1, it fetches the next page and adds those posts to the list.
  - Review of the trimmed `App.jsx`: it works. The `<h1>` wasn't added, and the leftover `<div className="ticks">` and `<section id="spacer">` are empty boxes from the starter's styling that can be deleted.
- **Question: "The console shows lots of errors for my trimmed `App.jsx` (500 errors, 'Failed to reload', `viteLogo is not defined`). Why?" (2026-12-08)**
  - Misunderstanding: the errors weren't about the current file. The browser console **keeps old messages**. Each save while code was being deleted added new ones, and they all piled up. The current file compiled fine (Vite served it with status 200).
  - What each error meant at the moment it happened:
    - `500 (Internal Server Error)` for `App.jsx`: Vite tried to translate the file just after a save and couldn't, because it was half-edited (e.g. an unclosed tag). 500 is the code for "the server failed", and here the "server" is Vite, not FastAPI.
    - `[vite] Failed to reload /src/App.jsx`: the follow-up to that 500. The new version couldn't be swapped in.
    - `ReferenceError: viteLogo is not defined`: at one save, the `import viteLogo ...` line had been deleted but the `<img src={viteLogo}>` that used it hadn't yet. Using a name that doesn't exist is a `ReferenceError`, like Python's `NameError`.
    - The yellow "An error occurred in the `<App>` component" is React reporting that the error above stopped `App` from drawing. It's a consequence, not a separate problem.
  - **How to tell old errors from current ones:** click the 🚫 "Clear console" button (or Ctrl+L), then reload the page (F5). Whatever appears after that is current. Also, the `?t=1796753...` number in each link is the save time; different numbers mean different saves.
  - Tip: in the console's settings (⚙), "Preserve log" should be **off**, so a page reload clears old messages automatically.
- **Step 4 — `useEffect`, `fetch` and promises (explained 2026-12-08)**
  - **`useEffect(() => { ... }, [])`** runs the code inside **after** the component first appears on screen. The `[]` at the end means "only once, not on every redraw". Without `[]`, fetching would set state, which redraws, which fetches again: an endless loop.
  - **`fetch(url)`** sends the request, but the answer takes time to arrive, so it can't hand back the data straight away. It returns a **promise**: an IOU for a value that will arrive later.
  - **`.then(fn)`** means "when the IOU is paid, run `fn` with the value". Two are needed:
    1. The first `.then` receives the **response** (status, headers and a body not yet read). Calling `.json()` on it reads the body and turns it into a JavaScript object, which is itself another promise.
    2. The second `.then` receives that object: `{page: 1, posts: [...], has_more: true}`.
  - Python comparison: in `requests`, `requests.get(url).json()` waits for the answer. JavaScript in the browser doesn't wait, because freezing the page while waiting would freeze the whole tab. So it says "do this later" with `.then`.
  - The expected result of step 4 is a red **CORS error** in the browser console, not data. That proves the request reached the browser's safety check, and it's fixed on the backend next.
- **How this links to your learning:** honestly, not much to CSC343. The database work is all behind the backend now. For Phase 3 Applied ML, it's a general skill: a simple React page is a common way to demo a model that sits behind a FastAPI endpoint. Mostly, this is new territory, which is why it was weighted 18% in the progress estimate.
- **Steps:** see REFERENCE, "Frontend (React)".
- **Question: "How do I connect the React frontend to the Python backend? How does that work?" (2026-12-07)**
  - Misunderstanding to clear up first: they aren't connected in code. React never imports Python, and Python never imports React. They're two separate programs that **talk over HTTP** (the same request-and-response system the whole web uses), passing JSON back and forth.
  - The key idea is **where each one runs**:
    - Python runs on **your server** (for now, your laptop on port 8000). It's the only one that holds the database password.
    - React's JavaScript is downloaded and runs **inside the visitor's browser**. It never sees the database.
  - The whole trip, step by step:
    1. You open `http://localhost:5173`. Vite sends the browser your React code.
    2. The React code starts running in the browser. Its feed component says "I need page 1".
    3. It calls `fetch("http://127.0.0.1:8000/posts?page=1")`. **`fetch`** is the browser's built-in function for sending a request from JavaScript. It's exactly what your browser did when you typed that URL by hand, just done by code.
    4. FastAPI receives it, runs `get_posts(page=1)`, queries Supabase, and sends back JSON: `{"page": 1, "posts": [...], "has_more": true}`.
    5. The browser hands that JSON to your React code, which turns it into JavaScript objects (`data.posts[0].title`).
    6. React puts the posts into **state**, and redraws the page with 20 cards.
    7. On scroll, it repeats with `page=2`, adding the new posts to the ones already in state.
  - **JSON is the shared language.** A Python dict becomes JSON text in FastAPI, and JSON text becomes a JavaScript object in React. Neither side cares what language the other is written in. This is also why the response shape (step 3 of the backend) matters: the JSON field names are the contract between the two sides.
  - **The one extra piece is CORS.** The page came from port 5173, and it's asking port 8000. The browser sends the request, but it won't let your JavaScript read the answer unless the backend's reply says "5173 is allowed". That permission is added in `main.py`, in the backend, because the server decides who may read its data.
  - **Once the site is public**, nothing about this changes except the address. The `fetch` URL becomes the hosted backend's address instead of `127.0.0.1:8000`, and CORS allows the real website's address instead of `localhost:5173`. That's why the backend address will later live in one setting, not be typed in several places.
- **Question: "So the backend holds the logic that stores data in a database, and the frontend always just queries the database? It's always a database in between?" (2026-12-07)**
  - Half right. Three corrections:
  - **1. The frontend never queries the database.** It only ever asks the **backend**, and the backend queries the database. The chain is always browser → backend → database, never browser → database. That's the whole point of having a backend: the database password stays on the server, and the server decides what anyone may see or change. If the frontend could query the database, anyone could open the browser's tools and run `DELETE FROM posts`.
  - **2. In this project, the backend server doesn't store anything.** It only reads. The writing is done by the pipeline scripts (`fetch_*.py` → `insert_posts.py` → `reshuffle.py`), which run on a schedule. So there are two separate jobs that both use the database:
    - Writing: the pipeline scripts, run by a cron job, never by a visitor.
    - Reading: `main.py`, run every time a visitor scrolls.
    - Many apps do have a backend that writes too. A "like" button, for example, would be a `POST /posts/5/like` endpoint that runs an `UPDATE`. That would be the first write endpoint here, if it's ever built.
  - **3. A backend doesn't always have a database behind it.** A backend is just "code on a server that answers requests". Its answer can come from:
    - a database (this project's `/posts`)
    - another service's API (e.g. calling an LLM to generate a satire post)
    - pure computation (e.g. an ML model: `POST /predict` sends in an image, runs the model, returns a label, with no database involved)
  - **And the frontend has logic too.** It isn't only a display. It keeps track of which pages are loaded, notices you're near the bottom, chooses the right card for each `type`, and plays the video. The rule of thumb: the frontend handles **what the visitor sees and does**; the backend handles **anything secret, shared or trusted** (passwords, the database, the feed order everyone gets).
- **Decision: a reference version, and a "tree of paths" instead of step-by-step hints (2026-12-09)**
  - **The reference file.** The user asked Claude to write its full React version in `frontend/src/ai_gen_app.jsx`, which the user won't look at while writing their own `App.jsx`. It's an answer key for review, and something to compare against afterwards. Nothing imports it; to run it instead, `main.jsx` would import it in place of `App.jsx`. It covers the current milestone (text and video cards, and the Load more button), not infinite scroll yet.
  - **Why the user wanted a new way of giving hints:** numbered step-by-step hints lead you down the one right path, so you never learn why the other paths are wrong. People learn by trial and error, but they need a foundation to experiment on first.
  - **How it works:**
    1. **Foundation first:** hints for the setup and boilerplate code, with an explanation of why each piece exists.
    2. **Then a tree:** for the part where functions get chained together, Claude draws a tree of the main ways the code could be written.
    3. **The user experiments:** they follow a path, run it, and see what the page does. If it's wrong, Claude explains why it behaves that way.
    - Eventually the right path makes sense because the wrong ones have been seen failing.
  - **Changed the same day: the user hand-writes only part of the React code.** They asked whether writing all of it was worth the time, since the reference file is only about 100 lines.
    - The answer: short code isn't the same as little to learn. Many lines exist to prevent a specific bug, such as the `ignore` flag that stops posts appearing twice. Writing it yourself means hitting the bug the fix is for.
    - But the user's formal learning is databases (CSC343) and applied ML, not frontend. So only the parts with ideas that transfer are worth the effort.

    | Part | Who writes it | Why |
    |---|---|---|
    | Fetch + `useEffect` + state + Load more | **The user** | Async code, state and "when does this run?" come up everywhere, including ML work (calling a model API, streaming results). This is where the real ideas are. |
    | `PostCard` (the card layout) | Claude | Mostly HTML in JSX. The user already knows HTML; there's little new here. |
    | Styling | Claude | CSS the user mostly knows, and it doesn't build toward their goals. |
    | Infinite scroll | The user only if the first part went well; otherwise Claude | It's the same fetch logic with a different trigger. |

    - **Agreed process:** once the user's hand-written part works, Claude steps in and writes the rest, and the user reviews it.
    - **Is the tree method useful?** Yes. It's close to the research idea of **productive failure**: trying and failing before being shown the right solution tends to give deeper understanding than being taught the right way first.
    - It works when failures are fast and visible, like React's dev server, where a save updates the page in about a second. It works badly when failures are slow or silent.
    - It costs more time than step-by-step hints, so it's worth using only for the core logic, not boilerplate.
  - **Which paths go in the tree:** the ones that teach the most, and no dead ends that only waste time. Example of a path worth including: fetching inside the component body with no `useEffect`, which loops forever. That failure is the reason `useEffect` exists.

### Frontend — architecture, logic and implementation, explained from vanilla JS (2026-12-08)
[↑ Back to contents](#contents)
- **Why this section exists:** the user (who learned raw JavaScript, HTML, CSS and flexbox a few years ago) said React pieces like `useEffect` were being handed over as random instructions. They asked for the order: architecture, then the logic, then the React implementation, from the perspective of vanilla JS. From now on, frontend explanations follow that order.

#### Part 1 — Architecture
[↑ Back to contents](#contents)
- **Vanilla JS is imperative:** you write the HTML, then JavaScript finds elements (`document.querySelector`) and changes them step by step (`el.textContent = ...`, `createElement`, `appendChild`). You are responsible for keeping the page in sync with your data.
- **React is declarative:** you never touch the page directly. You write a function that says "given this data, the page looks like this", and React makes the real page match. Whenever the data changes, React calls your function again and updates only what's different. In one line: **page = function(data)**.
- **The files:** `index.html` has one empty `<div id="root">`. `main.jsx` tells React "draw `App` inside that div". Everything else is components.
- **Components** are functions that return a piece of page (in JSX). They nest like HTML tags. The feed will be:
  - `App`: holds the data (posts loaded so far, next page, whether there are more), and draws the heading, the list and the button.
  - `PostCard`: draws one post. `App` uses it once per post.
- **Data flows one way, downward:** backend JSON → stored in `App` → handed to each `PostCard` → drawn on the page. A `PostCard` never fetches anything itself.
- **Props** are how data is handed down: `<PostCard post={p} />` looks like an HTML attribute, and arrives in `PostCard` as a function argument.
- **Re-explained slowly on request (2026-12-08): what happens when you open `localhost:5173`, step by step.** The user asked for one part at a time instead of all three at once.
  1. The browser asks Vite for the page and gets `index.html`. In a vanilla site this file holds the content. Here it holds almost nothing: an empty `<div id="root"></div>` and `<script type="module" src="/src/main.jsx">`.
  2. The browser loads `main.jsx`. It imports `App` from `App.jsx`, finds the empty div, and says `createRoot(div).render(<App />)`: "React, own this div and draw `App` in it".
  3. React **calls the function `App()`**. It returns JSX: an `<h1>` and a `<button>`.
  4. React turns that JSX into real elements (the same `createElement`/`appendChild` you'd do by hand) inside `#root`. Now you see the page.
  5. You click the button. `setCount` changes the state. React **calls `App()` again**, gets JSX with the new number, compares it with what's on screen, and updates only the button's text.
  - So in React, **all the content is produced by JavaScript**, and "redrawing" just means "React calls your function again".
  - JSX looks like HTML but is really the return value of a JavaScript function. Vite translates it into JavaScript before the browser sees it.
  - A **component** is a function whose name starts with a capital letter and returns JSX. Once written, you use it like your own HTML tag: `function App()` becomes `<App />`.

#### Part 2 — The logic (no React yet)
[↑ Back to contents](#contents)
- What the feed has to do, in plain steps:
  1. When the page opens, request page 1 from `/posts?page=1`.
  2. When the answer arrives, keep its posts and show them.
  3. Remember the next page number, and whether `has_more` is true.
  4. When the user clicks "Load more", request the next page and **add** its posts to the end of the list (not replace them).
  5. When `has_more` is false, hide the button.
- In the vanilla JS you already know, it would look roughly like this (illustration only, not project code):
  
  Everything else is fair game: the backtick string with ${page}, fetch, the arrows, .then, concat, innerHTML, forEach, createElement, appendChild and !hasMore. Also, the code uses feed and button without ever finding them on the page, which is a gap in my example. Ask about that too if you want.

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
- That's the whole feed. React doesn't change the logic, only how each line is written.
- **Questions about the vanilla code above (2026-12-09).** The user's JavaScript stopped at event listeners, so they went through this code line by line before writing the React version.
  - **"What does the backtick string with `${page}` mean?"**
    - It's a **template literal**: a string written with backticks (`` ` ``) instead of quotes. Inside it, `${...}` drops in the value of any JavaScript expression.
    - Example: if `page` is 3, then `` `http://127.0.0.1:8000/posts?page=${page}` `` becomes `"http://127.0.0.1:8000/posts?page=3"`.
    - It's the same idea as a Python f-string: `f"...?page={page}"`.
    - Without it you'd glue strings together: `"http://127.0.0.1:8000/posts?page=" + page`. Same result, harder to read.
    - Backticks only: with normal quotes, `"${page}"` stays as the literal characters `${page}`.
  - **The user's inference about `fetch` (correct):** `fetch` sends an HTTP request to the backend, and FastAPI reads it and sends back data.
    - Precisely: FastAPI matches the **path** (`/posts`) to the function decorated with `@app.get("/posts")`, and passes the part after `?` (`page=3`) in as the function's `page` argument.
  - **Promises and `.then`: "What does `.then()` do? And why are several `.then()` calls chained together?"** (answer rewritten 2026-12-09 at the user's request; the first version only covered what `fetch` returns)
    - **The problem:** a request takes time to come back. Browser JavaScript never pauses to wait, because a paused page can't scroll or respond to clicks. So `fetch` can't return the response itself.
    - **What `fetch` returns instead: a promise**, an object that stands for "a result that isn't here yet". `const x = fetch(url)` gives you the promise, never the response.
    - **What `.then` is:** a method every promise has. It takes one argument: a **callback**, a function for the promise to call later.
    - **What `.then` does, in three parts:**
      1. **Now:** it stores your function, and the code carries straight on to the next line. Nothing of yours has run yet.
      2. **Later, when the result arrives:** the promise calls your function and passes the result in as its argument (`response` in `response => ...`).
      3. **It returns a new promise** standing for whatever **your** function returns. That's what makes chaining possible.
    - **The order things happen in:**
      ```js
      console.log("1. sending request");
      fetch(url).then(response => console.log("3. response arrived"));
      console.log("2. carrying on");
      ```
      This prints 1, 2, 3. Line 3 runs before the callback, even though it's written after it.
    - **It's "when", not "if".** An `if` checks once, now. `.then` waits as long as needed. It works like `addEventListener("click", fn)`: "when X happens, call `fn`".
    - **It must be given a function.** `.then(response.json())` runs `response.json()` immediately, before any response exists, and crashes. `.then(response => response.json())` hands over instructions for later.
    - **Why chain two:** there are two waits. The first callback gets the `response` (status and headers; the body may still be downloading) and returns `response.json()`, which is another promise for the parsed body. The second `.then` waits for that and gets the data: `{page: 1, posts: [...], has_more: true}`. Each `.then` receives what the previous callback returned, after waiting for it if it's a promise.
  - **JSON: "Does `response.json()` convert the response to JSON because FastAPI returns a Python dictionary? Why can't FastAPI just send JSON directly?"**
    - Misunderstanding: FastAPI **does** send JSON. It converts the Python dict into JSON **text** before sending, because only text (bytes) can travel over the network, not a Python dict.
    - `response.json()` goes the **other** way: it reads that JSON text and turns it into a **JavaScript object** you can use (`data.posts[0].title`). This is called **parsing**.
    - So the journey is: Python dict → (FastAPI) JSON text → network → (`response.json()`) JavaScript object.
    - No file is sent. The JSON text is the body of the HTTP response. It's the same text a `.json` file would contain, just never saved to disk.
    - Python has the same method: `requests.get(url).json()` turns the JSON text into a Python dict.
  - **The arrow function: "Am I right that `response => response.json()` takes a parameter called `response` and converts it in its body? And does this really need to be wrapped in a function?"**
    - The reading is right: it takes `response` and returns `response.json()`.
    - It **must** be a function. `.then` needs instructions to run **later**, when the response exists. Writing `.then(response.json())` would try to run `response.json()` **now**, before there is any response, and crash.
    - It doesn't have to be anonymous. A named function works the same:
      ```js
      function toData(response) {
        return response.json();
      }
      fetch(url).then(toData)    // pass the function itself, without ()
      ```
    - A one-line arrow function without `{ }` **returns its result automatically**. With `{ }` you must write `return` yourself: `response => { return response.json(); }`. Forgetting that `return` is a classic bug: the next `.then` receives `undefined`.
  - **Follow-up: "If `.then()` only runs once the data arrives, what's the difference between `.then(response => response.json())` and `.then(response.json())`?"**
    - Misunderstanding: that `.then` delays **whatever is written inside its brackets**. It doesn't. JavaScript always works out a function's arguments **first, immediately**, then calls the function with them. `.then` can only delay something if what it receives is a **function** it can call later.
    - `.then(response.json())`: to work out the argument, JavaScript runs `response.json()` **right now**, before any request has finished. There's no variable called `response` at that point, so it crashes with `ReferenceError: response is not defined`.
    - `.then(response => response.json())`: the argument is a function, a set of instructions, and creating it runs nothing. `.then` stores it, and when the response arrives, `.then` calls it and **passes the response in** as the `response` parameter. That's the only way `response` gets a value.
    - It's the same rule as event listeners, which the user knows:
      ```js
      button.addEventListener("click", handleClick);    // runs on each click
      button.addEventListener("click", handleClick());  // runs ONCE, immediately, at page load
      ```
      With `()`, you run the function now and hand over its result. Without `()`, or wrapped in an arrow function, you hand over the function to be run later.
    - Analogy: telling a delivery driver "when the parcel arrives, open it" (a function: instructions for later) versus trying to open the parcel yourself now, before it exists.
  - **Follow-up: "So `.then()` with a function inside is like a shorter if-else, and without a function it's no different from code running on the next line?"**
    - **Second half: right.** Without a function, the code inside the brackets runs immediately, in order, like any normal line. (`.then` then receives a plain value it can't call, and ignores it.)
    - **First half: not quite.** An `if` is a check made **once, right now**: if the data isn't there yet, the `if` is simply false and never checks again. `.then` isn't a check; it's **"when"**, not **"if"**. It waits, for as long as it takes, and runs the function the moment the data arrives.
    - The closer comparison is `addEventListener`: "when this event happens, run this". `.then` is "when this request finishes, run this". Both register a function to be called later by something else. A function handed over to be called later is called a **callback**.
  - **The rest of the code: the user's reading, checked (2026-12-09)**
    - **`.concat()` (right):** it adds the new posts to the end of the list. Precisely, it builds a **new** list (old + new) and leaves the old one unchanged, which is why the result is assigned back: `posts = posts.concat(data.posts)`.
    - **`forEach` (right):** it loops over the posts and runs the code once per post. `posts` is a **list (array) of objects**, one object per post, not a single object.
    - **`innerHTML` (didn't know):** the HTML inside an element, as text. Reading it gives you that HTML; setting it replaces everything inside. `feed.innerHTML = ""` deletes every card inside `feed`.
      - Follow-up, "what's 'HTML text'?": it means the HTML **code**, the tags written out as a string, exactly as you'd type them in an `.html` file. Example: if the page has
        ```html
        <div id="feed">
          <div>Gangster Dog</div>
          <div>Man Wins Award</div>
        </div>
        ```
        then `feed.innerHTML` is the string `"<div>Gangster Dog</div><div>Man Wins Award</div>"`: everything **between** the feed's opening and closing tags, including the tags.
      - Setting it works the other way: `feed.innerHTML = "<p>Hi</p>"` makes the browser read that string as HTML and replace the contents with a real paragraph.
      - `feed.innerHTML = ""` replaces the contents with nothing. The two cards are gone; the `feed` div itself stays, empty, because "inner" means only what's inside it.
      - Compare `textContent`, which is only the visible words with no tags: `"Gangster DogMan Wins Award"`.
  - **Question: "We replace the feed's HTML with an empty string, then type out the `createElement`/`appendChild` code. When does that code get inserted back into the feed's HTML?"**
    - Misunderstanding: those lines aren't HTML code waiting to be inserted. They're JavaScript **instructions that build real elements directly**. There's no separate insertion step later: `feed.appendChild(card)` **is** the insertion, and it happens once per post, inside the loop.
    - **Two different ways to put things on a page:**
      1. Write HTML as a **string** and hand it to `innerHTML`, which the browser turns into elements.
      2. Build **element objects** with `createElement`, then attach them with `appendChild`. No HTML string is ever written.
      - The example uses way 1 only to **empty** the feed (`innerHTML = ""`), and way 2 to **build** the cards.
    - **What happens, in order, when `render()` runs with 2 posts:**
      1. `feed.innerHTML = ""` → the feed is now empty on screen.
      2. Loop, post 1: `createElement("div")` makes an empty div in memory (not on screen) → `card.textContent = p.title` writes the title into it → `feed.appendChild(card)` puts it inside the feed. **It's on screen now.**
      3. Loop, post 2: the same three steps; the second card appears under the first.
      4. After the loop: `button.hidden = !hasMore` hides the button if there are no more pages.
    - Afterwards, the page's HTML is `<div id="feed"><div>Gangster Dog</div><div>Man Wins Award</div></div>`, exactly as if those tags had been written in the HTML file.
    - **`createElement` (nearly):** it creates a new element **in memory only**. Nothing appears on the page yet.
    - **`appendChild` (right):** it puts that element inside `feed`, as its last child. That's the moment the card appears.
    - **`feed` and `button` (half right):** the HTML would define them with a unique `id`, e.g. `<div id="feed">`. But JavaScript still has to **find** them before using them: `const feed = document.getElementById("feed");`. The example skipped those lines. (Browsers do quietly make a global variable for each `id`, an old quirk, but code shouldn't rely on it.) An `id` is used rather than a class because it's unique; `querySelector(".feed")` with a class would just return the first match.
  - **Question: "How do we make sure we show the new posts, not the old ones? `page = page + 1` makes the backend's offset move on, but that still doesn't ensure we're not showing existing posts."**
    - There are two separate jobs, and `page = page + 1` only does the first.
    - **Job 1, fetching only new posts:** `page = page + 1` means the next request asks for page 2, so the backend uses `OFFSET 20` and returns posts 21–40. The order is fixed by `feed_position`, so page 2 never overlaps page 1. This part was understood correctly.
    - **Job 2, showing them:** `render()` doesn't try to add only the new posts. It **wipes the feed and redraws every post in `posts`**, old and new:
      1. `feed.innerHTML = ""` removes all 20 existing cards.
      2. `forEach` creates and appends a card for all 40 posts in the list.
      - The old 20 are redrawn in the same place, and the new 20 appear under them, so it looks like 20 were added.
    - **The wipe is what prevents duplicates.** Without `feed.innerHTML = ""`, the second `render()` would append all 40 again under the first 20: 60 cards, with posts 1–20 shown twice.
    - Page 1's posts are never fetched again. They stay in the `posts` variable in memory; only the cards on screen are rebuilt.
    - Rebuilding 40 cards to add 20 is wasteful, and gets worse as the list grows. It's simple, though, and it's roughly the problem React handles for you (it adds only the cards that are new).
  - **Question: "If you put a function inside a method like `.then()`, the code in that function only runs when the method decides to run it, so the method acts like a gatekeeper. Is that true for other methods too, not just `.then()`?"**
    - **Mostly right, and yes, it's general.** Handing a function to another function is called passing a **callback**. Once handed over, your code no longer decides when it runs: the method you gave it to does. That's the "gatekeeper" part.
    - **The correction: "gatekeeper" suggests it always runs later, or once, or only if a condition is met.** It doesn't. Each method has its own rule for **when** and **how many times** it calls your function:

      | Method | When it calls your function | How many times |
      |---|---|---|
      | `.then(fn)` | later, when the result arrives | once |
      | `addEventListener("click", fn)` | later, on every click | 0 to many |
      | `setTimeout(fn, 1000)` | later, after 1 second | once |
      | `posts.forEach(fn)` | **right now**, before the next line runs | once per item |
      | `posts.map(fn)` | **right now** | once per item |

    - So `forEach` is a callback that **isn't** delayed: it runs immediately, once per post. What all of these share is only that **the method calls your function, not you**, and passes in whatever it wants your function to have (`response` for `.then`, the click event for `addEventListener`, each post for `forEach`).
    - **The rule that makes it work is the same everywhere:** pass the function itself (`fn`, or `x => ...`), not its result (`fn()`). With `()`, it runs immediately, before the method even starts, and the method gets back a value it can't call.
    - React uses the same pattern: `onClick={() => setCount(count + 1)}` hands React a function to call on each click.
- **The user's summary of the feed's logic, checked (2026-12-09)**, before writing the React version. Their summary: send an HTTP GET request to FastAPI, which runs the SQL query and returns the posts. The JS parses the JSON into a JS object, then loops over the posts and adds a card for each one to the feed div, putting each post field into the right place in the card.
  - **The core flow is right**: request → FastAPI → SQL → JSON back → parse → loop → one card per post in the feed div.
  - **Terminology: GET is an HTTP method, not a CRUD operation.** CRUD (Create, Read, Update, Delete) names the four kinds of data operation. HTTP methods map onto them: GET = Read, POST = Create, PUT/PATCH = Update, DELETE = Delete. So "a GET request, which is a Read" is the precise version.
  - **Terminology: most post fields don't go into HTML attributes.** In HTML, an *attribute* is a setting inside a tag, like `href` in `<a href="...">`. The title and body go in as the element's **text**, between the tags. Only some fields become attributes: `url` → the link's `href`, and `video_id` → part of the YouTube player's `src`. And not every field is shown: `id` is only used to tell posts apart.
  - **Missing pieces**, which are most of what the React code has to handle:
    1. **Which page:** the request carries a page number (`?page=2`), so the code must remember which page it's on.
    2. **Keeping the old posts:** each response holds only 20 posts. The code keeps a growing list of everything loaded so far and adds each new page to it.
    3. **What triggers a fetch:** page 1 is fetched when the page first loads, and each later page when Load more is clicked.
    4. **When to stop:** `has_more` from the response decides whether the button stays visible.
  - **One React difference to expect:** "go to the feed div and add cards" is the vanilla way. In React you don't find the div or add cards yourself; you describe what the feed should contain given the list, and React updates the div. The tree hints will show what that means in practice.

#### Part 3 — The same thing in React
[↑ Back to contents](#contents)
- Each vanilla piece maps to one React piece:

| Vanilla JS | React | Why it changes |
|---|---|---|
| `let posts = []` plus calling `render()` by hand | `const [posts, setPosts] = useState([])` | See below. |
| `render()` with `createElement` and `appendChild` | the JSX the component returns, with `posts.map(p => <PostCard post={p} />)` | You describe the list; React builds the elements. |
| `button.addEventListener("click", loadPage)` | `<button onClick={loadPage}>` | Same idea, written on the tag. |
| `loadPage()` once at the end of the script | `useEffect(() => { loadPage() }, [])` | See below. |
| `fetch(...).then(...).then(...)` | exactly the same | React doesn't touch `fetch`. |
| `document.querySelector("#feed")` | not needed | React finds and updates the elements for you. |

- **Why `useState` instead of `let`:** React redraws by calling your component function again. A `let` inside the function is re-created on every call, so it would reset to `[]` each time. And changing a `let` doesn't tell React anything, so nothing would redraw. `useState` gives you a variable that React **remembers between calls**, plus a setter (`setPosts`) that **changes it and triggers the redraw**. So `setPosts(...)` replaces both `posts = ...` and `render()`.
- **Why `useEffect` exists:** in vanilla JS, a script's top-level code runs once. In React, the component function runs on **every** redraw. If you called `loadPage()` directly inside `App`, it would fetch, the posts would arrive, `setPosts` would redraw, the redraw would call `loadPage()` again, and so on forever. `useEffect(fn, [])` means "run `fn` once, after the first draw". It's React's version of "run this when the page loads", and the empty `[]` is what makes it "once".
- **`.map` instead of `forEach`:** `forEach` runs code per item. `map` builds a **new array** from each item, here an array of `<PostCard>` tags, which JSX can draw directly. React also wants a `key` on each one (`key={p.id}`) so it can tell posts apart when the list grows.
- **Adding instead of replacing:** in vanilla JS it was `posts.concat(data.posts)`. In React it's the same idea inside the setter: `setPosts(old => old.concat(data.posts))`. Passing a function (`old => ...`) gets the latest list even if two loads overlap.
- **The order to build it:** fetch page 1 and log it (step 4, which will hit the CORS error) → store it with `useState` and show the titles with `.map` → a `PostCard` component → the "Load more" button with `page` and `hasMore` in state → infinite scroll → styling.

### `App.jsx` — foundation hints (2026-12-09)
[↑ Back to contents](#contents)
- **Stage 1 of the hint method:** the setup code the user writes before experimenting with the logic. Each piece comes with why it's there.
- **Clean out the old code first.** `App.jsx` still had the Vite counter, plus some scratch lines pasted below `export default App` (a `useState` call and a `<button>`). Calling `useState` outside a component function breaks the page, because React only allows it while it's drawing a component.
- **The import line.** `useState` is needed now. `useEffect` will be needed later; it can be added to the same import when it's needed.
- **The component.** `function App() { ... return (...) }` plus `export default App`. Same reason as before: `main.jsx` imports `App` and draws it into `<div id="root">`.
- **Question: "What's the purpose of the `root` id?" (2026-12-10)**
  - `index.html` is almost empty. Its `<body>` holds one empty `<div id="root"></div>` and a script tag that loads `main.jsx`.
  - `main.jsx` then does the vanilla step from the feed example: `document.getElementById('root')` finds that div. `createRoot(...)` hands it to React, and `.render(<App />)` tells React to draw `App` inside it.
  - So `root` is the **one spot in the HTML that React owns**. Everything React draws (the heading, the cards, the button) ends up inside that div. Open the browser's Elements tab and you'll see the whole page nested inside `<div id="root">`.
  - It's the same job `feed` did in the vanilla code: an empty container that JavaScript finds by id and fills. The difference is that you do it once, in `main.jsx`, and React fills it from then on.
  - **Why "root":** the components form a tree (`App` contains `PostCard`s, which contain headings and links), and this div holds the top of that tree. The name itself is only a convention. It would work with `id="banana"`, as long as `index.html` and `main.jsx` use the same name.
  - **Why not draw straight into `<body>`:** browser extensions and other scripts sometimes add their own elements to `<body>`, and React would fight with them over it. A div of its own keeps React's area separate.
  - You'll rarely touch `index.html` or `main.jsx` again. All the user's work happens inside `App.jsx`.
- **Three pieces of state, from the "missing pieces" in the user's logic summary:**

  | State | Starting value | Why that value |
  |---|---|---|
  | `posts` | `[]` | Nothing loaded yet. An empty list, not `null`, because later code loops over it and adds to it, and both crash on `null`. |
  | `page` | `1` | The first page to fetch. The backend's pages start at 1 (`page=0` is a 422 error). |
  | `hasMore` | `true` | Before the first answer arrives, assume there's more. If it started `false`, the button would be hidden from the start. |

  - Each is written `const [name, setName] = useState(startingValue)`. It's React's version of `let posts = []`, with a setter that also redraws the page.
- **The page skeleton (the JSX the component returns):**
  - a heading
  - a temporary debug line that shows the state values, e.g. "0 posts loaded, next page 1, more: yes". Seeing the state on screen is the easiest way to check each path in the tree later.
  - a button labelled Load more, with no `onClick` yet. What it does is a branch of the tree.
  - JSX shows a JS value inside `{ }`. A `true`/`false` value shows as nothing, so it needs turning into words (e.g. with `? :`).
- **Done when:** `localhost:5173` shows the heading, the debug line with the starting values, and a button that does nothing when clicked.
- **Question: "Is step 4 telling me what to do, or showing me the output? I've run localhost and I can't see anything." (2026-12-10)**
  - Step 4 is something to write: the `return ( ... )` inside `App`. The blank page was expected at that point.
  - **Why the page was blank:** the function had the three `useState` lines and no `return`. A component's `return` **is** what appears on screen. No `return` means React draws nothing, with no error.
  - **The one rule for the `return`:** it must hand back **one** outer element. Several elements side by side get wrapped in one parent: a tag like `<main>`, or an empty `<>...</>` (a **fragment**, a wrapper that adds no tag of its own to the page).
  - Inside, it's normal HTML tags, plus `{ }` wherever a JS value should appear, e.g. `<p>next page: {page}</p>`.
  - Small note on the user's code: the setter was named `setHasmore`. It works, but the convention is `set` + the variable name with its capital, `setHasMore`.
- **Review of the user's first `return` (2026-12-10): three problems**
  1. **No single wrapper.** The heading, two paragraphs and button sat side by side directly in `return ( )`. Vite refuses to compile it ("Adjacent JSX elements must be wrapped in an enclosing tag"). The reason: `return` can hand back only one value, and each JSX tag becomes one value, so four tags side by side is like `return a b c d`. Wrapping them in `<>...</>` or `<main>...</main>` makes them one.
  2. **`length(posts)` is a Python habit.** Python uses a function, `len(posts)`. In JavaScript, length is a **property** of the list, read with a dot and no brackets: `posts.length`. There's no `length()` function, so `length(posts)` crashes with `ReferenceError: length is not defined`.
  3. **`{hasMore}` shows nothing.** React draws `true`, `false`, `null` and `undefined` as nothing, on purpose, so that `{condition && <Tag />}` can hide things. To see it, turn it into text: `{hasMore ? "yes" : "no"}`.
- **Question: "What does `hasMore ? "yes" : "no"` do?" (2026-12-10)**
  - It's the **ternary operator**: an if/else squeezed into one value. Read it as "is `hasMore` true? If so, `"yes"`, otherwise `"no"`."
  - The pattern is `condition ? valueIfTrue : valueIfFalse`. The `?` follows the question; the `:` separates the two answers.
  - It does the same as this if/else:
    ```js
    let text;
    if (hasMore) {
      text = "yes";
    } else {
      text = "no";
    }
    ```
  - Python has the same thing, written in a different order: `"yes" if has_more else "no"`.
  - **Why not just write an if/else inside the JSX?** The `{ }` in JSX only accepts an **expression**, meaning something that produces a value (`page`, `posts.length`, `1 + 2`). An `if` is a **statement**: it does things but doesn't produce a value, so `{ if (hasMore) ... }` is a syntax error. The ternary produces a value, so it fits.
  - **Follow-up: "You can write a question mark just like that, without putting it in a string?"** It depends which side of the `{ }` it's on. In `<p>Has more? {hasMore ? "yes" : "no"}</p>` there are two question marks doing different jobs:
    - **Outside the braces, everything is plain text** that appears on screen exactly as typed, like in an HTML file. No quotes are needed; quotes there would appear on screen too. The first `?` is just a character in "Has more?".
    - **Inside the braces, everything is JavaScript.** The second `?` is the ternary operator: code, never shown. That's also why `"yes"` and `"no"` need quotes: inside the braces they're JS strings, and without quotes JS would look for variables called `yes` and `no`.
    - Rule of thumb: in JSX, `{` switches from HTML into JavaScript, and `}` switches back.
- **Stage 1 done (2026-12-10):** the page shows the heading, "Next page : 1", "Post List length: 0", "Has more? yes" and a button that does nothing.

### `App.jsx` — tree 1: getting page 1 into `posts` (2026-12-10)
[↑ Back to contents](#contents)
- **Goal:** page 1's posts end up in the `posts` state, so the debug line says 20. The Load more button gets its own tree afterwards.
- **Shapes given as hints:** the fetch chain from the vanilla code (`fetch(url).then(response => response.json()).then(data => ...)`), with the URL `http://127.0.0.1:8000/posts?page=1`; and `useEffect(() => { ...code... }, secondArgument)`, imported alongside `useState`.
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
- **Why A1 first:** every path hits the same wall first (the CORS error, since `main.py` doesn't allow `localhost:5173` yet), and A1 is the simplest place to meet it.
- **What to check after each run:** the debug line (the length, and whether it changes by itself), the browser Console (what's logged and how many times), and the Network tab filtered to `posts` (how many requests went out).
- **What the user reports:** what they saw, not whether they think it's right. Claude explains why the page behaved that way.
- Results of each path are recorded below as they're tried.
- **Path A1 result (2026-12-10): the CORS error.** The console showed three red lines:
  - `Access to fetch at 'http://127.0.0.1:8000/posts?page=1' from origin 'http://localhost:5173' has been blocked by CORS policy: No 'Access-Control-Allow-Origin' header is present`
  - `GET http://127.0.0.1:8000/posts?page=1 net::ERR_FAILED 200 (OK)`
  - `Uncaught (in promise) TypeError: Failed to fetch`
  - **What happened:** the request **did** reach FastAPI, and FastAPI answered successfully. That's the `200 (OK)`. The browser then looked at the answer, saw no header saying `localhost:5173` may read it, and refused to hand it to the JavaScript. So `fetch` reported failure even though the server did its job.
  - **Why browsers do this:** an **origin** is a site's scheme + address + port, so `localhost:5173` and `127.0.0.1:8000` are different origins. Without this rule, any website you visit could quietly call other sites with your logins (your bank, your email) and read the answers. So by default a page may only read answers from its own origin, unless the other server says otherwise. CORS (Cross-Origin Resource Sharing) is the way the server says otherwise.
  - **Why the fix goes in the backend:** the server owns the data, so the server decides who may read it. The React code can't give itself permission.
  - **The fix (written by Claude, as setup work):** `main.py` adds FastAPI's `CORSMiddleware`, with `allow_origins=["http://localhost:5173"]` and `allow_methods=["GET"]`. A **middleware** is code that runs on every request and response, around your endpoint functions. This one adds the `Access-Control-Allow-Origin: http://localhost:5173` header to every answer. Checked with `curl`: the header is now present.
  - **Why not allow every origin (`["*"]`):** it would work, but then any website could read the feed through visitors' browsers. Listing the one address is just as easy now, and the deployed site's address gets added to the same list later.
  - **`Uncaught (in promise)`** means a promise failed and no `.catch` was there to handle it. The fetch chain has no error handling yet.
  - The error also pointed at `App.jsx:10` twice, which hints that the fetch ran more than once. That's worth watching on the next run.
- **Path A1, second run (after CORS):** the Console showed the whole response object: `has_more: true`, `page: 1`, and `posts: Array(20)`, each post an object with `id`, `type`, `source`, `title` and so on.
  - **Question: "The Network tab is empty. Is something wrong with it?"** No. The Network tab only records requests made **while DevTools is open**. The fetch ran when the page loaded, before the tab was opened, so there was nothing to show. Fix: with the Network tab open, reload the page (Ctrl+R), and the requests appear.
  - The `[DEFAULT]: WARN : Using DEFAULT root logger` line isn't from this project. It comes from a browser extension, and can be ignored.
  - **After a reload: the object was logged twice, and `posts?page=1` appeared twice in the Network tab.** The numbers didn't keep growing.
  - **Why twice:** code written directly inside `App`, above the `return`, runs **every time React draws `App`**, not once like the top of a vanilla script. And in development, React draws every component **twice** on purpose. That's what `<StrictMode>` in `main.jsx` does: it runs the component function a second time to expose code that does things it shouldn't while drawing, such as sending requests. A request in the component body is exactly that kind of code, and the double request is StrictMode making it visible.
  - StrictMode only does this in development (`npm run dev`). The built site draws once. It should stay on: it's a free warning system.
  - **Why it stopped at two:** A1 only logs the data. Nothing changes any state, so React has no reason to draw `App` again.
  - **The lesson from A1:** the component body is the wrong place for "do this once when the page loads". It runs whenever React draws, and you don't control when that is.
- **Path A2, first attempt (2026-12-10): `TypeError: Assignment to constant variable`**, repeated many times, pointing at `App.jsx:10`.
  - The user's line: `fetch(API_URL).then(response => response.json().then(data => setPosts = data.posts))`
  - **The bug: `setPosts = data.posts` tries to replace the setter instead of calling it.** `setPosts` is a variable (declared with `const`) that holds a **function**. `=` tries to put a different value into that variable, and `const` forbids that, hence "assignment to constant variable". A setter is called like any function, with the new value in brackets: `setPosts(data.posts)`.
  - Even if it were allowed, `setPosts = data.posts` would only change the local variable. React would never hear about it, so nothing would redraw. Calling the setter is what tells React.
  - **Why so many copies of the error:** each save makes Vite redraw `App` (that's HMR), each draw runs the fetch (twice, with StrictMode), and the console keeps errors from earlier saves. Clearing the console (the 🚫 button) before each run makes the counts meaningful.
  - **Side note, not a bug:** the second `.then` was written **inside** the first callback (`response.json().then(...)`) instead of chained after it. Both work. Chaining (`.then(r => r.json()).then(data => ...)`) is the usual style because it stays flat instead of nesting deeper with each step.
- **Question: "I wrote `console.log(data["posts"][0])`. Why does the console show all 20 posts instead of item 0?" (2026-12-10)**
  - The code was right: `data["posts"]` is the list of 20, and `[0]` picks the first post. It logs **one** object, `{id: 20, type: 'video', ...}`.
  - The `(20) [{…}, {…}, ...]` in the screenshot was an **older log**, from an earlier save that logged the whole list. The console keeps logs from earlier saves, and the newest ones are at the **bottom**.
  - Fix: clear the console (🚫), reload, and read the newest lines at the bottom.
  - `data["posts"]` and `data.posts` mean the same thing. The dot is the usual way. Brackets are needed only when the key is stored in a variable (`data[key]`) or isn't a valid name (`data["has more"]`). Python dicts only have the bracket form.
- **A2 with `setPosts(data["posts"])`, plus `<p> Posts {data["posts"][0]} </p>` in the JSX (2026-12-10): the page broke.**
  - **The bug: `data` doesn't exist in the JSX.** `data` is the **parameter** of the arrow function `data => setPosts(...)`. A parameter only exists inside its own function, while that function runs. That's called **scope**, and Python works the same way: a function's parameters can't be used outside it. So the JSX line crashes with `ReferenceError: data is not defined`, and when a component crashes while drawing, React shows nothing.
  - **Timing makes it impossible anyway:** the `return` runs immediately, while the data arrives later. Even if `data` were visible, it wouldn't exist yet at the moment the JSX is drawn.
  - **This is the whole reason for state:** the callback puts the data into `posts` with `setPosts`, and the JSX reads `posts`. State is the hand-off point between "the data arrived later" and "what's on screen".
  - Two more errors were expected along this line (showing a whole object, and the first draw when the list is still empty). They were left for the user to hit and report.
- **Error 2 of that line: `Objects are not valid as a React child (found: object with keys {id, type, source_type, ...})`** (2026-12-10), after changing the JSX to `{posts[0]}`.
  - The user's guess, "React element arrangement", was off. Nothing is wrong with how the tags are arranged; the problem is **what is put inside the `{ }`**.
  - **React can draw text and numbers** (and other JSX elements, and lists of those). **It can't draw a plain object.** `posts[0]` is a whole post, `{id: 20, type: 'video', title: '...', ...}`, and React has no way to know which of its 13 fields to show, or how. So it refuses.
  - Fix: pick a field that is text, e.g. `posts[0].title`.
  - **"If you meant to render a collection of children, use an array instead"** points ahead to the real solution: turning the list of posts into a list of JSX elements, one per post (the `.map` step).
  - **Why the first draw didn't crash:** at first `posts` is `[]`, so `posts[0]` is `undefined`, and React draws `undefined` as nothing. The crash came only after `setPosts` filled the list and React drew again.
  - **When a component crashes, React removes it from the page and stops drawing it.** That's what the "error boundary" warning is about: an error boundary is an optional component that catches such crashes and shows a fallback. The crash also stopped A2's behaviour from showing fully: the 6 requests in the Network tab ended because React stopped drawing `App`.
- **Error 3 of that line: `Cannot read properties of undefined (reading 'title')` at `App.jsx:20`** (2026-12-10), after changing the JSX to `{posts[0].title}`. Expected; this was the second error warned about.
  - **Why:** on the very first draw, `posts` is still `[]`, so `posts[0]` is `undefined`. `{posts[0]}` survived that (React draws `undefined` as nothing), but `.title` asks `undefined` for a property, and that crashes.
  - It's the same timing problem as before, from the other side: the JSX is drawn **before** the data arrives, so it must work with the empty starting value too.
  - Fix: only read `.title` when the list has something in it, e.g. with the ternary already used for `hasMore`: if `posts.length > 0`, show `posts[0].title`, otherwise show something like "loading…".
- **Error 4, in the same run: `Can't perform a React state update on a component that hasn't mounted yet. This indicates that you have a side-effect in your render function that asynchronously tries to update the component. Move this work to useEffect instead.`**
  - **Mounted** means placed on the page for the first time. `App` crashed during its first draw (error 3), so it was never mounted.
  - But the draw had already **started a fetch**. When the answer arrived, the callback called `setPosts` on a component that isn't on the page.
  - **A side effect** is anything a function does besides working out its return value: sending a request, changing a variable outside itself, writing to the console. React expects a component's body to only work out what to draw. A fetch there is a side effect in the wrong place.
  - So React itself named the lesson of branch A: requests don't belong in the component body, they belong in `useEffect`.
- **Question: "In the ternary, when `posts.length` is 0, do I write `None`, `null`, `undefined` or `""`?" (2026-12-10)**
  - **Not `None`:** that's Python. JavaScript has no `None`; writing it crashes with `None is not defined`.
  - **`null`, `undefined` and `""` all draw nothing**, so any of them works.
  - **The convention is `null`**, which reads as "nothing, on purpose". `undefined` usually means "never given a value", which suggests a mistake. `""` is an empty piece of text, which works but says less.
  - JavaScript has two "nothing" values where Python has one: `undefined` (never set, e.g. `posts[0]` of an empty list) and `null` (deliberately empty).
  - For a debug line, visible text like `"loading…"` is more useful than nothing, because it shows which side of the ternary ran.
  - **Follow-up error: `ReferenceError: Null is not defined`.** JavaScript is **case-sensitive**, and the value is written all lowercase: `null`. With a capital N, JavaScript looks for a variable called `Null`, finds none, and crashes. (Python's capital-N `None` is the likely source of the habit; the same goes for `true`/`false`, which are lowercase in JS but `True`/`False` in Python.)
- **Branch C, first attempt (2026-12-10): `TypeError: create is not a function`.**
  - The user's line: `useEffect(fetch(API_URL).then(response => response.json().then(data => setPosts(data["posts"]))))`
  - **The bug is the same one as `.then(response.json())`:** the fetch was passed to `useEffect` **already called**, not wrapped in a function. JavaScript works out arguments first, so the fetch ran immediately, during the draw, and `useEffect` received its result: a promise. After the draw, React tried to call what it was given, and a promise can't be called.
  - **Why the message says `create`:** that's the name of the parameter **inside React's own code** that holds your effect function. The error is written from React's point of view ("the thing I called `create` isn't a function"), so it names something that appears nowhere in `App.jsx`.
  - **Fix:** wrap the code in an arrow function, so `useEffect` receives instructions for later: `useEffect(() => { ...fetch... })`.
  - **Use curly braces in that arrow function.** Without them, `() => fetch(...)` returns the fetch's promise. React treats anything an effect returns as a **cleanup function** and later tries to call it, which crashes again. With `{ }` and no `return`, the effect returns nothing.
  - **The Network tab's other rows** (`contentScriptMain.js`, `Grammarly-check.js`, `vendors.chunk.js`) come from browser extensions, not the project. Filtering to Fetch/XHR, or typing `posts` in the filter box, hides them.
  - **Question: "I don't get the `{ }` / `return` nuance of arrow functions."**
    - An arrow function has **two forms**, and the difference is only what it gives back:
      | Form | Example | Gives back |
      |---|---|---|
      | **No braces**: one expression after `=>` | `x => x * 2` | that value, **automatically** |
      | **Braces**: a block of statements, like a normal function | `x => { x * 2 }` | **nothing** (`undefined`), unless you write `return` |
      | Braces with `return` | `x => { return x * 2 }` | the value you return |
    - These three all double a number: `function double(x) { return x * 2 }`, `x => { return x * 2 }` and `x => x * 2`. The last is the short form: "no braces" means "the return is implied".
    - Python has the same split: `lambda x: x * 2` returns automatically, while a `def` needs `return`.
    - **Why it matters in the fetch chain:** each `.then` passes on what its callback gives back. `.then(response => response.json())` gives back the parsed-JSON promise, so the next `.then` receives the data. `.then(response => { response.json() })` gives back nothing, so the next `.then` receives `undefined`.
    - **Why it matters in `useEffect`:** React looks at what the effect function gives back. A function is treated as the cleanup function. Nothing is fine. Anything else is an error. `() => fetch(...)` gives back the fetch's promise (no braces, so it's returned automatically), and React later tries to call that promise. `() => { fetch(...) }` runs the same fetch but gives back nothing.
    - Rule of thumb: in the fetch chain you **want** the value passed on, so the short form fits. In `useEffect` you **don't**, so use braces.
    - **Follow-up, the user's takeaway: "the braces form seemed useless, but in `useEffect` it lets you update a bunch of variables in one function, saving code."** Half right.
      - Right: the braces form is what allows **several statements**. The short form allows exactly **one expression**. So whenever a callback has to do more than one thing, it needs braces, e.g. `data => { setPosts(data.posts); setHasMore(data.has_more) }`.
      - Not quite: it doesn't save code. It's the longer form. And it isn't specific to `useEffect`; any callback that does several things needs it.
      - So the braces form has two jobs: holding several statements, and **not** returning anything unless told to.
  - **A2 was never seen to the end:** each run crashed first (the `data` scope bug, the object child, `undefined.title`, `Null`), and the user moved on to C before seeing A2 run cleanly.
- **Path C1 result (2026-12-10): it works on screen, but requests never stop.** Code: `useEffect(() => { fetch(...).then(...).then(data => setPosts(data["posts"])) })`, with no second argument.
  - The debug line looked right ("Post List length: 20", first title "Gangster Dog"), but the Network tab filled with `posts?page=1` requests, one after another, without end.
  - **The loop:**
    1. React draws `App`.
    2. With no second argument, the effect runs **after every draw**, so it fetches.
    3. The data arrives and `setPosts` stores it.
    4. Changed state means React draws `App` again. Back to step 1, forever.
  - **"But it's the same 20 posts every time. Why does React think anything changed?"** Each `response.json()` builds a **brand-new list**. React doesn't compare the contents of the old and new lists; it only checks whether they're **the same object**. A new list is a different object, even with identical contents, so React redraws.
  - **The screen hides it.** The page looks perfect, because each redraw shows the same 20 posts. Only the Network tab reveals the loop, which is why it's on the checklist.
  - **It has a real cost:** every request is a database query to Supabase. Left open, the tab would query the database several times a second.
  - **A2 loops for the same reason**, just from the component body instead of an effect: fetch → `setPosts` → redraw → fetch. So C1 also shows what A2 would have done had it run cleanly.
  - **Lesson:** "run after every draw" is the wrong rule for "load once", whenever the effect itself changes state.
  - **The user's summary of C1, checked (2026-12-12):** after `App` is drawn, the fetch runs as a side effect and updates `posts` through `setPosts`; React "probes" `setPosts`, sees the list changed, and runs `App()` again, over and over, because each new list is a different object even though the contents are the same.
    - **Right:** the order of events, and the reason React counts identical posts as a change (a new object each time).
    - **Correction, "React probes `setPosts`":** React doesn't watch or probe anything. **Calling** `setPosts` runs React's own code, and that code does the comparing. The setter reports the change; React never has to look.
    - **Missing half:** a new object each time isn't enough on its own to loop. The effect also has to **run again after the redraw**, and it does only because there's **no second argument** ("after every draw"). The loop needs both: the effect runs after every draw, **and** the effect changes state. Break either one and the loop stops.
    - **Second version (correct):** two foundations have to be in place, the effect running after every draw and the effect changing `posts` each time; then the "straw" is React's code inside `setPosts` detecting the change and running `App()` again. Two wording fixes: it's `useEffect` (not "setEffects"), and React itself calls `App()` again rather than telling it to run.
- **Path C2, first attempt (2026-12-12): still endless requests.**
  - The user's line: `useEffect(() => {fetch(API_URL).then(response => response.json().then(data => setPosts(data.posts, [])))}  )`
  - **The bug: the `[]` went to `setPosts`, not to `useEffect`.** `setPosts(data.posts, [])` passes two arguments to the setter, which only uses the first and silently ignores the second. `useEffect` still received only one argument, so this was still C1.
  - **Where it belongs:** after the arrow function's closing `}`, inside `useEffect`'s own brackets: `useEffect(() => { ... }, [])`. With everything on one line and brackets nested four deep, that spot is hard to see. Splitting the code over several lines makes each bracket's partner visible.
  - **Question: "How does the second argument break the foundation? `useEffect` still runs, and the fetch still makes a new object. What is `[]` supposed to do?"**
    - The key distinction: **calling `useEffect` and running the effect are two different things.** The `useEffect(...)` line runs on every draw, but all it does is hand your callback to React. **React decides whether to run the callback**, and the second argument is what it decides by.
    - The second argument is a **list of values for React to watch**. React always runs the callback after the **first** draw. After every later draw, it checks whether any value in the list changed since the previous draw, and runs the callback only if one did.
    - **`[]` is a list with nothing in it.** Nothing to watch means nothing can ever change, so the callback runs after the first draw and **never again**.
    - **How that breaks the loop:** first draw → callback runs → fetch → `setPosts` → second draw → React checks `[]`, finds nothing changed, **skips the callback** → no fetch → no `setPosts` → no third draw. The new object from the fetch is still created, but only once, so there's nothing to repeat.
- **Path C2 result (2026-12-12): exactly two requests, then none.** The debug line showed 20 posts.
  - **Why two, not one: StrictMode again.** In development, StrictMode runs every effect **twice** when the component first appears: it runs it, pretends to remove the component (running the cleanup, if there is one), and runs it again. It does this to expose effects that break when repeated. In the built site, the effect runs once.
  - Here the repeat was harmless, because `setPosts(data.posts)` **replaces** the list: both answers set the same 20 posts. With an effect that **adds** to the list instead (Question 2's options iii and iv), the repeat matters.
  - **Also visible: each request took 3–6 seconds.** That's slow for 70 kB. A likely cause is that `main.py` opens a new connection to Supabase on every request, and each new connection costs a few round trips over the internet. Parked as a TODO: not worth fixing while building, but it should be fixed before going public.
- **The user's reading of C3 (`[page]`), checked (2026-12-12):** "`setPosts` sees `posts` changed but ignores it, because it's been told to watch `page`; only if `page` changes does `App()` run again."
  - **Mix-up: the `[page]` list belongs to the effect, not to `setPosts`.** `setPosts` knows nothing about it. It does its job as always: the posts changed, so React **does** run `App()` again.
  - What `[page]` controls is the step after that: **whether the effect's callback runs after that draw.** React checks `[page]`, sees `page` is still 1, and skips the callback. So `App` is drawn a second time, but no second fetch is sent.
  - So C3 (like C2) doesn't remove the straw. It removes **foundation 1** (the effect running after every draw). The state change still happens, once.
  - **The difference from C2 shows up when `page` changes:** after that draw, React sees `page` went from 1 to 2 and runs the callback again. That's the hook for tree 2's Load more button.
  - Also: `App()` runs again whenever **any** of its state changes through a setter, not only `page`. The list in the second argument only decides whether the effect runs.
  - **Follow-up: "The straw falls once because after the fetch, `page` has changed (or `posts` has been filled), and on the second draw React sees the second argument has changed, so it doesn't run the effect again?"** Inverted, in two ways:
    - **`page` never changed.** Nothing calls `setPage` yet, so `page` is 1 on every draw. The fetch changes `posts`, and `posts` isn't in the list, so React doesn't look at it.
    - **The rule runs the other way:** React runs the effect when a watched value **has** changed, and skips it when **nothing** changed. On the second draw, `page` is still 1, so nothing in the list changed, so the effect is **skipped**.
    - The effect's first run doesn't need any change: React always runs it after the first draw.

    | Draw | Why it happened | `page` | `posts` | Effect runs? |
    |---|---|---|---|---|
    | 1st | the page loaded | 1 | 0 posts | **yes**: always after the first draw |
    | 2nd | `setPosts` stored the fetched posts | 1 | 20 posts | **no**: `page` is the same as last draw |
    | (no 3rd) | nothing called a setter | | | |
    | later, in tree 2 | the button calls `setPage(2)` | 2 | 20 posts | **yes**: `page` changed from 1 to 2 |
- **Tree 1 finished (2026-12-12):** A1, A2 (its loop seen through C1), C1, C2 and C3 tried. C3 showed two requests (StrictMode) and then none. B was skipped as optional. Question 2's "add instead of replace" options were moved into tree 2, where adding is actually needed.
  - Correction to the user's wrap-up ("we've sorted out loading the posts and updating the page after 20 posts"): only the first part is done. Nothing changes `page` yet, and the URL still has `?page=1` written into it, so page 2 can never be fetched. That's tree 2.
  - The `?token=...` row with status 101 in the Network tab is Vite's **WebSocket**, the always-open connection Vite uses to push code changes into the page (HMR). It isn't part of the app.

### `App.jsx` — tree 2: the Load more button (2026-12-12)
[↑ Back to contents](#contents)
- **Goal:** clicking Load more adds page 2's posts **below** page 1's (debug line: 40 posts, page 2), and so on. When `has_more` is false, the button disappears.
- **The tree:**
  ```
  GOAL: each click adds the next 20 posts below; the button vanishes at the end
  │
  ├── QUESTION 1: WHAT does the button's onClick do?
  │   ├── A. Runs a fetch itself, inside onClick
  │   └── B. Only calls setPage(page + 1), and leaves the fetching to the effect   ◄ START HERE
  │
  ├── QUESTION 2: HOW does the fetch know which page to ask for?
  │   ├── i.  the API_URL constant as it is now (?page=1 written in)              ◄ START HERE
  │   └── ii. a URL built from `page` with a template literal
  │
  ├── QUESTION 3: WHAT do you pass to setPosts? (moved here from tree 1)
  │   ├── i.   data.posts
  │   ├── ii.  posts.concat(data.posts)
  │   └── iii. old => old.concat(data.posts)
  │
  └── QUESTION 4: HOW does the button disappear at the end?
      ├── a. store data.has_more with the hasMore setter, and draw the button only when hasMore is true
      └── b. leave the button always drawn
  ```
- **Starting point B + i:** chosen because the result looks half-right in an instructive way. `page` changes, but the data doesn't.
- Hint given for Question 4: JSX can draw something conditionally with the ternary already used (`hasMore ? <button>...</button> : null`).
- Same checklist as tree 1: the debug line, the Console, and the Network tab (the URL of each request now matters too).
- **Path B + i result (2026-12-12):** after 5 clicks the debug line showed "Page : 6" but still 20 posts and the same first title. The user concluded "the side effect didn't run, even though `page` changed."
  - **The effect did run, once per click.** The Network tab showed a new `posts?page=1` request for every click: two at page load (StrictMode), then one per click.
  - **It just did the same thing every time.** The URL has `?page=1` written into it, so every run asked for page 1 again. And `setPosts(data.posts)` **replaces** the list, so the same 20 posts replaced the same 20 posts. Nothing on screen changed, which looked like nothing ran.
  - **Lesson:** "nothing changed on screen" doesn't mean "nothing ran". The Network tab (count **and** URL of the requests) tells them apart.
  - The red `[vite] Failed to reload /src/App.jsx` and `500 (Internal Server Error)` lines were from earlier saves that had syntax errors, still kept in the console; the current file compiled. `Unchecked runtime.lastError` comes from a browser extension.
  - **Next:** Question 2 ii (a URL built from `page`) and Question 3 (adding instead of replacing). Both are needed for the posts to change.
- **Path B + i + Question 3 ii (`posts.concat(data.posts)`) result (2026-12-12):** the debug line showed "Page : 4" and "Post List length: 60", and the Network tab seemed to show only 3 `posts` requests.
  - **The list grew, but with copies.** The URL still says `?page=1`, so every click fetched page 1 again and **added** it on. The 60 posts are page 1 three times over. A quick check: `posts[0].title` and `posts[20].title` are the same.
  - **Why the request count didn't match the page number:**
    - **Saving the file keeps state.** Vite's hot reload (React Fast Refresh) swaps in the new code but keeps the `useState` values, so `page` and `posts` carried over across the edits made between clicks. The `App.jsx?t=...` rows in the Network tab are those saves.
    - The Network list was also scrolled; earlier requests were above the visible part.
    - **For a clean count:** save, then reload the page (Ctrl+R, which resets all state), clear the Network tab (🚫), and only then click. Expected: two requests at load (StrictMode), then one per click.
  - **A crash waiting to happen:** the debug line was changed to show `posts[30].title`, but the check is still `posts.length > 0`. After a reload, `posts` has 20 items, `posts[30]` is `undefined`, and `.title` crashes. It only survived because the saves kept the list at 40+.
- **Question: "For the template literal, can I make `API_URL` a function outside `App`, and call it inside `App`? It seems unlikely to work." (2026-12-12)**
  - **It works, and it's a clean way to do it.** The user expected it to fail, probably because `page` lives inside `App` and the function lives outside.
  - **Why scope isn't a problem:** the function doesn't need to **see** `App`'s `page`. It receives the number as an **argument** when it's called. Inside `App`, where `page` exists, the call passes it in; the function just builds the string from its own parameter.
  - It's exactly the "helper function" idea from earlier: it doesn't depend on state, so it can live outside the component, and the component calls it.
  - The alternative is to build the template literal directly inside the effect. Both work; the helper keeps the address in one place at the top of the file.
  - **Follow-up: "So I can put a template literal directly in `API_URL`, even though `page` is created inside `App`?"** No. That version fails, and the difference from the function is the point:
    - `const API_URL = \`...?page=${page}\`` outside `App` is worked out **once, immediately**, when the file loads. At that moment there is no `page` outside `App`, so it crashes with `ReferenceError: page is not defined`. And even if it worked, it would be a fixed string, frozen with one page number.
    - Inside a function, the template literal is **instructions for later**: it only runs when the function is called, and it uses the page number passed in at that moment. Same idea as handing `.then` a function instead of a value.
    - So: a template literal **inside a function** outside `App` works; a template literal **directly in a constant** outside `App` doesn't.
- **The user's helper, first attempt (2026-12-13), and "it's anonymous, so I can't call it inside `App`, can I?"**
  - The line: `() => {const API_URL = "http://127.0.0.1:8000/posts?" + {page}}`
  - **Right: as written, it can't be called.** It's created and immediately lost, because nothing holds on to it.
  - **Fix: store it in a constant.** `const name = (...) => ...` gives the arrow function a name, and from then on `name(...)` calls it, anywhere below, including inside `App`. "Anonymous" only means it was written without a name of its own; the variable provides one.
  - **Four more problems in the line:**
    1. **No parameter.** `() =>` takes nothing, so there's no way to pass the page number in. The page needs to be a parameter between the brackets.
    2. **It gives back nothing.** With braces and no `return`, the function makes a local `API_URL` inside itself and throws it away when it finishes (the braces/`return` rule). It should **return** the URL; the short no-braces form does that automatically.
    3. **`{page}` isn't "insert page here" in plain JavaScript.** That meaning only exists inside JSX. In plain JS, `{page}` builds an **object**, `{page: 2}`, and gluing an object onto a string gives `"[object Object]"`. Template literals use `${page}`, inside backticks.
    4. **The URL is missing `page=`:** it would end `posts?2` instead of `posts?page=2`.
  - And the effect still uses `API_URL`, which no longer exists outside the function; it should call the helper with `page` instead.
- **Second attempt, correct (2026-12-13):** `const API_URL = (page) => {return \`http://127.0.0.1:8000/posts?page=${page}\`}`, called inside the effect as `fetch(API_URL(page))`.
  - **Terminology: you pass a value, not a parameter name.** The **parameter** is the name in the function's definition (`(page) =>`). The **argument** is the value handed over in the call. `API_URL(page)` inside `App` passes the **current value** of `App`'s `page`, e.g. `2`, and the helper's own parameter receives it.
  - **The two `page`s are different variables** that happen to share a name: one belongs to `App`, the other is the helper's parameter. Calling the parameter `n` would work identically.
  - **Naming convention:** all-capitals names like `API_URL` usually mean a fixed value. A function is usually named in camelCase after what it gives back, e.g. `postsUrl`. It works either way.
  - `{ return ... }` and the short form `(page) => \`...\`` do the same thing here.
- **Path B + ii + Question 3 ii result (2026-12-13): it worked.** The Network tab showed `posts?page=1` twice at load (StrictMode), then `posts?page=2` and `posts?page=3`, one per click. Each click now asks for the next page and adds it to the list.
  - **Why the StrictMode double run didn't duplicate page 1 here:** both runs of the effect saw the `posts` from the first draw, which was `[]`. So each one set `[] + page 1` = 20 posts, and the second simply overwrote the first with the same thing.
  - **Still to try:** Question 3 iii (`old => old.concat(...)`), comparing the post count right after a reload; and Question 4 (hiding the button at the end).
- **Question 3 iii, first attempt (2026-12-13): blank page.** The effect line was correct (`setPosts(old => old.concat(data.posts))`). The crash came from the debug line, which had been changed to `posts[40].title` while the check was still `posts.length > 0`.
  - After a reload the list is short, so `posts[40]` is `undefined`, and `.title` on `undefined` crashes the whole component, the same error as tree 1's `undefined.title`. (This was the "crash waiting to happen" flagged earlier, which saves had hidden by keeping a long list.)
  - Fix: show `posts[0].title`, or make the check match the index (`posts.length > 40`).
  - The Console tab, not the Network tab, shows why a page is blank. The Network tab only showed that the two requests succeeded.
- **Question: "How does a callback work again? Does it only run once something has happened? Does `old => ...` run the second time only once fetch is called again?" (2026-12-13)**
  - **A callback is a function you hand to something else, and that something decides when to call it.** "Once something has happened" is true for some (`.then`: when the result arrives; `addEventListener`: on each click) but not all (`forEach` calls it immediately, once per item).
  - **The effect line holds three callbacks, nested, each with its own trigger:**

    | Callback | Who calls it | When |
    |---|---|---|
    | `() => { fetch(...)... }` (the effect) | React | after the draw (twice at first, in development) |
    | `response => ...` and `data => ...` | the promise | when the response arrives, then when its JSON has been read |
    | `old => old.concat(data.posts)` | React, inside `setPosts` | straight away, when `setPosts` is called, with the latest stored list |

  - **No second fetch call is involved.** Both fetches were sent at the start, one per effect run. The second `old => ...` runs because the **second response arrived**:
    1. Effect run 1 sends fetch A. Effect run 2 sends fetch B. Neither has answered yet.
    2. Response A arrives → its `data => ...` runs → `setPosts(old => ...)` → React calls it with `old` = `[]` → 20 posts.
    3. Response B arrives → its `data => ...` runs → `setPosts(old => ...)` → React calls it with `old` = the 20 → 40 posts.
  - Each callback is triggered by the one before it finishing: the draw triggers the effect, the effect sends the fetch, the response triggers the `.then`, and the `.then` calls `setPosts`, which calls `old => ...`.
- **Question: "After the first two fetches, later fetches won't have this problem, since `posts` is already filled. And if two fetches come back in reverse order, the later one's posts just get added first, which is no cause for concern?" (2026-12-15)**
  - **Right for the normal case:** one click, then wait for the posts. Each click causes a new draw, and the effect from that draw sees that draw's up-to-date `posts`.
  - **The problem was never that the list is empty.** It's that **two requests in flight at once** both started from the same out-of-date `posts`. That can happen after the first load too: click Load more twice before the first answer arrives. With requests taking 3–6 seconds right now, that's easy.
  - **Click twice quickly, with `posts.concat(data.posts)`:** both effects start from the list as it was before either answer (20 posts). Page 2's answer makes 20 + page 2 = 40. Page 3's answer makes 20 + page 3 = 40 and **overwrites** it. **Page 2 is lost.**
  - **Same with `old => old.concat(data.posts)`:** nothing is lost, but **order isn't guaranteed**. If page 3 answers first, the list becomes 20 + page 3 + page 2. For this project that is a concern: the feed order comes from `feed_position`, which `reshuffle.py` arranged deliberately (e.g. keeping posts from the same source apart). Pages out of order break that.
  - This kind of bug, where the result depends on which of two overlapping tasks finishes first, is called a **race condition**.
  - **The simple fix: don't let requests overlap.** Disable the button while a page is loading (a `loading` piece of state, and `disabled={loading}` on the button). One request at a time means no race, whichever setter form is used.
- **Tree 2 extended (2026-12-15).** The user pointed out that the cleanup function and disabling the button had come up in chat but weren't drawn in the tree. Two questions were added:
  ```
  ├── QUESTION 5: HOW do you stop StrictMode's duplicate run from adding page 1 twice?
  │   ├── a. go back to posts.concat(data.posts)
  │   ├── b. remove <StrictMode> from main.jsx
  │   └── c. a cleanup function: the effect returns a function that marks its own run as
  │          "ignore my answer", and the last .then checks that mark before calling setPosts
  │
  └── QUESTION 6: HOW do you stop two Load more requests from overlapping?
      ├── a. do nothing, and click Load more several times quickly
      ├── b. a `loading` state: true when a fetch starts, false when its data is stored;
      │      the button gets disabled={loading}
      └── c. hide the button while loading
  ```
  - Hint given for 5c: a variable created inside the effect (e.g. `let ignore = false`), a returned arrow function that sets it to `true`, and an `if` in the data callback.
  - Advice given: test 5 and 6 together, clicking quickly, because they affect each other.
- **Question: "What does 'returns a function' mean?" (2026-12-15)**
  - A function can give back **another function** as its result, just as it can give back a number or a string. In JavaScript, functions are values: they can be stored in variables, passed in as arguments (callbacks) and returned.
    ```js
    function makeGreeter() {
      return () => console.log("hi")   // gives back a function, without running it
    }
    const greet = makeGreeter()        // greet now holds that function
    greet()                            // runs it: prints "hi"
    ```
    Python can do the same: a `def` can `return` a `lambda`.
  - **In an effect:** whatever function the effect returns, React **keeps** and calls **later**, before it runs the effect again (because a watched value changed) or when the component is removed. That's the **cleanup function**: "here's how to undo or cancel what I just started".
  - **Experiment suggested** to see the order:
    ```js
    useEffect(() => {
      console.log("effect ran for page", page)
      return () => console.log("cleanup for page", page)
    }, [page])
    ```
    Expected at load (StrictMode): ran for 1, cleanup for 1, ran for 1. Each click: cleanup for the old page, then ran for the new one.
  - **Link to the earlier crash:** `useEffect(() => fetch(...))` returned a **promise** by accident (no braces), and React tried to call it as a cleanup. Now the effect returns a function **on purpose**.
- **Question: "Intuitively I'd just use conditionals to stop the second fetch. Why return a function? What purpose does it serve?" (2026-12-15)**
  - **The conditional idea is right, and 5c uses one** (`if (!ignore) setPosts(...)`). The question is what the condition checks.
  - **A condition needs information to check, and the second run starts with none.** Each run of the effect is a separate call with fresh local variables. Nothing inside run 2 says "I'm the duplicate". The information has to come from somewhere outside the run.
  - **Two places it can come from:**
    1. **Memory you keep yourself:** a variable **outside** `App`, e.g. `let lastFetchedPage = 0`, and the effect skips the fetch if `page === lastFetchedPage`. That stops the second fetch from being sent at all. It can work here, so it was added to the tree as branch **5d**. Downsides: you maintain it by hand, it survives Fast Refresh saves (so it can get out of step with the page), and it's specific to this one effect.
    2. **React telling you:** only React knows when a run has become out of date (StrictMode's pretend removal, or `page` changing). **Calling the cleanup function is how React tells you.** The cleanup sets the variable that the condition checks.
  - **5c doesn't stop the second fetch.** Both requests still go out. It makes the **first, out-of-date run ignore its own answer** when it arrives.
  - **Why React prefers 5c:** it's general. The same pattern handles any run that has been replaced, not just the StrictMode duplicate, without extra memory to keep in step.

  ```
  ├── QUESTION 5 (extended):
  │   └── d. a variable outside App that remembers the last page fetched;
  │          the effect skips the fetch if page hasn't changed
  ```
- **Question 5, the user's first attempt (2026-12-15):** inside the effect, `let ignore = false`, then `if not ignore:` → fetch, then `ignore = true`, `else:` → log "cancelling second fetch attempt". It would not have worked, for two reasons:
  1. **Python syntax.** JavaScript writes `if (!ignore) { ... } else { ... }`: the condition in brackets, `!` for "not", braces instead of a colon and indentation. As written, Vite can't compile the file.
  2. **The logic: each run gets its own fresh `ignore`.** `let ignore = false` runs at the start of **every** run, so the `if` is always true and **both** runs fetch. Setting `ignore = true` afterwards only changes that run's own variable, which nobody looks at again. It's the point from the previous question: a variable created inside the run can't carry information to the next run.
  - The attempt mixed the two branches: the variable sits where 5c puts it (inside the effect) but is used the way 5d works (to skip the fetch).
  - **To make it 5c:** keep `let ignore = false` inside, but check it **in the data callback**, when the answer arrives, and add a returned cleanup function that sets it to `true`. React calls that cleanup on run 1 before starting run 2, so run 1's answer, arriving later, finds `ignore` true.
  - **To make it 5d:** move the variable **outside** `App`, so it survives between runs, and store the page number in it rather than true/false.
- **Question 5c, second attempt, and "`ignore` is reset to false for the second run, in my code and in your reference code too. I don't get 'React calls run 1's cleanup before starting run 2'." (2026-12-15)**
  - The code: `let ignore = false` in the effect; in the data callback, `if (!ignore) { setPosts(...); setHasmore(...); ignore = true } else { return }`. No cleanup function was returned.
  - **The misunderstanding: the goal isn't for run 2 to see `true`.** Run 2 is the **real** run, and its answer should be used. Its fresh `false` is intended. The goal is for **run 1 to ignore its own answer**.
  - **There are two separate `ignore` variables**, one per run, and each run's callbacks keep using **their own run's** variable, even after the run has finished. It's the same thing as the frozen `posts` from draw 1: a function remembers the variables from the place it was created. That is called a **closure**.
  - **The timeline with a cleanup:**

    | Moment | Run 1's `ignore` | Run 2's `ignore` |
    |---|---|---|
    | Run 1 starts, sends fetch A, returns its cleanup | `false` | (doesn't exist yet) |
    | React calls **run 1's** cleanup | **`true`** | |
    | Run 2 starts, sends fetch B | `true` | `false` (a new variable) |
    | Response A arrives; its callback checks **run 1's** `ignore` | `true` → **skipped** | |
    | Response B arrives; its callback checks **run 2's** `ignore` | | `false` → **posts stored** |

  - **What was missing:** the cleanup, `return () => { ignore = true }`, at the end of the effect. It's the only thing that sets run 1's variable to `true` **before** run 1's answer arrives.
  - **`ignore = true` inside the callback does nothing useful:** it runs after the check, and nothing checks that variable again. And `else { return }` can be left out; if the `if` fails, the callback simply ends.
- **Question 5c finished by Claude, at the user's request (2026-12-15).** The user asked whether this was worth the time; the answer was that the duplicate only happens in development (StrictMode), and that once the button is disabled while loading, requests can't overlap either. The concept is worth recognising, not mastering. Claude added `return () => { ignore = true }` and removed the unneeded `ignore = true` and `else`.
  - **The user's fair criticism:** the cleanup function had only been mentioned in passing (as the reason an effect mustn't return a promise), never introduced as a concept, before branch 5c asked for one. From now on, a new idea gets a short proper introduction before a tree branch depends on it.
- **Question: "While we wait for the response, the returned cleanup tells React to set `ignore` to true, so `if (!ignore)` is false. But doesn't the same thing happen to run 2?" (2026-12-15)**
  - **Correction: returning the cleanup doesn't make React run it.** Returning only **hands it over**. React stores it and calls it **only when something makes it necessary**: just before the effect runs again (a watched value changed), or when the component is removed.
  - **Run 1:** StrictMode pretends to remove the component straight away, so React calls run 1's cleanup → run 1's `ignore` becomes `true` → its answer is skipped.
  - **Run 2:** its cleanup is stored too, but **nothing triggers it**. StrictMode only pretends once, `page` hasn't changed, and the component stays on the page. So run 2's `ignore` stays `false`, and its answer is used.
  - Run 2's cleanup is called later, on the next click (when `page` changes), by which time its answer has long been stored, so it no longer matters.
  - **The exception:** a click **before** run 2's answer arrives. Then run 2's cleanup runs early, and page 1's answer is ignored and lost. Disabling the button while loading (Question 6b) prevents that; it's the interaction between Questions 5 and 6.
- **How React finds out that state changed: you call the setter (2026-12-12, added at the user's request)**
  - `setPosts` isn't an ordinary variable. It's a function that React made and handed over through `useState`. When you call `setPosts(newList)`, React's own code runs and does three things:
    1. It stores `newList` as the new value of `posts`. React keeps the value itself, outside your function.
    2. It compares the new value with the old one, with the "same object?" check.
    3. If they're different, it calls `App()` again. In that new call, `useState([])` doesn't return `[]` any more. It returns the stored list.
- **Question: "I thought `data.posts` wasn't valid JavaScript, because that's not how you access a dictionary. So what does 'it skipped React's code entirely' mean about `setPosts = data.posts`?"**
  - **`data.posts` is valid.** `data` isn't a Python dict; it's a JavaScript **object** (what `response.json()` turns the JSON text into). Objects allow both `data.posts` and `data["posts"]`, and they mean the same thing. Only Python dicts are limited to brackets.
  - **Follow-up: "So is `data.posts` how you access a dictionary key in JS?"** Yes. A JavaScript object is JavaScript's version of a Python dict: keys with values. `data.posts` means "the value stored under the key `posts`", exactly like Python's `data["posts"]`. It chains too: `data.posts[0].title` is Python's `data["posts"][0]["title"]`.
  - **The problem in `setPosts = data.posts` was never the right-hand side.** It was `setPosts =`.
  - `=` is plain JavaScript. It tries to put a new value into the variable `setPosts`, replacing the function that was in it. No React code runs; React never hears about it. (Here it crashed first anyway, because `setPosts` was declared with `const`.)
  - `setPosts(data.posts)`, with brackets, **calls** the function. Calling it runs React's code inside: store, compare, redraw.
  - Analogy: `setPosts` is a doorbell. `setPosts(...)` presses it, and React answers. `setPosts = ...` tries to rip the doorbell off the wall and put a parcel in its place: nobody is told anything.
- **Questions about `useEffect` and components (2026-12-10)**
  - **"Is `useEffect` JavaScript's way of dealing with a side effect? Is it a function, and how does it differ from a normal function?"**
    - Correction: it's **React's** way, not JavaScript's. Plain JavaScript has no `useEffect`; it's imported from React, like `useState`. React functions whose names start with `use` are called **hooks**, and they can only be called inside a component.
    - **Yes, it's a function**, and the difference from a normal function is the one already learned with `.then`: **it takes a callback.** Calling `useEffect(...)` doesn't run the code inside. It hands that code to React, and **React** decides when to run it: **after the page has been drawn.**
      - Normal function: `loadPosts()` runs the code now.
      - `useEffect(() => { loadPosts() }, ...)`: "React, run this for me once the page is on screen."
      - Vanilla equivalent: `window.addEventListener("load", fn)`, "run `fn` once the page has loaded".
    - **The second argument tells React when to run it again.** It's a list of values React watches. After each draw, React checks whether any of them changed since the last draw, and runs the callback again if so. What no list, `[]` and `[page]` each lead to is what branches C1–C3 of the tree are for.
  - **"'A component's body only works out what to draw' seems wrong: a component can do internal logic, or be a helper function."**
    - **Calculations inside a component are fine.** Working out `posts.length > 0`, sorting or filtering the list, building a piece of text: that's all part of "working out what to draw".
    - **What isn't fine is reaching outside**: sending requests, starting timers, changing things that aren't the component's own. Those are side effects.
    - **The rule:** given the same state, the body must produce the same JSX and change nothing outside itself. React may run the body any number of times (StrictMode ran it twice), so calculations repeated twice are harmless, but a fetch repeated twice is two requests.
    - **A helper function isn't a component.** A component is specifically a function that returns JSX and is used as a tag (`<App />`, `<PostCard />`). A helper like `formatDate(d)` is an ordinary function, called normally, and usually lives outside the component.
  - **"What's the purpose of `App()`? Does all the code drawn on the page go into it?"**
    - `App` is the **top component**. `main.jsx` draws `<App />` into the `root` div, so everything on screen is either `App` or something `App` includes.
    - **Not all code goes inside `App`:**
      - Other components (like the planned `PostCard`) are written as their own functions and used inside `App`'s JSX as tags.
      - Constants and helpers that don't depend on state go **outside** `App`, at the top of the file. Putting `API_URL` above `App` was right: it never changes, so there's no reason to re-create it on every draw.
      - Inside `App` goes only what depends on its state: the `useState` lines, the effects, and the JSX.

## 7. Project history
[↑ Back to contents](#contents)

- **2026-09-18:** planned as an aggregator of existing content from Reddit, Instagram, TikTok and Facebook.
- **2026-09-19:** switched to generating content with AI, after every major platform turned out to block access (§4). YouTube was kept for video.
- **2026-09-23:** added RSS, after confirming it isn't blocked like the platforms. Decided to do all three kinds of text post. Wrote the content policy. Researched RSS sources.
- **2026-10-01:** RSS fetching working, in two stages. Drafted the database plan.
- **2026-10-02 to 10-07:** decided A1 to A3 and the feed ordering rule.
- **2026-11-14:** returned after about 5 weeks and found the chat history had been deleted automatically. Set up Git and GitHub. Decided A4 and A5.
- **2026-11-15:** decided A6. Connected to Supabase. Added Instagram and web images to the plan. Split the old build log into REFERENCE, LESSONS and NOTES.
- **2026-11-18:** kept the Ireland region. Wrote and ran `schema.sql`. Chose to filter bad posts in Python. Rewrote REFERENCE and NOTES so REFERENCE holds the one-line decisions and NOTES holds the full context.

## 8. Future ideas
[↑ Back to contents](#contents)

These were explored out of interest. None are part of the first version.
- **Search by meaning (RAG-style semantic search):** convert each post's text into an **embedding** (a list of numbers representing its meaning), store those in a vector database such as Chroma, and let visitors search by meaning rather than exact words. This is the best fit of these ideas, at roughly 1–2 extra days.
- **An AI duplicate checker:** catch the same meme or image arriving from different sources, which `UNIQUE (url)` can't detect (see A5).
- **An AI agent that picks topics:** a program that decides what satire topics to generate each week. It would need careful limits.
- **Prompt testing:** once an LLM is chosen, compare different instructions (prompts) to see which produce the funniest results, and keep track of versions. This is directly relevant once AI generation is built.
- **Fine-tuning a model:** training a model on examples of what's funny. This is the weakest fit, because it needs a large labeled dataset and expensive hardware. Skipped.

## 9. Timeline estimate
[↑ Back to contents](#contents)

- Written on 2026-09-18, before the switch to AI generation: about 3 to 6 focused days for the first version.
- The biggest risk was judged to be putting the site online (deployment), not writing the code. That still seems true.
- Switching to AI generation removed the work of connecting to Reddit, but added the work of connecting to AI services. Revisit the estimate once those services are chosen.

### Progress estimate (2026-11-27): about 30% done
[↑ Back to contents](#contents)
- "Done" means the first public version: a live infinite-scroll feed of RSS, YouTube, AI text and AI images, filtered, labeled, and updating on a schedule.
- The percentages are weighted by **effort**, not by the number of steps. They're a judgement, roughly ±10%.

| Part | Share | Status |
|---|---|---|
| Research, content policy, sources | 10% | done |
| Fetch scripts (RSS, YouTube) | 10% | done |
| Database: design, setup, insert | 12% | about done (Phase E checks remain) |
| Reshuffle step | 4% | next |
| Backend (FastAPI) | 8% | |
| Frontend (React) | 18% | new language (JavaScript) |
| Deployment (hosting, cron) | 14% | still judged the biggest risk |
| LLM filters (topic, safety) | 8% | |
| AI text generation | 6% | |
| AI image generation | 6% | |
| Testing and polish | 4% | |

- **Why the frontend and deployment weigh the most:** both are completely new territory, and first projects usually underestimate them.
- **Why the finished parts took longer than the September estimate:** they included learning the foundations (SQL, transactions, Git, psycopg), which should make the backend and reshuffle faster.
- **The first milestone to aim for (≈ 55–60%):** a working feed on your own computer. That means the reshuffle, then the backend, then a basic React page showing RSS and YouTube posts.
- **It can't go public without the safety filter**, because ClickHole has explicit content.

---

## Glossary
[↑ Back to contents](#contents)

- **API:** a defined way for one program to ask another for data, instead of reading its web pages.
- **`assert`:** a Python statement that checks a condition. It does nothing if the condition is true, and crashes with `AssertionError` if it's false. Example: `assert constraint_check({"rss": 5, "youtube": 0}) == False`.
- **Attribute vs method:** a method does something and is called with brackets (`cur.execute(...)`). An attribute is a stored value read without brackets (`cur.rowcount`).
- **App Review (Meta/TikTok):** a manual approval process required before an app can use a platform's API beyond the developer's own test account. It often takes 2–4 weeks or more.
- **Backtracking:** an algorithm that tries a choice, and if it later leads to a dead end, undoes it and tries another. It's the opposite of greedy, which never goes back. It's slower and harder to write; the reshuffle avoids needing it by checking each pick is still finishable.
- **Cache:** a saved copy of an expensive result, reused instead of repeated.
- **Candidate key:** a column whose values uniquely identify each row. A table can have several. One is chosen as the primary key, and the others are marked `UNIQUE`. `url` is a candidate key for `posts`.
- **CHECK constraint:** a rule every row must pass, such as `CHECK (type IN ('text','video','image'))`. An insert that breaks it fails with an error. It's written on one column if it involves only that column, or at the bottom of the table if it involves several. "If A then B" is written as `NOT A OR B`.
- **Commit / rollback:** a commit makes a transaction's pending changes permanent. A rollback throws them away. Closing a psycopg connection without committing throws every insert away, with no error. A `with` block commits automatically when it ends normally.
- **Connection pooler:** a middleman server that shares a few real database connections between many programs. Supabase's Session pooler also works on networks without IPv6.
- **Constant (Python):** a variable meant never to change, written in ALL CAPS by convention, e.g. `MAX_RUN = 4`. Python doesn't enforce it. Using one avoids a **magic number**: an unexplained number repeated in the code.
- **Cron job:** a task a server runs automatically at set times, such as every few hours.
- **Cursor pagination:** loading pages by asking for "the 20 items after this one" instead of "skip the first N." It scales better than `OFFSET`.
- **DataError vs IntegrityError (psycopg):** two families of database error. An **IntegrityError** means the value is fine but a table rule rejects it, for example a CHECK, NOT NULL, UNIQUE or foreign key failure. A **DataError** means the value itself is broken, for example a date Postgres can't read or a number too large for its column.
- **DB-API (PEP 249):** the standard every Python database library follows, including psycopg and `sqlite3`. It's why they all have `connect`, `cursor`, `execute`, `fetchone` and `rowcount`.
- **Deep vs shallow copy:** a shallow copy (`d.copy()`) makes a new outer dict or list, but shares the objects inside it with the original, so changing an inner list changes both. A deep copy (`copy.deepcopy(d)`) copies everything inside too, so the two are fully separate.
- **Dynamic programming:** a technique for finding the best answer (or counting all answers) by solving smaller versions of a problem first and storing their results so they're never recomputed. Overkill for the reshuffle, which only needs any valid order.
- **Edge case:** an input at the extremes, where code most often breaks: empty, zero, exactly on a limit, one past it, a tie, or a single item.
- **Embedding:** a list of numbers that represents the meaning of a piece of text, so texts with similar meanings have similar numbers.
- **Encoding:** the rule for turning characters into bytes in a file. UTF-8 handles every character; Windows' older default, cp1252, doesn't.
- **Environment variable:** a named setting held in a terminal's memory and passed to every program started from it. `.env` files are one way to set them. A terminal may already hold one, and `load_dotenv()` won't overwrite it by default.
- **Execution policy (PowerShell):** a Windows setting that decides whether PowerShell may run script files (`.ps1`). The default, `Restricted`, blocks them all. `RemoteSigned` allows your own scripts and blocks unsigned downloaded ones.
- **FastAPI:** a Python library for building the backend. It handles requests like `GET /posts?page=2`, queries the database, and returns JSON.
- **Auto-reload:** a development mode where the server watches project files and restarts itself whenever one is saved, so code changes show up without restarting by hand.
- **HTTP method:** the kind of web request. GET asks for data; POST sends new data; DELETE removes something.
- **CRUD:** Create, Read, Update, Delete: the four kinds of data operation. HTTP methods map onto them (GET = Read, POST = Create, PUT/PATCH = Update, DELETE = Delete).
- **HTML attribute:** a setting written inside an HTML tag, like `href` in `<a href="...">` or `src` in `<iframe src="...">`. Not the same as a Python attribute (see "Attribute vs method").
- **Endpoint:** one URL plus the function that answers it, e.g. `GET /posts` → the function that returns posts.
- **Decorator:** a line starting with `@` above a function, which registers or wraps that function. `@app.get("/posts")` tells FastAPI to run the function when `/posts` is visited.
- **Path (URL):** the part of a web address after the server name, e.g. `/posts` in `http://127.0.0.1:8000/posts?page=2`.
- **Query parameter:** a `name=value` pair after the `?` in a URL, e.g. `page=2`.
- **Localhost / 127.0.0.1:** the address that means "this computer". A server on it can only be reached from your own machine.
- **Port:** a numbered door on a computer that one program listens on, e.g. 8000 for the dev server. It's the `:8000` in a URL.
- **Projection (SQL):** choosing which columns a query returns, by naming them in `SELECT` instead of using `SELECT *`.
- **Row factory (psycopg):** the function psycopg uses to build each row it returns. The default gives tuples; `dict_row` gives dicts keyed by column name.
- **File watcher:** a program that notices when files change on disk and reacts, e.g. by restarting the server. WatchFiles is the one FastAPI's auto-reload uses.
- **Relative vs absolute path:** `venv` is relative (it means "`venv` inside the current folder"). `C:\Users\khush\...\build#1\venv` is absolute (it means one exact place). Code comparing paths often treats the two as different even when they point to the same folder.
- **React:** a JavaScript library for building web pages out of reusable components.
- **Component (React):** a JavaScript function that returns a piece of the page, e.g. one post card.
- **JSX:** HTML-like tags written inside JavaScript, with `{ }` to insert values.
- **Props (React):** the inputs passed into a component, like a function's arguments.
- **State (React):** data a component remembers; when it changes, React redraws that part of the page.
- **Node.js:** a program that runs JavaScript outside the browser. React's tools need it.
- **npm:** Node's package installer, the JavaScript equivalent of pip.
- **Vite:** a tool that creates a React project and runs a dev server that reloads on save.
- **`node_modules`:** the folder where npm installs a project's packages, the JavaScript equivalent of `venv`.
- **`fetch` (JavaScript):** the browser's built-in function for sending an HTTP request from code and getting the response back.
- **HTTP:** the request-and-response system the web runs on. A browser (or code) sends a request like `GET /posts?page=1`, and a server sends back a response.
- **Build tool:** a program that turns the code you write (e.g. JSX) into files a browser can run, and usually runs a dev server too. Vite is one.
- **Next.js:** a framework built on React that adds its own server, so it acts as both frontend and backend.
- **Create React App (CRA):** the old official tool for starting React projects, no longer maintained; replaced by tools like Vite.
- **LTS (long-term support):** a version of a tool that gets bug and security fixes for a long time. The safe default choice.
- **`package-lock.json`:** the file npm writes recording the exact version of every installed package, so a reinstall gets the same ones. Commit it.
- **Destructuring (JavaScript):** unpacking values into separate variables, e.g. `const [a, b] = list`. Like Python's `a, b = some_tuple`.
- **Arrow function:** JavaScript's short function syntax, e.g. `(x) => x + 1`. Like Python's `lambda x: x + 1`.
- **Fragment (React):** `<> ... </>`, an invisible wrapper that lets a component return several elements as one.
- **HMR (hot module replacement):** Vite swapping in edited code on save without a full page reload.
- **Promise (JavaScript):** an IOU for a value that will arrive later, e.g. what `fetch` returns. `.then(fn)` runs `fn` when the value arrives.
- **`useEffect` (React):** runs code after a component appears on screen. With `[]` as the second argument, it runs only once.
- **Imperative vs declarative:** imperative code says each step to change the page (find this element, change its text). Declarative code describes what the page should look like for the current data, and a library like React works out the steps.
- **`.map` (JavaScript):** builds a new array by running a function on each item, e.g. turning a list of posts into a list of `<PostCard>` tags.
- **Template literal (JavaScript):** a string in backticks where `${...}` inserts a value, e.g. `` `page=${page}` ``. Like a Python f-string.
- **Parsing:** turning text in a known format into a usable data structure, e.g. JSON text into a JavaScript object with `response.json()`.
- **Fragment (React):** `<>...</>`, an empty wrapper that lets a component return several elements as one, without adding an extra tag to the page.
- **Ternary operator:** `condition ? a : b`, an if/else that produces a value: `a` if the condition is true, otherwise `b`. Python's version is `a if condition else b`.
- **Expression vs statement:** an expression produces a value (`posts.length`, `x ? 1 : 2`); a statement does something but produces no value (`if`, `for`, `let`). JSX's `{ }` only accepts expressions.
- **Origin:** a website's scheme + address + port, e.g. `http://localhost:5173`. Two addresses that differ in any of the three are different origins.
- **Middleware:** code that runs on every request and response, around the endpoint functions. FastAPI's `CORSMiddleware` adds the CORS header to every answer.
- **StrictMode:** a React development-only mode, switched on in `main.jsx`, that draws each component twice (and runs effects twice) to expose code with side effects in the wrong place.
- **Scope:** where a variable exists. A function's parameters and the variables made inside it exist only inside that function.
- **Mount (React):** when a component is placed on the page for the first time.
- **Side effect:** anything a function does besides working out its return value, e.g. sending a request or changing something outside itself.
- **`null` vs `undefined`:** JavaScript's two "nothing" values. `undefined` means never given a value; `null` means deliberately empty. Python has only `None`.
- **Hook:** a React function whose name starts with `use` (`useState`, `useEffect`). Hooks can only be called inside a component.
- **Cleanup function:** a function an effect may return. React calls it before running the effect again, or when the component is removed.
- **WebSocket:** a connection between browser and server that stays open, so either side can send messages at any time. Vite uses one to push code changes into the page.
- **Fast Refresh:** React's hot reload in Vite. Saving a file swaps in the new code without resetting the components' state.
- **Parameter vs argument:** the parameter is the name in a function's definition (`(page) =>`); the argument is the value passed in when calling it (`API_URL(2)`).
- **Race condition:** a bug where the result depends on which of two overlapping tasks finishes first, e.g. two page requests answering in the wrong order.
- **Closure:** a function remembers the variables from the place where it was created, and keeps using them later, even after that code has finished running.
- **Productive failure:** a learning approach where you attempt a problem and fail before being shown the solution, which tends to give deeper understanding. It's the idea behind this project's "tree of paths" hints.
- **Callback:** a function you hand to something else, which then decides when and how often to call it. Sometimes later (`addEventListener`, `.then`), sometimes immediately (`forEach`, `map`).
- **`innerHTML`:** the HTML inside an element, as text. Setting it to `""` empties the element.
- **Pydantic:** the Python library FastAPI uses to check data against type annotations and shape the JSON it returns.
- **Uvicorn:** the server program that listens for web requests and passes them to FastAPI.
- **HTTP 422:** the error code FastAPI returns when a request has the wrong shape, e.g. `?page=abc` for an `int`.
- **CORS:** a browser rule that blocks a web page from calling a backend at a different address unless the backend says it's allowed.
- **Connection pool:** a set of database connections kept open and reused between requests, instead of opening a new one each time.
- **Global Python vs venv Python:** the global Python is installed once for the whole computer. A venv's Python is the project's own. Which one runs depends on the interpreter selected in VS Code or the terminal; a traceback's file paths reveal which it was.
- **Glob pattern:** wildcard syntax for matching file names, such as `*`, `?` and `[abc]`. `.gitignore` uses it. Put `\` in front of a special character to mean it literally.
- **Hashing:** turning a key into a number with a fixed formula, then using that number to jump straight to a storage slot. It's why `key in some_dict` is fast whatever the dict's size, while `x in some_list` checks items one by one. Postgres has hash indexes based on the same idea, but its default index type is a B-tree.
- **Greedy algorithm:** an algorithm that builds a result one step at a time, at each step picking the option that looks best by a simple measure, and never revisiting a pick. A **randomised greedy** algorithm makes the best-looking option more likely rather than certain; the reshuffle does this, favouring bigger piles. With a **feasibility check**, it also refuses any choice that would make finishing impossible. The reshuffle uses this.
- **Header:** extra information sent along with a web request, such as the User-Agent.
- **Idempotent:** an operation that leaves the same result whether it runs once or many times. `INSERT ... ON CONFLICT DO NOTHING` makes ingestion idempotent.
- **Index:** a sorted lookup the database keeps so it can find rows quickly, like the index at the back of a textbook. It's a separate object from the table, created with `CREATE INDEX`. `UNIQUE` and `PRIMARY KEY` create one automatically. Every insert has to update every index, so each one slows writes down a little. Not the same as a Python list index, which is just a position number.
- **B-tree:** Postgres' default index type. It's a sorted tree, so it helps with both exact lookups and `ORDER BY`.
- **IPv6:** a newer kind of internet address. Many home and university networks still only support the older IPv4.
- **libpq:** Postgres's own C library for talking to a Postgres server. psycopg is built on it. `psycopg[binary]` bundles a copy, so nothing else needs installing.
- **JSON:** a simple text format for data, readable by both Python and JavaScript.
- **LLM:** large language model, an AI that reads and writes text, such as Claude or GPT.
- **Named placeholder:** a placeholder like `%(title)s`. psycopg fills it by looking up the key `"title"` in the dict you pass. Compare `%s`, which is filled by position from a tuple or list. A missing key raises `KeyError`.
- **Natural key:** an identifier taken from the data itself, such as a `url`. Compare surrogate key.
- **NoSQL:** databases that don't use SQL tables, such as Firestore.
- **NULL:** SQL's marker for "no value." It's not the same as `""` or `0`. NULL is never equal to anything, even another NULL, which is why `UNIQUE` allows many NULLs. Test for it with `IS NULL`, not `= NULL`. psycopg turns Python's `None` into NULL.
- **Normalization (data):** converting data from many differently formatted sources into one consistent shape. Not the same as database normalization in CSC343.
- **ORM:** Object-Relational Mapper, such as SQLAlchemy. Python classes stand in for tables, and the library writes the SQL.
- **Parallel lists:** two lists where items at the same position belong together, e.g. `["youtube", "rss"]` and `[30, 57]`. Nothing links them except their order, so they must be built in the same order. `random.choices(options, weights=...)` takes its options and weights this way.
- **Pigeonhole principle:** if more items go into holes than the holes can hold, some hole must overflow. Example: 57 articles can't fit into 31 gaps of 4 if 57 > 124. It's the basis of the reshuffle's feasibility formula.
- **Primary key:** the column chosen as each row's official identifier. It must be unique, never empty, and should never change.
- **Race condition:** a bug where the result depends on the timing of two overlapping operations, such as two runs both checking "does this url exist?" before either inserts.
- **Redirect:** a website's response saying "this has moved, go here instead."
- **RSS:** a format websites use to publish a list of their latest articles for programs to read.
- **Scope (local variable):** where a variable exists. A variable or parameter made inside a function is **local**: it exists only while that function runs, and is separate from any variable with the same name elsewhere. Two functions can both have a `pile_size` without affecting each other.
- **Satire vs disinformation:** satire is fake content meant to be funny, which everyone is meant to recognise as fake. Disinformation is fake content presented as real in order to deceive.
- **Savepoint:** a marker inside a transaction that lets you undo back to that point without undoing the whole transaction. In psycopg 3 you create one by nesting `with conn.transaction():` inside another. In plain SQL it's `SAVEPOINT name` / `ROLLBACK TO SAVEPOINT name` / `RELEASE SAVEPOINT name`.
- **SQLSTATE:** the 5-character code Postgres attaches to every error. The first two characters give the family: `23` is integrity constraint violations, `22` is data exceptions. psycopg turns each family into a Python error class.
- **Schema:** the definition of a database's tables, columns, types and rules.
- **SQL injection:** an attack where data (such as an article title) is pasted into SQL text and gets run as SQL. Prevented by passing values separately with `%s` placeholders.
- **Stub:** a function that exists but does nothing yet (e.g. its body is `pass`). It lets you write the code that calls it first, to discover what it must take and return.
- **Surrogate key:** a made-up identifier with no other meaning, such as `id BIGSERIAL`. Compare natural key.
- **Transaction:** a group of database changes that are saved together or not at all. After an error inside one, Postgres refuses further statements until it's undone (rolled back). In psycopg 3, `with conn.transaction():` starts one explicitly. `with psycopg.connect(...)` also creates one, hidden.
- **`rowcount`:** an attribute on a cursor that holds the number of rows the last `execute()` affected. For an INSERT with `ON CONFLICT DO NOTHING`, it's 1 if the row went in and 0 if it was skipped. It's `-1` when nothing applies.
- **`if __name__ == "__main__":`:** code under this line runs only when the file is run directly, not when another file imports it. It lets a file be both a runnable script and an importable module, e.g. for tests.
- **Fixture (pytest):** a ready-made helper pytest passes into a test when the test lists its name as a parameter, e.g. `capsys`, which captures printed output.
- **Parametrize (pytest):** `@pytest.mark.parametrize` runs one test function once per input in a list, as separate named tests.
- **Unit test:** a small check that one function, on its own, gives the expected answer for a hand-picked input. `pytest` is the standard Python tool for running many of them at once.
- **User-Agent:** a header naming the program making a web request.
- **UUID:** a long random identifier (such as `a3f1c9e2-7b4d-...`) that separate computers can generate without coordinating. Useful for systems with many writers; not needed here.
- **Type annotation:** a note in a `def` line saying what types go in and come out, e.g. `def f(x: dict) -> int:`. Python doesn't check or enforce them; they help readers and let VS Code catch mistakes.
- **Virtual environment (venv):** a project's own private copy of Python and its packages, so different projects don't interfere. It's tied to the folder it was created in.
