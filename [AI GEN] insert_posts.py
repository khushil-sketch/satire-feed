"""
Reference version (AI-generated) of the Phase D insert script.
Savepoint version (updated 2026-11-24).

Reads the normalized RSS + YouTube JSON files and inserts every post into
the posts table in Supabase.

- Safe to run more than once: posts already in the table are skipped by
  ON CONFLICT (url) DO NOTHING (decision A5).
- A post that breaks any database rule (e.g. a text post with no title)
  is undone on its own, printed, and skipped. Every other post still goes in.
"""

import json
import os

import psycopg
from dotenv import load_dotenv

# override=True makes the .env file win over any stale copy of DATABASE_URL
# the terminal is already holding (see LESSONS: "Terminal kept a stale
# DATABASE_URL").
load_dotenv(override=True)
DATABASE_URL = os.getenv("DATABASE_URL")

INPUT_FILES = [
    "normalized_rss_output.json",
    "normalized_youtube_output.json",
]

# The columns we send in every INSERT. id, fetched_at and feed_position are
# deliberately left out: Postgres fills id and fetched_at itself, and the
# reshuffle step sets feed_position later.
COLUMNS = [
    "type",
    "source_type",
    "source",
    "title",
    "url",
    "author",
    "body",
    "published_at",
    "video_id",
    "channel_id",
    "view_count",
    "like_count",
    "comment_count",
]

# Named placeholders: %(title)s means "use the value of the key 'title' in
# the dict I'm given". So we can pass each post's dict straight to execute().
SQL = """
    INSERT INTO posts (type, source_type, source, title, url, author, body,
                       published_at, video_id, channel_id, view_count,
                       like_count, comment_count)
    VALUES (%(type)s, %(source_type)s, %(source)s, %(title)s, %(url)s,
            %(author)s, %(body)s, %(published_at)s, %(video_id)s,
            %(channel_id)s, %(view_count)s, %(like_count)s, %(comment_count)s)
    ON CONFLICT (url) DO NOTHING
"""


# ---------- Step 1: load ----------

all_posts = []

for path in INPUT_FILES:
    with open(path, "r", encoding="utf-8") as f:
        posts_in_file = json.load(f)

    print(f"Loaded {len(posts_in_file)} posts from {path}")
    all_posts = all_posts + posts_in_file


# ---------- Step 2: clean ----------

for post in all_posts:
    # 2a. Turn every "" into None, which psycopg sends to Postgres as NULL.
    # Use == "" (not `if not value`), so a view_count of 0 stays 0.
    for key, value in post.items():
        if value == "":
            post[key] = None

    # 2b. Make sure every column exists as a key. Named placeholders crash
    # with KeyError if a key is missing (RSS posts have no video_id etc.).
    # Loop over the COLUMNS list, not the post's keys: you can't find a
    # missing key by looping over the keys that are there.
    for column in COLUMNS:
        if column not in post:
            post[column] = None


# ---------- Step 3: insert, one savepoint per post ----------

inserted = 0          # new rows added
already_there = 0     # skipped by ON CONFLICT (url already in the table)
rejected = 0          # broke a database rule, undone by the savepoint

# `with psycopg.connect(...)` closes the connection when the block ends.
with psycopg.connect(DATABASE_URL) as conn:
    with conn.cursor() as cur:

        # OUTER transaction. Not nested inside another one, so it starts a
        # real transaction. When this block ends without an error, every
        # post that went in is committed together.
        with conn.transaction():

            for post in all_posts:
                # The try is OUTSIDE the inner `with`. The error must leave
                # the inner block first; that's the moment psycopg rolls back
                # to the savepoint. Then our except catches it.
                try:
                    # INNER transaction. Because it's nested inside the outer
                    # one, psycopg makes it a SAVEPOINT. If this one insert
                    # fails, only this post is undone.
                    with conn.transaction():
                        cur.execute(SQL, post)

                    # rowcount is 1 if the row went in, 0 if ON CONFLICT
                    # skipped it.

                    # rowcount is a psycogp variable that becomes 1 if a Posts is successfully inserted.
                    if cur.rowcount == 1:
                        inserted = inserted + 1
                    else:
                        already_there = already_there + 1

                # IntegrityError covers every "broke a table rule" error:
                # CheckViolation (e.g. text post with no title),
                # NotNullViolation (e.g. missing type), and so on.
                # DataError covers "the value itself is broken", e.g. a
                # published_at Postgres can't read as a date.
                # The tuple (A, B) catches either one.
                # e holds Postgres's explanation of what failed.
                except (psycopg.errors.IntegrityError, psycopg.errors.DataError) as e:
                    rejected = rejected + 1
                    print(f"Rejected post from {post['source']}: {post['url']}")
                    print(f"  Reason: {e}")

print()
print(f"Posts in files:   {len(all_posts)}")
print(f"Inserted:         {inserted}")
print(f"Already in table: {already_there}")
print(f"Rejected:         {rejected}")
