# Satire Feed — Reference

## How to use this file

- This file is a **quick lookup of what's true right now**: every current decision, in one line each.
- Each section ends with a link to the matching section of [NOTES.md](NOTES.md), which explains the reasoning, the options we rejected, and examples.
- Mistakes and what they taught us are in [LESSONS.md](LESSONS.md).
- Technical terms are explained the first time they appear. There's also a glossary at the end of NOTES.md.

## Status

- ✅ RSS articles and YouTube videos can be fetched and cleaned into JSON files.
- ✅ The database is designed (decisions A1–A6 in §6).
- ✅ The Supabase database is set up and Python can connect to it (Phase B).
- ✅ The `posts` table has been created in Supabase from `schema.sql` (Phase C).
- ➡️ **Next: Phase D, the insert script.** This is a Python script that copies the posts from the JSON files into the database (see §6).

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

- It's a website that looks like an Instagram feed, where every post is satire.
- The feed uses **infinite scroll**: more posts load automatically as you scroll down.
- There are three kinds of post: **text** (satire articles), **images**, and **videos**.
- Text comes from real satire websites (via RSS, explained in §4), and later also from an AI language model (an **LLM**).
- Images will come from an AI image generator, Instagram, and the web. None of this is built yet.
- Videos come from YouTube.
- Every post is clearly labeled as satire or AI-generated, so nobody mistakes it for real news.

*Full context → [NOTES §1](NOTES.md#1-what-the-project-is)*

## 2. Architecture

### The parts of the system
- **Ingestion** is a script that collects posts and saves them to the database. It runs on a schedule, not each time someone visits.
- The **database** stores every post.
- The **backend** is a Python program that reads from the database and sends posts to the website. It will be built with **FastAPI**, a Python library for this job.
- The **frontend** is the website itself. It will be built with **React**, a JavaScript library for building websites.
- **Hosting** means each of these parts needs to run on a server that's always online, because the site is public.
- **Scheduling** means a **cron job** (a task the server runs automatically at set times) will run the ingestion script.
- **Attribution** means every RSS article and YouTube video shows a link to where it came from.
- A **content safety filter** will block inappropriate posts. It's needed for both YouTube and RSS.

### Technology choices
- The backend uses Python with FastAPI, because the ingestion scripts are already written in Python.
- The database is **Postgres** (a popular SQL database), hosted by a company called **Supabase**.
- Python talks to the database using a library called **psycopg** (see decision A6).
- The frontend uses React.
- The AI text service has not been chosen yet.
- The AI image service has not been chosen yet.
- Videos come from the **YouTube Data API**, which is YouTube's official way for programs to search for videos. An **API** is a defined way for one program to request data from another.

*Full context → [NOTES §2](NOTES.md#2-architecture)*

## 3. Content policy

- **Allowed topics:** culture, tech, sports, lifestyle, music, and absurd or fantastical stories.
- **Not allowed:** political satire and economic satire.
- Real people can appear in posts, except as the subject of a political or economic story.
- Filtering will be done by an LLM that reads each post and decides whether it's about politics or the economy.
- Category tags from the RSS feeds are not used for filtering, because testing showed they would remove good articles.
- We prefer satire sites that rarely write about politics, so the filter has less to remove.

*Full context → [NOTES §3](NOTES.md#3-content-policy)*

## 4. Sources

### RSS feeds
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
- Find a site's feed address from its homepage, rather than guessing it.
- Send a **User-Agent** header (a short label saying which program is asking), because some sites refuse requests without one.
- After following a redirect, check that the result is really an RSS feed from the expected site.
- Always open files with `encoding="utf-8"`, so special characters are saved correctly on Windows.

### YouTube
- `fetch_youtube.py` searches for "AI generated dog memes" and gets 30 videos per run.
- We get 30 videos because the feed-mixing rule needs videos to be at least 20% of all posts (see §6).
- One run uses about 101 of the 10,000 free **quota units** YouTube allows per day. Quota units are YouTube's way of limiting how much each program can use the API.
- YouTube results still need a content safety filter.

### Images and AI text
- Neither is built yet.
- Getting images from Instagram is blocked for now, because Instagram doesn't give hobby projects API access.

*Full context → [NOTES §4](NOTES.md#4-sources)*

## 5. Pipeline

- The **pipeline** is the series of steps a post goes through, from the internet to the database.
- **Step 1, fetch:** download the raw data and save it to a `raw_*.json` file.
- The raw file is **cached**, meaning it's saved and reused instead of downloaded again each time.
- **Step 2, normalize:** convert every post into the same simple format and save it to a `normalized_*.json` file.
- Normalizing is needed because each website formats its feed differently.
- **Step 3, insert:** copy the normalized posts into the database. This is Phase D, and it's next.
- **Step 4, reshuffle:** decide the order posts appear in the feed. This isn't built yet.
- All `*_output.json` files are excluded from Git, because the scripts can recreate them at any time.

*Full context → [NOTES §5](NOTES.md#5-pipeline)*

## 6. Database

### Design decisions
- **A1:** All posts go in **one table** called `posts`. If a column doesn't apply to a type of post, it's left empty for that post.
- **A2:** The feed order is stored in a column called `feed_position`. Posts are not sorted by date or by popularity.
- **A3:** Category tags from the feeds are not stored.
- **A4:** Each post is identified by an `id` number that Postgres fills in automatically (1, 2, 3…). This is the table's **primary key**: the column that uniquely identifies each row.
- **A5:** Two posts can't have the same `url`. When a post is already in the table, inserting it again quietly does nothing.
- **A6:** Python talks to the database with the `psycopg` library, and we write the SQL ourselves.
- **A6 safety rule:** always pass values into SQL with `%s` placeholders, never by building the SQL string with f-strings. This prevents **SQL injection**, an attack where text from the internet gets run as SQL.

### Feed ordering
- The feed mixes RSS articles and YouTube videos randomly.
- No more than 4 posts in a row can come from the same kind of source.
- A Python step calculates every post's `feed_position` after the posts are in the database.
- The order is recalculated every time the ingestion job runs.
- The website loads one page at a time with `ORDER BY feed_position LIMIT 20 OFFSET …`, which means "sort by position, skip the earlier pages, and return the next 20."

### Columns of the `posts` table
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

### Supabase setup (Phase B, done)
- The project is called `satire-feed` and is hosted in Ireland (`eu-west-1`). We chose to keep that region.
- Python connects through Supabase's **Session pooler** address, which contains `pooler.supabase.com`.
- The connection address, including the password, is saved in `.env` as `DATABASE_URL`. That file is never committed to Git.
- The database password uses only letters and numbers.
- Supabase pauses free projects after a period without use. Click **Restore** in the dashboard to wake it up.
- `helloworld.py` tests the connection.
- After editing `.env`, open a new terminal before running anything.

### Phase C: create the table (done)
- The table definition is saved in `schema.sql`, and it has been run in Supabase.

### Phase D: insert script (next)
- The script reads both normalized JSON files and inserts every post into `posts`.
- It turns every `""` into `None` first, so the database stores NULL.
- It inserts posts one at a time, each inside its own **savepoint** (a marker that lets the script undo just one post without undoing the rest).
- If a post breaks a database rule, only that post is undone. The script prints which post it was and carries on.
- It doesn't send `id`, `fetched_at` or `feed_position`. The database or the reshuffle step fills those in.
- A reference version is in `[AI GEN] insert_posts.py`. Write your own as `insert_posts.py`.

### Phase E: check it worked
- The table should hold 87 posts: 57 articles and 30 videos.
- Running the insert script a second time should add 0 posts.
- `published_at` should be stored as a date and time, not as text.

*Full context → [NOTES §6](NOTES.md#6-database)*

## 7. TODO

**Now**
- [ ] Phase D: write the insert script
- [ ] Add `"type": "text"` to the RSS normalize step in `fetch_rss.py`. RSS posts don't have a `type` yet, and the database requires one (found 2026-11-24).
- [ ] Phase E: check it worked
- [ ] Fix the warning about line 2 of `.env`

**Next**
- [ ] The reshuffle step (feed ordering)
- [ ] Choose an LLM service (needed for AI text and for the topic filter)
- [ ] Choose an image-generation service
- [ ] The topic filter
- [ ] The content safety filter for YouTube and RSS
- [ ] The backend: FastAPI `GET /posts?page=N`
- [ ] The frontend: React infinite-scroll feed

**Housekeeping**
- [ ] Recreate the venv, because its `pip.exe` points at the project's old folder (see LESSONS)

**Done**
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
