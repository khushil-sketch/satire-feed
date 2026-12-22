# Satire Feed

**A scrollable feed of satire, like Instagram but every post is a joke.**

Satire Feed pulls satire articles from sites like The Onion, ClickHole and The Hard Times, mixes them with funny YouTube videos, and shows them in one infinitely scrolling feed. Every post is labelled as satire, so nobody mistakes it for real news.

> 🚧 **Status: work in progress.** The first milestone is done: the feed works end to end on a local machine. It isn't deployed yet.

I'm building this to learn full-stack development from the ground up: databases, APIs, algorithms and React. I write most of the code by hand. Files marked `[AI GEN]` or `ai_gen_` are AI-written reference versions that I compare my own code against.

---

## What it does

- **Collects posts** from 5 satire RSS feeds and the YouTube Data API.
- **Cleans them** into one common format and stores them in a Postgres database.
- **Shuffles the feed** so articles and videos are mixed, with never more than 4 posts in a row from the same kind of source.
- **Serves the feed** through a small API, 20 posts per page.
- **Shows the feed** as text cards and embedded video cards, loading more as you scroll.

Political and economic satire is out of scope. Culture, tech, sports, music and absurd stories are in.

## How it works

```
 RSS feeds ─┐
            ├─► fetch + normalize ─► insert ─► Postgres ─► reshuffle ─► FastAPI ─► React feed
 YouTube  ──┘    (Python scripts)             (Supabase)  (feed order)  /posts      (infinite scroll)
```

| Step | File | What it does |
|---|---|---|
| Fetch | `fetch_rss.py`, `fetch_youtube.py` | Download posts and convert them into one shared format (JSON). |
| Store | `schema.sql`, `insert_posts.py` | Define the `posts` table and insert posts. Duplicates are skipped and bad rows are rejected one at a time. |
| Order | `reshuffle.py` | Give every post a `feed_position`, using a weighted random algorithm that enforces the "max 4 in a row" rule. |
| Serve | `main.py` | `GET /posts?page=N` returns 20 posts plus a `has_more` flag. |
| Display | `frontend/src/App.jsx` | The React feed, with infinite scroll. |

## Tech stack

- **Python** for the data pipeline and the backend
- **PostgreSQL**, hosted on **Supabase**, accessed with **psycopg** and hand-written SQL
- **FastAPI** with Uvicorn for the API
- **React 19** with **Vite** for the frontend (plain JavaScript)
- **pytest** for the feed-ordering tests

## Running it locally

You'll need Python 3.13, Node.js, a Supabase (or any Postgres) database, and a YouTube Data API key.

1. Create a `.env` file in the project root containing `DATABASE_URL` and `YOUTUBE_API_KEY`.
2. Set up Python:
   ```
   python -m venv venv
   venv\Scripts\activate        # on Mac/Linux: source venv/bin/activate
   pip install -r requirements.txt
   ```
3. Create the table by running `schema.sql` in your database.
4. Fill the database:
   ```
   python fetch_rss.py
   python fetch_youtube.py
   python insert_posts.py
   python reshuffle.py
   ```
5. Start the backend at http://127.0.0.1:8000 (API test page at `/docs`):
   ```
   fastapi dev main.py
   ```
6. In a second terminal, start the frontend and open http://localhost:5173:
   ```
   cd frontend
   npm install
   npm run dev
   ```

## Roadmap

- [x] RSS and YouTube ingestion
- [x] Database design and insert pipeline
- [x] Feed-ordering algorithm, with tests
- [x] Paginated API
- [x] React feed with infinite scroll
- [ ] LLM topic filter to remove political and economic satire
- [ ] Content safety filter
- [ ] AI-generated text and image posts
- [ ] Scheduled ingestion (cron) and deployment

## Project docs

The detailed write-ups are in [`docs/`](docs/):

- [REFERENCE.md](docs/REFERENCE.md): every current decision, plus how each script works
- [NOTES.md](docs/NOTES.md): the reasoning behind each decision, and the options I rejected
- [LEARNING.md](docs/LEARNING.md): concepts I learned and mistakes I made along the way
