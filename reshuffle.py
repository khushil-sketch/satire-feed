import psycopg
import os
from dotenv import load_dotenv
import random

# load envrinment variables into runtime environment & fetch them 
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")


with psycopg.connect(DATABASE_URL) as conn:
    with conn.cursor() as cur:
        cur.execute("""
            SELECT id,source_type 
            FROM posts

            """)
        rows = cur.fetchall()

# cur.execute(...) only sends the query. The results come back and wait on the cursor; execute doesn't hand them over.
# cur.fetchall() collects every waiting row and returns them as a list of tuples, 
# such as [(1, 'youtube'), (2, 'rss')]. Assign it to a variable, straight after the execute, inside the cursor block, 
# because the cursor closes when that block ends.

source_id_map = {}

for post_id, source_type in rows:
    if source_type not in source_id_map:
        source_id_map[source_type] = []

    # source_id_map[source_type] already is the list, so you call .append(...) directly on it.
    source_id_map[source_type].append(post_id) 

# shuffling the post_ids
for source_type in source_id_map:
    random.shuffle(source_id_map[source_type])

for source_type in source_id_map:
    print(source_type, len(source_id_map[source_type]))

# Stage 3: the upfront check.
# L = the biggest pile. S = all the other posts combined.
# S other posts make S + 1 gaps, and each gap holds at most 4 posts from the big pile.
pile_sizes = []
for source_type in source_id_map:
    pile_sizes.append(len(source_id_map[source_type]))

L = max(pile_sizes)
S = sum(pile_sizes) - L
print("L =", L, "S =", S, "limit =", 4 * (S + 1))

if L > 4 * (S + 1):
    print("WARNING: no valid order exists. The biggest pile has", L,
          "posts but only", 4 * (S + 1), "fit. Fetch more posts from the other sources.")

