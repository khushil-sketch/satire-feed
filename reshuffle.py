import psycopg
import os
from dotenv import load_dotenv
import random

# load envrinment variables into runtime environment & fetch them 
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

# Stage 1: Get info from DB
with psycopg.connect(DATABASE_URL) as conn:
    with conn.cursor() as cur:
        cur.execute("""
            SELECT id,source_type 
            FROM posts

            """)
        rows = cur.fetchall()
# Psycopg code explanation:
# cur.execute(...) only sends the query. The results come back and wait on the cursor; execute doesn't hand them over.
# cur.fetchall() collects every waiting row and returns them as a list of tuples, 
# such as [(1, 'youtube'), (2, 'rss')]. Assign it to a variable, straight after the execute, inside the cursor block, 
# because the cursor closes when that block ends.

# Stage 2: Store info in a Dictionary, keys: Source_type, Value: Post_ids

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
# max_pile = the size of the biggest pile. rest_of_piles = all the other posts combined.
# rest_of_piles other posts make rest_of_piles + 1 gaps, and each gap holds at most 4 posts from the big pile.
pile_sizes = []
for source_type in source_id_map:
    pile_sizes.append(len(source_id_map[source_type]))

max_pile = max(pile_sizes)
rest_of_piles = sum(pile_sizes) - max_pile
print("max_pile =", max_pile, "rest_of_piles =", rest_of_piles, "limit =", 4 * (rest_of_piles + 1), "so", max_pile, "fits")

if max_pile > 4 * (rest_of_piles + 1):
    print("WARNING: no valid order exists. The biggest pile has", max_pile,
          "posts but only", 4 * (rest_of_piles + 1), "fit. Fetch more posts from the other sources.")

# Stage 4: Greedy Algorithm
# Two versions of the same job: turn the piles into one feed order with no more than 4 in a row.
#   Version A (chunks): place 1-4 posts from one pile at a time. The randomness is in HOW MANY.
#   Version B (one at a time): place 1 post at a time. The randomness is in WHICH PILE.
# Both use the same formula to refuse any choice that would lead to a dead end.

# === ALGORITHMS START === (the offline test copies everything between these two markers)

MAX_RUN = 4  # no more than 4 posts in a row from the same source_type


def get_sizes(piles):
    # Turns {"rss": [ids...], "youtube": [ids...]} into {"rss": 57, "youtube": 30}.
    sizes = {}
    for source_type in piles:
        sizes[source_type] = len(piles[source_type])
    return sizes


def is_finishable(sizes, blocked_pile=None):
    # The stage 3 formula as a reusable function: can the posts left still be ordered?
    # sizes is a dict of pile sizes, e.g. {"rss": 57, "youtube": 30}.
    # blocked_pile is a pile that is NOT allowed to go next (only Version A uses it).

    # Find the biggest pile, and how many posts the other piles have between them.
    biggest_pile = None
    for source_type in sizes:
        if biggest_pile is None or sizes[source_type] > sizes[biggest_pile]:
            biggest_pile = source_type
    max_pile = sizes[biggest_pile]
    rest_of_piles = sum(sizes.values()) - max_pile

    if biggest_pile == blocked_pile:
        # The biggest pile can't go next, so the gap in front of the first wall is closed.
        # Only the gaps AFTER each wall are left: rest_of_piles gaps, not rest_of_piles + 1.
        return max_pile <= MAX_RUN * rest_of_piles

    # Normal case: rest_of_piles walls make rest_of_piles + 1 gaps of up to 4 each.
    return max_pile <= MAX_RUN * (rest_of_piles + 1)


def copy_piles(source_id_map):
    # Each version pops ids out of the piles as it goes, which empties them.
    # Working on a copy keeps source_id_map untouched, so both versions can run on the same data.
    piles = {}
    for source_type in source_id_map:
        piles[source_type] = list(source_id_map[source_type])
    return piles


def add_leftovers(piles, order):
    # Fallback for when no valid choice exists (only possible if the stage 3 warning fired).
    # Every post still needs a feed_position, so the rest go on the end in one line.
    print("WARNING: stuck, so the remaining posts go on the end in one line.")
    for source_type in piles:
        while len(piles[source_type]) > 0:
            order.append(piles[source_type].pop())


# ---------- Version A: chunks (your version) ----------
def build_order_chunks(source_id_map):
    piles = copy_piles(source_id_map)
    order = []         # the feed, as a list of post ids, built up from left to right
    last_pile = None   # which pile the previous chunk came from

    while sum(get_sizes(piles).values()) > 0:   # keep going while any pile has posts
        sizes = get_sizes(piles)

        # Step 1: choose the pile. The biggest non-empty pile that isn't the last one used.
        # Never repeating the last pile is what stops two chunks joining into a run of 5+.
        chosen = None
        for source_type in piles:
            if source_type == last_pile or sizes[source_type] == 0:
                continue
            if chosen is None or sizes[source_type] > sizes[chosen]:
                chosen = source_type

        if chosen is None:   # only the last pile has posts left, and it can't go again
            add_leftovers(piles, order)
            break

        # Step 2: list the chunk sizes that are safe.
        # A size is safe if the pile has that many posts AND the posts left after it can still be finished.
        # chosen is blocked in the check, because the next chunk must come from a different pile.
        allowed_sizes = []
        biggest_possible = min(MAX_RUN, sizes[chosen])   # can't take more than 4, or more than the pile has
        for chunk_size in range(1, biggest_possible + 1):
            sizes_after = dict(sizes)                     # a copy, so the real sizes aren't changed
            sizes_after[chosen] = sizes_after[chosen] - chunk_size
            if is_finishable(sizes_after, blocked_pile=chosen):
                allowed_sizes.append(chunk_size)

        if len(allowed_sizes) == 0:
            add_leftovers(piles, order)
            break

        # Step 3: pick one of the safe sizes at random, then move that many ids into the feed.
        chunk_size = random.choice(allowed_sizes)
        for i in range(chunk_size):
            order.append(piles[chosen].pop())

        last_pile = chosen

    return order


# ---------- Version B: one post at a time (Claude's version) ----------
def build_order_one_at_a_time(source_id_map):
    piles = copy_piles(source_id_map)
    order = []         # the feed, as a list of post ids
    last_pile = None   # which pile the previous post came from
    run = 0            # how many posts in a row have come from last_pile

    while sum(get_sizes(piles).values()) > 0:   # keep going while any pile has posts
        sizes = get_sizes(piles)

        # Step 1: list the piles that are allowed for this one pick.
        allowed = []
        for source_type in piles:
            if sizes[source_type] == 0:
                continue                      # check 1: can't take from an empty pile
            if source_type == last_pile and run == MAX_RUN:
                continue                      # check 2: this would be the 5th in a row
            sizes_after = dict(sizes)         # a copy, so the real sizes aren't changed
            sizes_after[source_type] = sizes_after[source_type] - 1
            if not is_finishable(sizes_after):
                continue                      # check 3: picking it would lead to a dead end
            allowed.append(source_type)

        if len(allowed) == 0:
            add_leftovers(piles, order)
            break

        # Step 2: pick one allowed pile at random, weighted by size (a raffle: one ticket per post left).
        weights = []
        for source_type in allowed:
            weights.append(sizes[source_type])
        chosen = random.choices(allowed, weights=weights)[0]   # choices returns a list, so take item [0]

        # Step 3: move one id into the feed, then update the run.
        order.append(piles[chosen].pop())
        if chosen == last_pile:
            run = run + 1    # same pile again: the run gets longer
        else:
            run = 1          # different pile: a new run starts
        last_pile = chosen

    return order

# === ALGORITHMS END ===


# ---------- Run both versions and check the results ----------
# source_of maps each id back to its source_type, so the order can be printed as source types.
source_of = {}
for post_id, source_type in rows:
    source_of[post_id] = source_type


def longest_run(order):
    # The longest number of posts in a row from the same source_type.
    longest = 0
    current = 0
    previous = None
    for post_id in order:
        if source_of[post_id] == previous:
            current = current + 1
        else:
            current = 1
        previous = source_of[post_id]
        longest = max(longest, current)
    return longest


for name, build_order in [("A: chunks", build_order_chunks), ("B: one at a time", build_order_one_at_a_time)]:
    order = build_order(source_id_map)
    letters = ""
    for post_id in order:
        letters = letters + source_of[post_id][0].upper()   # "rss" -> "R", "youtube" -> "Y"
    print()
    print(name)
    print(letters)
    print("posts placed:", len(order), "| longest run:", longest_run(order))

