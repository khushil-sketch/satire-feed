import psycopg
import os
from dotenv import load_dotenv
import random

# load envrinment variables into runtime environment & fetch them 
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

##################### STAGE 1: Get info from DB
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

##################### STAGE 2: Store info in a Dictionary, keys: Source_type, Value: Post_ids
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

##################### STAGE 3: the upfront check.
# max_pile = the size of the biggest pile. rest_of_piles = all the other posts combined.
# rest_of_piles other posts make rest_of_piles + 1 gaps, and each gap holds at most 4 posts from the big pile.
source_size = []
for source_type in source_id_map:
    source_size.append(len(source_id_map[source_type]))

max_pile = max(source_size)
rest_of_piles = sum(source_size) - max_pile
print("max_pile =", max_pile, "rest_of_piles =", rest_of_piles, "limit =", 4 * (rest_of_piles + 1), "so", max_pile, "fits")

if max_pile > 4 * (rest_of_piles + 1):
    print("WARNING: no valid order exists. The biggest pile has", max_pile,
          "posts but only", 4 * (rest_of_piles + 1), "fit. Fetch more posts from the other sources.")

##################### STAGE 4: Greedy Algorithm - following Claude's algorithm #####################
MAX_RUN_COUNT = 4 # YES, this is a constant

# checks: run a tracker: never more than 4 posts
# checks: items we want to remove still leave piles large enough for constraint to hold - run the check constraint formula
# checks: give each pile a weighting - higher the pile, higher chances of being selected
# check: run a tally, make sure no more than 4 posts per pile.
# check: run a tracker - cannot repeat previous pile

# Reference
# 1. source_id_map [keys: source_type, values: post_ids]

# Questions
# ? 1. DONE: how do i record the size of each pile? -> How do i apply the weighting?
# ? 2. DONE: how do i separate each pile?
# ? 3. DONE: What makes a pile allowed? its not empty, it hasn't been used before, it hasn't been used more than 4 times, if removing one item from it doesn't lead to a the constraint being violated.
# ? 4. DONE. How do i build the constraint check algorithm. find the max pile size, store it. no need to store max pile source.
# ? 5. where are we storing the allowed pile? 
# ? 6. How are we assigingin weights to values in the allowed pile? allowed pile doesn't have sizes.
# ? 7. How are we updating parameters to pass to the generate_allowed_piles algorithm? 
# ? 8. are we appending each post to a list?

# TO DO
# TODO: create constraint check - 
# TODO: create fallback logic i.e. once constraint fails.
# TODO: create weighting algorithm
# TODO: generate valid reshuffle - 
def count_pile_size(piles: dict) -> dict:
    pile_size = {}
    for source_type, posts in piles.items():
        pile_size[source_type] = len(posts)
    return pile_size


def copy_piles(source_id_map: dict) -> dict:
    """
    So that the original source_id_map is left untouched
    """
    piles = {}
    for sources in source_id_map:
        piles[sources] = list(source_id_map[sources])

    return piles

def constraint_check(pile_size: dict):
    # the pile on the LHS of the equation & RHS of the equation is always changing.
    # the formula only needs the number, so we extract sizes
    extract_size = []
    for source in pile_size:
        extract_size.append(pile_size[source])

    max_pile = max(extract_size)
    rest_of_piles = sum(extract_size) - max_pile

    return max_pile <= 4 * (rest_of_piles + 1)
    

def generate_allowed_piles(piles : dict , last_pile : str | None, pile_size: dict, run_count: int ):
    '''
    Allowed piles have to contain > 0 items, cannot be used more than 4 times, must pass the constraint check
    '''

    allowed_piles = []
    for source in piles:
        if pile_size[source] == 0:
            continue
        if last_pile == source and run_count == MAX_RUN_COUNT:
            # didnt undertand this at first, but i get it now. each run, we are deciding what pile content gets displayed.
            # if we hit 4, then we can't use that pile anymore. but to know we have used that pile previously, we have to check. 
            continue
        
        # add removing 1 item from pile constraint check
        pile_size_copy = dict(pile_size) 
        pile_size_copy[source] = pile_size_copy[source] - 1 # remember that pile_size_copy[source] evaluates to a number

        if not constraint_check(pile_size_copy):
            continue  # picking this pile would lead to a dead end, so skip it
        # a pile failing the constraint check doesn't mean the feed can't be finished. It means only this: "taking a post from this pile, right now, would lead to a dead end

        # FIX: a pile is only added once it has passed all three checks.
        # (Before, a FAILING pile was added and the loop stopped. The "nothing allowed" fallback lives in generate_valid_reshuffle.)
        allowed_piles.append(source)

    return allowed_piles
    
def pile_weighting_algorithm(allowed_pile : list , pile_size : dict):
    pile_weights = []
    for source in allowed_pile:
        pile_weights.append(pile_size[source])

    return pile_weights

def generate_valid_reshuffle():
    # piles, last_pile, pile_size, run_count
    piles = copy_piles(source_id_map)
    last_pile = None   # FIX: None means "no pile used yet"
    run_count = 0      # FIX: 0, because no posts have been placed yet
    reshuffled_list = []

    # FIX: the loop runs while any pile still has posts ("is there work left?").
    # The safety rules belong inside the loop, in generate_allowed_piles.
    while sum(count_pile_size(piles).values()) > 0:
        # FIX: recount every round, because posts are popped out of the piles as we go.
        pile_size = count_pile_size(piles)
        allowed_pile = generate_allowed_piles(piles, last_pile, pile_size, run_count)

        # FIX: the fallback. No pile is allowed, which can only happen if the stage 3 warning fired.
        # Every post still needs a feed_position, so the rest go on the end in one line.
        if len(allowed_pile) == 0:
            print("WARNING: stuck, so the remaining posts go on the end in one line.")
            for source in piles:
                while len(piles[source]) > 0:
                    reshuffled_list.append(piles[source].pop())
            break

        pile_weights = pile_weighting_algorithm(allowed_pile, pile_size)

        chosen = random.choices(allowed_pile, weights=pile_weights)[0]   # choices returns a list, so take item [0]

        # FIX: append a post ID, not the pile's name. .pop() removes one id from the chosen pile and returns it,
        # so this line both places the post in the feed and shrinks the pile.
        reshuffled_list.append(piles[chosen].pop())

        if last_pile == chosen:
            run_count += 1
        else:
            run_count = 1

        last_pile = chosen

    return reshuffled_list  # FIX: without a return, the function gives back None


reshuffled_list = generate_valid_reshuffle()

# Quick look at the result: one letter per post, e.g. "RRYRRRY...". (The real stage 5 test is still to write.)
source_lookup_reference_dict = {}
for post_id, source_type in rows:
    source_lookup_reference_dict[post_id] = source_type

letters = ""
for post_id in reshuffled_list:
    letters = letters + source_lookup_reference_dict[post_id][0].upper()
print(letters)
print("posts placed:", len(reshuffled_list), "of", len(rows))

##################### STAGE 6: Write each post's place in the reshuffled list into its feed_position column

sql = """
    UPDATE posts SET feed_position = %s WHERE id = %s

"""


with psycopg.connect(DATABASE_URL) as conn:
    with conn.cursor() as cur:
        with conn.transaction():
            for position, post_id in enumerate(reshuffled_list, start=1):
                cur.execute(sql, (position, post_id))
