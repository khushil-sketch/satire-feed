# Satire Feed — Reference

## How to use this file
[↑ Back to contents](#contents)

- This file is a **quick lookup of what's true right now**. It holds two things, one line each:
  - every current decision
  - short explanations of how each part works, such as how the insert script handles a bad post
- Each section ends with a link to the matching section of [NOTES.md](NOTES.md), which explains the reasoning, the options we rejected, and examples.
- General programming ideas (Python tooling, the web, JavaScript, React), and mistakes with what they taught us, are in [LEARNING.md](LEARNING.md).
- Technical terms are explained the first time they appear. There's also a glossary at the end of [LEARNING.md](LEARNING.md#glossary).

## Status
[↑ Back to contents](#contents)

- ✅ RSS articles and YouTube videos can be fetched and cleaned into JSON files.
- ✅ Database: designed (A1–A6), set up on Supabase, and holding 87 posts (57 RSS, 30 YouTube). Rerunning the insert adds nothing (Phases B–E, done 2026-11-27).
- ✅ Feed ordering: `reshuffle.py` writes every post's `feed_position` in one transaction (2026-12-05). Unit-testing the user's own version is deferred.
- ✅ Backend: `GET /posts?page=N` in `main.py` returns 20 posts per page in feed order, with CORS allowing the React site (2026-12-07, CORS 2026-12-10).
- ✅ Frontend: `App.jsx` shows a styled, infinitely scrolling feed of text and video cards, loading 20 posts at a time from the backend (2026-12-16). **This completes the first milestone: a working feed on your own computer.**
- 📊 The first version is about **60% done** (estimated 2026-12-16, at the first milestone; the old breakdown put the milestone at 55–60%).
- ➡️ **Next: the user tests the feed in the browser and commits it.** After that, the "Next" list in the TODO: choosing an LLM service, the filters, then deployment.

## Contents
- [How to use this file](#how-to-use-this-file)
- [Status](#status)
- [1. What the project is](#1-what-the-project-is)
- [2. Architecture](#2-architecture)
  - [The parts of the system](#the-parts-of-the-system)
  - [Technology choices](#technology-choices)
- [3. Content policy](#3-content-policy)
- [4. Sources](#4-sources)
  - [RSS feeds](#rss-feeds)
  - [Rules for reading RSS feeds](#rules-for-reading-rss-feeds)
  - [YouTube](#youtube)
  - [Images and AI text](#images-and-ai-text)
- [5. Pipeline](#5-pipeline)
- [6. Database](#6-database)
  - [Design decisions](#design-decisions)
  - [Columns of the `posts` table](#columns-of-the-posts-table)
  - [Supabase setup (Phase B, done)](#supabase-setup-phase-b-done)
  - [Phase C: create the table (done)](#phase-c-create-the-table-done)
  - [Phase D: insert script (done 2026-11-27)](#phase-d-insert-script-done-2026-11-27)
    - [How the insert script works](#how-the-insert-script-works)
  - [Phase E: check it worked (done 2026-11-27, all checks passed)](#phase-e-check-it-worked-done-2026-11-27-all-checks-passed)
- [7. Feed ordering (reshuffle)](#7-feed-ordering-reshuffle)
  - [`reshuffle.py` (done 2026-12-05)](#reshufflepy-done-2026-12-05)
    - [The feed ordering rule (decided 2026-10-07)](#the-feed-ordering-rule-decided-2026-10-07)
    - [The algorithm (decided 2026-11-28)](#the-algorithm-decided-2026-11-28)
    - [How the script works](#how-the-script-works)
- [8. Backend](#8-backend)
  - [`main.py` (done 2026-12-07)](#mainpy-done-2026-12-07)
    - [What FastAPI is](#what-fastapi-is)
    - [The plan (all steps done)](#the-plan-all-steps-done)
    - [How the endpoint works](#how-the-endpoint-works)
- [9. Frontend](#9-frontend)
  - [Setup and plan (in progress)](#setup-and-plan-in-progress)
    - [What React is](#what-react-is)
    - [The plan](#the-plan)
    - [How it's being built](#how-its-being-built)
  - [`App.jsx` — the data-loading logic (in progress, started 2026-12-09)](#appjsx--the-data-loading-logic-in-progress-started-2026-12-09)
    - [The design](#the-design)
    - [How the script works](#how-the-script-works-1)
  - [`PostCard`, styling and infinite scroll (done 2026-12-16)](#postcard-styling-and-infinite-scroll-done-2026-12-16)
    - [The design](#the-design-1)
    - [How the script works](#how-the-script-works-2)
- [10. TODO](#10-todo)

---

## 1. What the project is
[↑ Back to contents](#contents)

- It's a website that looks like an Instagram feed, where every post is satire.
- The feed uses **infinite scroll**: more posts load automatically as you scroll down.
- There are three kinds of post: **text** (satire articles), **images**, and **videos**.
- Text comes from real satire websites (via RSS, explained in §4), and later also from an AI language model (an **LLM**).
- Images will come from an AI image generator, Instagram, and the web. None of this is built yet.
- Videos come from YouTube.
- Every post is clearly labeled as satire or AI-generated, so nobody mistakes it for real news.

*Full context → [NOTES §1](NOTES.md#1-what-the-project-is)*

## 2. Architecture
[↑ Back to contents](#contents)

### The parts of the system
[↑ Back to contents](#contents)
- **Ingestion** is a script that collects posts and saves them to the database. It runs on a schedule, not each time someone visits.
- The **database** stores every post.
- The **backend** is a Python program that reads from the database and sends posts to the website. It will be built with **FastAPI**, a Python library for this job.
- The **frontend** is the website itself. It will be built with **React**, a JavaScript library for building websites.
- **Hosting** means each of these parts needs to run on a server that's always online, because the site is public.
- **Scheduling** means a **cron job** (a task the server runs automatically at set times) will run the ingestion script.
- **Attribution** means every RSS article and YouTube video shows a link to where it came from.
- A **content safety filter** will block inappropriate posts. It's needed for both YouTube and RSS.

### Technology choices
[↑ Back to contents](#contents)
- The backend uses Python with FastAPI, because the ingestion scripts are already written in Python.
- The database is **Postgres** (a popular SQL database), hosted by a company called **Supabase**.
- Python talks to the database using a library called **psycopg** (see decision A6).
- The frontend uses React.
- The AI text service has not been chosen yet.
- The AI image service has not been chosen yet.
- Videos come from the **YouTube Data API**, which is YouTube's official way for programs to search for videos. An **API** is a defined way for one program to request data from another.

*Full context → [NOTES §2](NOTES.md#2-architecture)*

## 3. Content policy
[↑ Back to contents](#contents)

- **Allowed topics:** culture, tech, sports, lifestyle, music, and absurd or fantastical stories.
- **Not allowed:** political satire and economic satire.
- Real people can appear in posts, except as the subject of a political or economic story.
- Filtering will be done by an LLM that reads each post and decides whether it's about politics or the economy.
- Category tags from the RSS feeds are not used for filtering, because testing showed they would remove good articles.
- We prefer satire sites that rarely write about politics, so the filter has less to remove.

*Full context → [NOTES §3](NOTES.md#3-content-policy)*

## 4. Sources
[↑ Back to contents](#contents)

### RSS feeds
[↑ Back to contents](#contents)
- **RSS** is a format websites use to publish a list of their latest articles so that programs can read them. No permission or API key is needed.
- `fetch_rss.py` reads 5 feeds and gets about 57 articles per run.

| Source | Feed URL | What the feed gives us |
|---|---|---|
| ClickHole | `https://www.clickhole.com/feed/` | The full article text. ⚠️ Contains explicit content, so it must pass the safety filter. |
| Reductress | `https://reductress.com/feed/` | The title and link only, with no article text. |
| The Hard Times | `https://thehardtimes.net/feed/` | The full article text. |
| The Betoota Advocate | `https://www.betootaadvocate.com/latest/rss/` | The full article text. About a third of it is political. |
| The Onion | `https://theonion.com/feed/` | The full article text. A large share of it is political. |

- An article either comes with its full text or with no text at all. There is no in-between.

### Rules for reading RSS feeds
[↑ Back to contents](#contents)
- Find a site's feed address from its homepage, rather than guessing it.
- Send a **User-Agent** header (a short label saying which program is asking), because some sites refuse requests without one.
- After following a redirect, check that the result is really an RSS feed from the expected site.
- Always open files with `encoding="utf-8"`, so special characters are saved correctly on Windows.

### YouTube
[↑ Back to contents](#contents)
- `fetch_youtube.py` searches for "AI generated dog memes" and gets 30 videos per run.
- We get 30 videos because the feed-mixing rule needs videos to be at least 20% of all posts (see §7).
- One run uses about 101 of the 10,000 free **quota units** YouTube allows per day. Quota units are YouTube's way of limiting how much each program can use the API.
- YouTube results still need a content safety filter.

### Images and AI text
[↑ Back to contents](#contents)
- Neither is built yet.
- Getting images from Instagram is blocked for now, because Instagram doesn't give hobby projects API access.

*Full context → [NOTES §4](NOTES.md#4-sources)*

## 5. Pipeline
[↑ Back to contents](#contents)

- The **pipeline** is the series of steps a post goes through, from the internet to the database.
- **Step 1, fetch:** download the raw data and save it to a `raw_*.json` file.
- The raw file is **cached**, meaning it's saved and reused instead of downloaded again each time.
- **Step 2, normalize:** convert every post into the same simple format and save it to a `normalized_*.json` file.
- Normalizing is needed because each website formats its feed differently.
- **Step 3, insert:** copy the normalized posts into the database. This is Phase D, done with `insert_posts.py`.
- **Step 4, reshuffle:** decide the order posts appear in the feed (done; see §7).
- All `*_output.json` files are excluded from Git, because the scripts can recreate them at any time.

*Full context → [NOTES §5](NOTES.md#5-pipeline)*

## 6. Database
[↑ Back to contents](#contents)

### Design decisions
[↑ Back to contents](#contents)
- **A1:** All posts go in **one table** called `posts`. If a column doesn't apply to a type of post, it's left empty for that post.
- **A2:** The feed order is stored in a column called `feed_position`. Posts are not sorted by date or by popularity.
- **A3:** Category tags from the feeds are not stored.
- **A4:** Each post is identified by an `id` number that Postgres fills in automatically (1, 2, 3…). This is the table's **primary key**: the column that uniquely identifies each row.
- **A5:** Two posts can't have the same `url`. When a post is already in the table, inserting it again quietly does nothing.
- **A6:** Python talks to the database with the `psycopg` library, and we write the SQL ourselves.
- **A6 safety rule:** always pass values into SQL with `%s` placeholders, never by building the SQL string with f-strings. This prevents **SQL injection**, an attack where text from the internet gets run as SQL.

### Columns of the `posts` table
[↑ Back to contents](#contents)
- The exact definition is in `schema.sql`.
- **`NOT NULL`** means a column must have a value in every row.
- A column can only be `NOT NULL` if every type of post has that value, because all types share one table.
- The `NOT NULL` columns are `id`, `type`, `source_type`, `source` and `fetched_at`.
- All other columns can be left empty.
- An empty value is stored as **NULL** (the database's "no value"), never as an empty string `""`.

| Column | Must have a value? | What it holds |
|---|---|---|
| `id` | Yes (automatic) | The post's number, filled in by Postgres. |
| `type` | Yes | `text`, `video` or `image`. It tells the website which card design to use. |
| `source_type` | Yes | `rss`, `youtube` or `llm`. It records where the post came from. |
| `source` | Yes | The specific site or channel, e.g. `hard_times`. |
| `title` | No | The headline, video title or caption. Text posts must have one. |
| `url` | No | The link to the original. No two posts can share one. |
| `author` | No | The writer or channel. |
| `body` | No | The article text. |
| `published_at` | No | When the original site published it. It's only used for display. |
| `fetched_at` | Yes (automatic) | When our script saved the post. Postgres fills it in. |
| `feed_position` | No | The post's place in the feed. The reshuffle step sets it. |
| `video_id` | No | YouTube's ID for the video (YouTube only). |
| `channel_id` | No | YouTube's ID for the channel (YouTube only). |
| `view_count` | No | The number of views (YouTube only). |
| `like_count` | No | The number of likes (YouTube only). |
| `comment_count` | No | The number of comments (YouTube only). |

- The database rejects a text post that has no title. This rule is written in `schema.sql` as a **CHECK constraint** (a rule every row must pass).
- The database rejects any `type` or `source_type` value that isn't in its allowed list.
- `feed_position` has an **index** (a lookup structure that keeps sorting fast). It's created by its own `CREATE INDEX` line at the end of `schema.sql`, not in the column definition.
- `id` and `url` also have indexes, which Postgres created automatically for `PRIMARY KEY` and `UNIQUE`. They let Postgres check for duplicates without reading every row.
- Other columns have no index, because every index slows down inserts. Add one only when a query starts searching or sorting by that column.

### Supabase setup (Phase B, done)
[↑ Back to contents](#contents)
- The project is called `satire-feed` and is hosted in Ireland (`eu-west-1`). We chose to keep that region.
- Python connects through Supabase's **Session pooler** address, which contains `pooler.supabase.com`.
- The connection address, including the password, is saved in `.env` as `DATABASE_URL`. That file is never committed to Git.
- The database password uses only letters and numbers.
- Supabase pauses free projects after a period without use. Click **Restore** in the dashboard to wake it up.
- `helloworld.py` tests the connection.
- After editing `.env`, open a new terminal before running anything.

### Phase C: create the table (done)
[↑ Back to contents](#contents)
- The table definition is saved in `schema.sql`, and it has been run in Supabase.

### Phase D: insert script (done 2026-11-27)
[↑ Back to contents](#contents)
- The script reads both normalized JSON files and inserts every post into `posts`.
- It turns every `""` into `None` first, so the database stores NULL.
- It inserts posts one at a time, each inside its own **savepoint** (a marker that lets the script undo just one post without undoing the rest).
- If a post breaks a database rule, only that post is undone. The script prints which post it was and carries on.
- It doesn't send `id`, `fetched_at` or `feed_position`. The database or the reshuffle step fills those in.
- A reference version is in `[AI GEN] insert_posts.py`. Write your own as `insert_posts.py`.

#### How the insert script works
[↑ Back to contents](#contents)
- The SQL uses **named placeholders** like `%(title)s`. psycopg fills each one by looking up that key in the post's dict.
- The dict is the **second argument**: `cur.execute(sql, post)`. The column names are part of the SQL text, not a separate argument.
- Every post must have all 13 column keys, because a missing key crashes the insert. The cleaning step loops over the column list and adds any missing key as `None`.
- Inserts are only saved when they're **committed**. The `with` blocks commit automatically; a plain `close()` throws everything away.
- The outer `with conn.transaction():` is the one real transaction. It commits every good post together at the end.
- A `with conn.transaction():` **nested** inside it is a savepoint, not a second transaction.
- A savepoint marks the moment just before one post's insert. If that insert fails, Postgres returns to that moment, so only that post is undone.
- Only the database is rolled back. The Python loop carries on to the next post, and the counters keep their values.
- The `try` goes **outside** the inner `with`, so psycopg sees the error and rolls back before the `except` runs.
- The savepoint is general. The database's rules decide what's rejected, so no separate Python filter is needed.
- The script catches `IntegrityError`, which covers every table-rule failure (CHECK, NOT NULL, UNIQUE, foreign key).
- It also catches `DataError`, which covers a broken value such as an unreadable date (decided 2026-11-27).
- Code mistakes and connection drops are deliberately not caught. They should stop the script.

### Phase E: check it worked (done 2026-11-27, all checks passed)
[↑ Back to contents](#contents)
- The table should hold 87 posts: 57 articles and 30 videos.
- Running the insert script a second time should add 0 posts.
- `published_at` should be stored as a date and time, not as text.
- To look at the table, use Supabase's **Table Editor** for a grid view, or the **SQL Editor** for queries like `SELECT * FROM posts ORDER BY id LIMIT 5;`.
- Always add `ORDER BY` when you want "the first few rows", because a SQL table has no built-in order.

*Full context → [NOTES §6](NOTES.md#6-database)*

## 7. Feed ordering (reshuffle)
[↑ Back to contents](#contents)

### `reshuffle.py` (done 2026-12-05)
[↑ Back to contents](#contents)
- The **reshuffle** is the script that fills in every post's `feed_position`, which is its place in the feed.

#### The feed ordering rule (decided 2026-10-07)
[↑ Back to contents](#contents)
- The feed mixes RSS articles and YouTube videos randomly.
- No more than 4 posts in a row can come from the same kind of source.
- A Python step calculates every post's `feed_position` after the posts are in the database.
- The order is recalculated every time the ingestion job runs.
- The website loads one page at a time with `ORDER BY feed_position LIMIT 20 OFFSET …`, which means "sort by position, skip the earlier pages, and return the next 20."

#### The algorithm (decided 2026-11-28)
[↑ Back to contents](#contents)
- The posts are split into one **pile** per `source_type`, stored in a dict, for example `{"rss": [...], "youtube": [...]}`. A new source like `llm` then needs no rewrite.
- A valid order exists only if the biggest pile **L** and the total of the other piles **S** satisfy **L ≤ 4 × (S + 1)**. Today that's 57 ≤ 124, so it's fine.
- The formula comes from counting gaps: S other posts create S + 1 gaps, and each gap fits at most 4 posts from the big pile.
- The script checks the formula once at the start, and prints a warning if no valid order exists.
- The order is built one post at a time. Each pick is random, weighted by how many posts each pile has left.
- A pile is skipped for a pick if it's empty, if it would make 5 in a row, or if it would leave the remaining posts impossible to finish.
- The "impossible to finish" check uses the plain formula on the piles left after the pick. It doesn't need to count the current run.
- That's because the plain check and the 4-in-a-row rule together never let the loop reach a mid-run dead end. A brute-force test of every possible run confirmed it (changed 2026-12-02; the plan had said the run must be counted).
- `reshuffle.py` now holds **two versions** of the loop, written by Claude at the user's request (2026-12-02), so they can be compared. The user will choose one.
- **Version A (chunks, the user's design):** place 1–4 posts at a time from the biggest pile that isn't the last one used. The chunk size is random, chosen from the sizes that keep the order finishable.
- Version A needs a stricter check. The pile just used can't go next, so if it's still the biggest, it must satisfy **L ≤ 4 × S**, not 4 × (S + 1).
- **Version B (one at a time):** the design described in the bullets above.
- If either version gets stuck (only possible when the upfront warning fired), the remaining posts go on the end in one line, so every post still gets a position.
- Both versions passed an offline test of 89,100 runs on fake piles, with 2 and 3 piles, and never produced 5 in a row.
- **Chosen: Version B (2026-12-04).** The user wrote it into `reshuffle.py` from memory, and Claude finished it at the user's request. Both versions, for reference, now live in `ai_gen_greedy_reshuffle_algo.py`.
- The user's version passed the same kind of offline test: 44,610 runs, 0 failures.

#### How the script works
[↑ Back to contents](#contents)
- It's built in 6 stages: read, piles, upfront check, greedy loop, offline test, write.
- **Read:** `cur.execute` sends `SELECT id, source_type FROM posts`, and `cur.fetchall()` returns the rows as a list of tuples. Store that in a variable; it stays usable after the `with` block ends.
- Reading needs no explicit transaction, because a `SELECT` changes nothing.
- **Piles:** loop over the rows. If a `source_type` isn't a key yet, set it to an empty list. Then, for every row, append the `id` to that key's list.
- **Offline test:** the algorithm is tested on fake piles 1,000 times before it touches the database.
- The tests are **pytest unit tests** in `reshuffle_algorithm_tests.py` (decided 2026-12-05, replacing a first, more complex test script).
- There are 18 tests: 9 normal inputs and 9 edge-case inputs, one of each for 2 to 10 piles.
- Every test checks three things: every post is placed exactly once, no more than 4 in a row, and no "stuck" warning.
- Normal inputs are realistic sizes, like 57 rss and 30 youtube. Edge inputs are only just possible: every other pile has 1 post and the biggest is exactly at the limit, e.g. 8 and 1.
- Run all tests with `python -m pytest reshuffle_algorithm_tests.py -v`, and one with `...::test_edge[3_piles]`.
- Run all tests N times with `--count=N`, from the `pytest-repeat` plugin. Repeats matter because the algorithm is random.
- The tests currently import `build_order_one_at_a_time` from `ai_gen_greedy_reshuffle_algo.py`. To test your own version, change that one import line.
- A file can only be imported for testing if its database code sits under `if __name__ == "__main__":`. Otherwise importing it would connect to Supabase.
- `pytest` and `pytest-repeat` are installed in the venv and listed in `requirements.txt`.
- **Deferred (2026-12-05):** the user tested their own `reshuffle.py` on the real database piles and chose to move on. Pointing the unit tests at their own function is left for later; the test file has a note to self at the top.
- **Write:** the new positions are written with `UPDATE` in one transaction, so the feed is never half old order and half new.
- That transaction has no savepoints. If one update fails, all of them are undone, which is the opposite of the insert script.

*Full context → [NOTES §7](NOTES.md#7-feed-ordering-reshuffle)*

## 8. Backend
[↑ Back to contents](#contents)

### `main.py` (done 2026-12-07)
[↑ Back to contents](#contents)

#### What FastAPI is
[↑ Back to contents](#contents)
- **FastAPI** is a Python library that turns ordinary Python functions into URLs a browser can call.
- Each URL-plus-function pair is an **endpoint**. Example: `GET /posts?page=2` runs a function that queries Supabase and returns 20 posts.
- FastAPI turns the function's return value into **JSON** (a text format for data that Python and JavaScript can both read).
- FastAPI reads the function's **type annotations** to check incoming values. For example, `page: int` rejects `?page=abc` automatically.
- FastAPI makes a free test page at `/docs` where every endpoint can be tried in the browser.
- **Uvicorn** is the program that actually listens for requests and hands them to FastAPI. FastAPI is the menu; Uvicorn is the waiter.

#### The plan (all steps done)
[↑ Back to contents](#contents)
- Step 0: commit the stage 6 reshuffle work. Already done in `b54f634`.
- Step 1 (done 2026-12-07): `fastapi[standard]==0.165.2` is installed in the venv and listed in `requirements.txt`. It brought Uvicorn 0.55.0 with it.
- Step 2 (done 2026-12-07): `main.py` has one hello-world endpoint at `/`. Open `http://127.0.0.1:8000/docs` once the server is running.
- `requirements.txt` is a list of packages kept by hand. `pip install` doesn't update it; add each new package yourself.
- **Start the server with** `fastapi dev main.py`, run from `build1` with the venv active (confirmed working 2026-12-07, after the move out of OneDrive).
- `--reload` restarts the server whenever a project file is saved.
- Inside OneDrive it restarted in a loop, because OneDrive kept touching files in `venv`. Keep the project out of OneDrive (LEARNING: "Venv inside OneDrive").
- Steps 1–2 counted as setup, so Claude did them at the user's request.
- Steps 3–6: the user then asked Claude to write the `/posts` endpoint too (2026-12-07).
- Step 3 (decided 2026-12-07): the response is a wrapper, `{"page": 2, "posts": [...], "has_more": true}`, not a bare list.
- `has_more` tells the website's infinite scroll when to stop asking for pages.
- Each post sends `id`, `type`, `source_type`, `source`, `title`, `url`, `author`, `body`, `published_at`, `video_id` and the three YouTube counts.
- `fetched_at`, `feed_position` and `channel_id` are not sent, because the website has no use for them.
- Step 4 (done): `GET /posts?page=N` uses `ORDER BY feed_position LIMIT %s OFFSET %s`.
- Step 5 (decided 2026-12-07): posts with no `feed_position` (inserted since the last reshuffle) are hidden with `WHERE feed_position IS NOT NULL`. Run `reshuffle.py` to make them appear.
- A page past the end returns an empty `posts` list with `has_more: false`, not an error.
- `page=0` or `page=abc` is rejected with a 422 error. Leaving `page` out means page 1.
- Step 6 (done): tested against the real database. Pages 1–4 return 20 posts each, page 5 returns 7 with `has_more: false` (87 in total), and `page=0` and `page=abc` both give 422.

#### How the endpoint works
[↑ Back to contents](#contents)
- It connects with `DATABASE_URL` from `.env`, the same way the other scripts do.
- It opens one new database connection per request. That's simple and fast enough for one person on a laptop.
- `dict_row` makes each row come back as a dict (`{"id": 5, "title": ...}`), which FastAPI turns straight into JSON.
- It asks for 21 rows instead of 20. If the 21st comes back, there's another page, so `has_more` is true. The 21st is then dropped.
- **CORS** (the browser rule that blocks a website from reading a backend on a different address unless the backend allows it) was added on 2026-12-10, when React first called the backend.
- `main.py` uses FastAPI's `CORSMiddleware`, allowing only `http://localhost:5173` and only GET requests. The allowed addresses live in one list, `ALLOWED_ORIGINS`; the real site's address gets added there when it's deployed.

*Full context → [NOTES §8](NOTES.md#8-backend)*

## 9. Frontend
[↑ Back to contents](#contents)

### Setup and plan (in progress)
[↑ Back to contents](#contents)

#### What React is
[↑ Back to contents](#contents)
- **React** is a JavaScript library for building web pages out of **components**: small reusable pieces, such as one `Post` card that's used 87 times.
- A component is a JavaScript function that returns what should appear on screen, written in **JSX** (HTML-like tags inside JavaScript).
- **State** is data a component remembers and can change, such as the list of posts loaded so far. When state changes, React redraws that part of the page by itself.
- **Node.js** runs JavaScript outside the browser. React's tools need it.
- **npm** is Node's package installer, the JavaScript version of pip. `package.json` plays the role of `requirements.txt`, and the `node_modules` folder plays the role of `venv`.
- **Vite** is the tool that creates the React project and runs a dev server with auto-reload, like `fastapi dev` does for the backend.
- While building, two servers run at once: the backend on port 8000 and the React site on port 5173. The browser loads the site from 5173, and the site asks 8000 for posts.
- How React works, explained from vanilla JavaScript: LEARNING §5.

#### The plan
[↑ Back to contents](#contents)
- **Decided (2026-12-07):** Vite is the build tool; plain JavaScript, not TypeScript; the React project lives in its own `frontend/` folder.
- Step 1 (done 2026-12-07): Node.js 26.14.0 LTS (long-term support) was installed with `winget`. It brought npm 11.21.3.
- Step 2 (done 2026-12-07): `npm create vite@latest frontend -- --template react` created `frontend/`, and `npm install` added React 19 and Vite 8.
- Start the React dev server with `npm run dev`, run from inside `frontend/`. It serves the site at `http://localhost:5173`.
- `frontend/node_modules` is listed in the `.gitignore` Vite created, so it's never committed.
- **Decided (2026-12-07):** the project folder was renamed from `build#1` to `build1`, because the `#` broke `npm run build`.
- Step 3 (done): just enough JavaScript and React to start (see LEARNING).
- Step 4 (done 2026-12-10): fetch page 1 from `/posts`. The browser blocked it until `main.py` allowed the React site's address (CORS, §8).
- Step 5: show the posts, with one card design per `type`: a text card, and a video card with the YouTube player. Every card shows a satire label and a link to the source.
- Step 6: load more posts as the visitor scrolls. The goal is **infinite scroll**: each new chunk of 20 is added to the bottom of one continuous list. Loading stops when `has_more` is false.
- **Decided (2026-12-09):** build a temporary "Load more" button first, then replace it with scroll detection. Both run the same "fetch the next chunk and add it" code; only the trigger differs.
- Step 7: basic styling, a single centred column like Instagram. This completes the first milestone.

#### How it's being built
[↑ Back to contents](#contents)
- **Decided (2026-12-09): the user hand-writes only the data-loading logic** in `App.jsx`: the fetch, `useEffect`, state and the Load more button.
- Once that works, Claude writes `PostCard` and the styling, and the user reviews them. Infinite scroll is the user's if the first part went well, otherwise Claude's.
- Claude's own version is kept in `frontend/src/ai_gen_app.jsx` as a reference. The user doesn't look at it. Nothing imports it, so it doesn't run.
- **Decided (2026-12-09), how hints work:** first, hints for the setup code, with the reason for each line. Then, for the logic, a **tree of paths** (the main ways the code could be written), not step-by-step hints.
- The user tries the paths, runs each one, and Claude explains why a wrong one behaves the way it does. Paths are chosen for what they teach; dead ends that only waste time are left out.
- **Decided (2026-12-15):** a new idea gets a short, proper introduction before a tree branch depends on it.
- **Decided (2026-12-15):** for the rest of the build, Claude flags rabbit holes in one line (what's worth knowing, what's safe to skip) and lets the user choose. The rule is in `CLAUDE.md`.

### `App.jsx` — the data-loading logic (in progress, started 2026-12-09)
[↑ Back to contents](#contents)
- The user hand-writes this part in `frontend/src/App.jsx`. Claude gives hints but doesn't write the code.

#### The design
[↑ Back to contents](#contents)
- Hints come in two stages: foundation hints for the setup, then a tree of paths for the logic (see "How it's being built" above).
- **The three pieces of state:** `posts` (every post loaded so far), `page` (which page to fetch next) and `hasMore` (whether the backend has more).
- **Starting values:** `posts` starts as an empty list `[]`, `page` as `1` and `hasMore` as `true`.
- `posts` starts as `[]`, not `null`, because the code loops over it and adds to it, and both crash on `null`.

#### How the script works
[↑ Back to contents](#contents)
- Stage 1, the foundation (done 2026-12-10): imports, the `App` function, the three `useState` lines, and the page skeleton (a heading, a line showing the state values, and a button that does nothing yet).
- Stage 2, tree 1 (done 2026-12-12): get page 1's posts into `posts`. The branches were where the fetch lives (in the component body, in `onClick`, or in `useEffect` with different second arguments).
- Result of tree 1: the fetch lives in `useEffect` with a second argument, so it runs once instead of looping.
- Tree 2 (started 2026-12-12): the Load more button. The branches are what `onClick` does, how the URL gets the page number, whether new posts replace or add to the list, how the button disappears, how StrictMode's duplicate is ignored, and how overlapping requests are prevented.
- Result so far (2026-12-15): the button calls `setPage(page + 1)`; the effect watches `[page]` and builds the URL with a `postsUrl(page)` helper; new posts are added with `setPosts(old => old.concat(data.posts))`; a cleanup function makes an out-of-date run ignore its answer.
- Done (2026-12-15): the button is drawn only while `hasMore` is true, and is disabled (showing "loading") while a page loads, using a `loading` state switched on at the start of the effect and off inside the ignore check.
- Tree 2 is finished. The rest was written by Claude (see the next section).

### `PostCard`, styling and infinite scroll (done 2026-12-16)
[↑ Back to contents](#contents)
- Written by Claude at the user's request, after the user finished the Load more logic.

#### The design
[↑ Back to contents](#contents)
- **Decided (2026-12-16): infinite scroll replaces the Load more button.** An invisible **sentinel** element sits below the last card. When it comes within 600 px of the screen, the next page is requested.
- The sentinel is only drawn while there's more to load, nothing is loading, and there's no error. That is what stops double requests and requests past the end.
- `loading` now starts as `true` (page 1 loads from the first draw) and is switched on by the scroll trigger for later pages, not inside the fetch effect.
- Every card shows a **Satire** label, the source's name and the date. Text cards show the title and the first 4 lines of the article; video cards show the YouTube player and the title.
- **Decided (2026-12-16): RSS bodies are turned from HTML into plain text in the browser.** The feeds send HTML (`<p>`, `<img>`, `&#x2019;`). Showing it as HTML would let a feed run code on our page, so it's never inserted as HTML.
- Errors are shown as a message. A failed page is not retried automatically.
- The styling is one centred column, 470 px wide, with light and dark modes.

#### How the script works
[↑ Back to contents](#contents)
- `SOURCE_NAMES` maps RSS source codes to readable names (`hard_times` → "The Hard Times"). YouTube posts show their channel name.
- `htmlToText` parses the body with the browser's `DOMParser` and keeps only its `textContent`.
- The fetch chain checks `response.ok`, so a backend error (e.g. 500) goes to `.catch` instead of failing on broken JSON.
- A second `useEffect` creates an `IntersectionObserver` for the sentinel (found through `useRef`) and disconnects it in its cleanup. It re-runs whenever `hasMore`, `loading` or `error` changes.
- Video iframes use `loading="lazy"`, so off-screen players aren't loaded until they're scrolled near.
- The unused Vite starter files (`App.css` and `src/assets/`) were deleted, and the page title is now "Satire Feed".

*Full context → [NOTES §9](NOTES.md#9-frontend)*

## 10. TODO
[↑ Back to contents](#contents)

**Now**
- [x] Commit the Phase D/E and reshuffle work (commits up to `32d2c22`)
- [x] `reshuffle.py`, stages 1–3: read the posts, build and shuffle the piles, and the upfront check (2026-12-02)
- [x] `reshuffle.py`, stage 4: both versions of the greedy loop written and tested offline (2026-12-02)
- [x] Choose a version: B, one post at a time. The user wrote it in `reshuffle.py`, and Claude finished it (2026-12-04)
- [x] Ran `reshuffle.py` on the real data (2026-12-05)
- [x] `reshuffle.py`, stage 6: `feed_position` written for every post (2026-12-05)
- [x] Commit the stage 6 work and the test file (`b54f634`)
- [x] Backend steps 1–2: FastAPI installed, hello-world `main.py` runs (2026-12-07)
- [x] The backend: FastAPI `GET /posts?page=N` (2026-12-07)
- [x] The frontend: a basic React page showing RSS and YouTube posts (first milestone: a working feed on your own computer, 2026-12-16)
  - [x] Load page 1 once, and add the next page on each Load more click (2026-12-13)
  - [x] Hide the button at the end, and disable it while loading (2026-12-15)
  - [x] Error handling with `.catch` (2026-12-16)
  - [x] `PostCard`, styling and infinite scroll (Claude, 2026-12-16)
- [x] Add CORS to `main.py` when the React site first calls the backend (2026-12-10)

**Next**
- [ ] Choose an LLM service (needed for AI text and for the topic filter)
- [ ] Choose an image-generation service
- [ ] The topic filter
- [ ] The content safety filter for YouTube and RSS (needed before going public)
- [ ] Later: point the unit tests (now `ai_gen_reshuffle_algorithm_tests.py`) at the user's own function (deferred 2026-12-05)
- [ ] Later: clean RSS bodies into plain text in the pipeline (`fetch_rss.py`'s normalize step) instead of in the browser, and keep each article's first image for image cards. The browser fix works, but every visitor's browser redoes the work (noted 2026-12-16).
- [ ] Later: find out why each `/posts` request takes 3–6 seconds (seen 2026-12-12). A likely cause is opening a new database connection on every request. Not urgent while building; matters before going public.

**Housekeeping**
- [x] Renamed `build#1` to `build1`, rebuilt the venv on Python 3.13.17, and `npm run build` now succeeds (2026-12-07)
- [x] Pointed VS Code at `build1env` (2026-12-08)
- [x] Moved the project out of OneDrive to `C:\Users\khush\Documents\Building - documents folder\build#1`, and rebuilt the venv there from `requirements.txt` (2026-12-07). The venv was then rebuilt again on **Python 3.13.17** at the user's request, and has FastAPI 0.165.2.
- [x] Plain `fastapi dev main.py` works now that the project is outside OneDrive, so the `--reload-exclude` workaround is retired (2026-12-07)
- [x] Fixed (checked 2026-12-05): the venv now runs on `C:\Users\khush\...\Python313` (3.13.17) and has psycopg 3.3.9. The original problem: recreate the venv. It was built from Python 3.13 under a Windows user folder (`C:\Users\USER`) that no longer exists, so VS Code falls back to the global Python 3.15, which lacks `psycopg_binary` (2026-11-29, NOTES §6 reshuffle questions)

**Done**
- [x] `insert_posts.py` catches both `IntegrityError` and `DataError` (2026-11-27)
- [x] The `.env` line 2 warning is gone: the user commented that line out, and python-dotenv skips comment lines (2026-11-27)
- [x] Phase E: 87 rows, rss 57 and youtube 30, and `published_at` is a timestamp (2026-11-27)
- [x] Phase D: `insert_posts.py` written and run. 87 inserted, 0 rejected, and a second run inserted 0 (2026-11-27)
- [x] Added `"type": "text"` to the RSS normalize step in `fetch_rss.py` (2026-11-24)
- [x] Platform research, then switching to generated content plus RSS (Sept 2026)
- [x] Content policy (2026-09-23)
- [x] Choosing the RSS sources (2026-09-23 to 10-01)
- [x] `fetch_rss.py` (2026-10-01)
- [x] `fetch_youtube.py`, with 30 videos
- [x] Database decisions A1 to A6 (2026-10-02 to 11-15)
- [x] Phase B: Supabase connected (2026-11-15)
- [x] Phase C: `schema.sql` written and run (2026-11-18)
- [x] Checked RSS URLs for tracking codes; none were found (2026-11-18)
- [x] Git and the GitHub repo `khushil-sketch/satire-feed` (2026-11-14)
