import os

import psycopg
from psycopg.rows import dict_row
from dotenv import load_dotenv
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware

# Load DATABASE_URL from .env, the same way the other scripts do
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

# How many posts one page of the feed holds
PAGE_SIZE = 20

# Websites allowed to read this backend's answers from a browser.
# localhost:5173 is the React dev server. Add the real site's address when it's deployed.
ALLOWED_ORIGINS = ["http://localhost:5173"]

app = FastAPI()

# CORS: adds the "Access-Control-Allow-Origin" header to every response,
# which tells the browser the React site is allowed to read it
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_methods=["GET"],
)


@app.get("/")
def hello():
    return {"hello": "world"}


@app.get("/posts")
def get_posts(page: int = Query(default=1, ge=1)):
    # Page 1 skips 0 posts, page 2 skips 20, page 3 skips 40...
    offset = (page - 1) * PAGE_SIZE

    # dict_row makes each row a dict like {"id": 5, "title": "..."} instead of a tuple
    with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn:
        with conn.cursor() as cur:
            # Ask for one extra post: if it comes back, there's another page after this one
            cur.execute(
                """
                SELECT id, type, source_type, source, title, url, author, body,
                       published_at, video_id, view_count, like_count, comment_count
                FROM posts
                WHERE feed_position IS NOT NULL
                ORDER BY feed_position
                LIMIT %s OFFSET %s
                """,
                (PAGE_SIZE + 1, offset),
            )
            rows = cur.fetchall()

    has_more = len(rows) > PAGE_SIZE
    posts = rows[:PAGE_SIZE]  # drop the extra post, it only told us has_more

    return {"page": page, "posts": posts, "has_more": has_more}
