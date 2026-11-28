import psycopg
import os
import json
from dotenv import load_dotenv

## STEP 1: Read JSON files

NORMALIZED_YOUTUBE = "normalized_youtube_output.json"
NORMALIZED_RSS = "normalized_rss_output.json"

with open(NORMALIZED_YOUTUBE, "r", encoding="utf-8") as f:
    youtube_items = json.load(f)

with open(NORMALIZED_RSS, "r", encoding="utf-8") as f:
    rss_items = json.load(f)

## STEP 1.5: Combine the two lists of items into a single list of dicts
all_posts = youtube_items + rss_items

## STEP 2: Clean the data and prepare for insertion into the database

## STEP 2.1: turn empty strings into NULL
for dictionary_item in all_posts:
    for k, v in dictionary_item.items():
        if v == "":
            dictionary_item[k] = None

# Step 2.2: "video_id", "channel_id", "view_count", "like_count", "comment_count" are missing from the RSS items, but they are present in the YouTube items. So for the RSS_items, we create empty keys for them or else INSERT 
# will run into an error

columns = ["type", "source_type", "source", "title", "url", "author", "body", "published_at", "video_id", "channel_id", "view_count", "like_count", "comment_count"]

for dictionary_item in all_posts:
    for column in columns:
        if column not in dictionary_item:
            dictionary_item[column] = None

## STEP 3: Connect to the database and insert the data

# Load environment variables from .env into runtime environment
load_dotenv()

# Fetch variables
DATABASE_URL = os.getenv("DATABASE_URL")

# Structure of execut: cur.execute(sql, rows)
# the SQL is INSERT (...) VALUES (...) and the rows is a list of dicts, where each dict is a row to be inserted.

sql = """
    INSERT INTO posts (type, source_type, source, title, url, author, body, published_at, video_id, channel_id, view_count, like_count, comment_count)
    VALUES (%(type)s, %(source_type)s, %(source)s, %(title)s, %(url)s, %(author)s, %(body)s, %(published_at)s, %(video_id)s, %(channel_id)s, %(view_count)s, %(like_count)s, %(comment_count)s)
    ON CONFLICT (url) DO NOTHING
"""
# ON CONFLICT (url) DO NOTHING  - prevents duplicate URLs.

inserted = 0          # new rows added
already_there = 0     # skipped by ON CONFLICT (url already in the table)
rejected = 0 

with psycopg.connect(DATABASE_URL) as conn:
    with conn.cursor() as cur:
        with conn.transaction():
            for post in all_posts:
                try:
                    with conn.transaction():
                        cur.execute(sql, post)
                
                    if cur.rowcount == 1:
                        inserted = inserted + 1
                    else:
                        already_there = already_there + 1

                except (psycopg.errors.IntegrityError, psycopg.errors.DataError) as e:
                    rejected = rejected + 1
                    print(f"Rejected post from {post['source']}: {post['url']}")
                    print(f"  Reason: {e}")

print(f"Posts in files:   {len(all_posts)}")
print(f"Inserted:         {inserted}")
print(f"Already in table: {already_there}")
print(f"Rejected:         {rejected}")



