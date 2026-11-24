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
combined_items = youtube_items + rss_items

## STEP 2: Clean the data and prepare for insertion into the database

## STEP 2.1: turn empty strings into NULL
for dictionary_item in combined_items:
    for k, v in dictionary_item.items():
        if v == "":
            dictionary_item[k] = None

# Step 2.2: each DB column exsits as a key in the dict, so we can use the dict directly in the INSERT statement. The keys in the dict must match the column names in the database table.
# missing: "video_id", "channel_id", "view_count", "like_count", "comment_count" are missing from the RSS items, but they are present in the YouTube items. The INSERT statement will handle this by inserting NULL for the missing values.
# loop through dict and if key missing, add it, assign it None value

columns = ["type", "source_type", "source", "title", "url", "author", "body", "published_at", "video_id", "channel_id", "view_count", "like_count", "comment_count"]

for dictionary_item in combined_items:
    for column in columns:
        if column not in dictionary_item:
            dictionary_item[column] = None

## Step 3: Connect to the database and insert the data

# Load environment variables from .env into runtime environment
load_dotenv()

# Fetch variables
DATABASE_URL = os.getenv("DATABASE_URL")

# Connect to the database
connection = psycopg.connect(DATABASE_URL)

cur = connection.cursor()

# Structure of executemany: cur.executemany(sql, rows)
# the SQL is INSERT (...) VALUES (...) and the rows is a list of dicts, where each dict is a row to be inserted.

sql = """
    INSERT INTO posts (type, source_type, source, title, url, author, body, published_at, video_id, channel_id, view_count, like_count, comment_count)
    VALUES (%(type)s, %(source_type)s, %(source)s, %(title)s, %(url)s, %(author)s, %(body)s, %(published_at)s, %(video_id)s, %(channel_id)s, %(view_count)s, %(like_count)s, %(comment_count)s)
    ON CONFLICT (url) DO NOTHING
"""

with psycopg.connect(DATABASE_URL) as conn:
    with conn.cursor() as cur:
        for post in combined_items:
            try:
                cur.executemany(sql, combined_items)
            
  





