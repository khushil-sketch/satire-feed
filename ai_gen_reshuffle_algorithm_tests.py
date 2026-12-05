
## ** NOTE TO SELF: COME BACK TO THIS TESTING CODE LATER, DON'T HAVE TIME NOW. I DON'T UNDERSTAND 
## ** SHIT AI HAS WRITTEN FOR ME, I'LL WRITE MY OWN TESTS USING THIS AS REF


# Unit tests for the reshuffle algorithm, written with pytest.
#
# Run every test once:            .\venv\Scripts\python.exe -m pytest reshuffle_algorithm_tests.py -v
# Run one test on its own:        .\venv\Scripts\python.exe -m pytest "reshuffle_algorithm_tests.py::test_normal[3_piles]" -v
# Run one group of tests:         .\venv\Scripts\python.exe -m pytest reshuffle_algorithm_tests.py -k edge -v
# Run every test N times:         .\venv\Scripts\python.exe -m pytest reshuffle_algorithm_tests.py --count=100 -q
#   (--count comes from the pytest-repeat plugin. Repeats matter because the algorithm is random.)

import pytest

# The function being tested. To test your own version later, import it here instead.
from ai_gen_greedy_reshuffle_algo import build_order_one_at_a_time as build_order

MAX_RUN = 4


# ---------- Helpers ----------
def make_piles(sizes):
    # [8, 1] gives {"pile_0": [0, 1, ..., 7], "pile_1": [8]}. Every id is different.
    piles = {}
    next_id = 0
    for pile_number in range(len(sizes)):
        pile_name = "pile_" + str(pile_number)
        piles[pile_name] = []
        for i in range(sizes[pile_number]):
            piles[pile_name].append(next_id)
            next_id = next_id + 1
    return piles


def longest_run(order, piles):
    # The most posts in a row that came from the same pile.
    pile_of = {}
    for pile_name in piles:
        for post_id in piles[pile_name]:
            pile_of[post_id] = pile_name

    longest = 0
    current = 0
    previous = None
    for post_id in order:
        if pile_of[post_id] == previous:
            current = current + 1
        else:
            current = 1
        previous = pile_of[post_id]
        longest = max(longest, current)
    return longest


def check_order(sizes, capsys):
    # The three checks every test makes.
    piles = make_piles(sizes)
    order = build_order(piles)
    printed = capsys.readouterr().out   # everything the algorithm printed

    all_ids = list(range(sum(sizes)))
    assert sorted(order) == all_ids, "every post should be placed exactly once"
    assert longest_run(order, piles) <= MAX_RUN, "no more than 4 in a row from one pile"
    assert "stuck" not in printed, "the algorithm should never get stuck on a possible input"


# ---------- Test inputs: one per number of piles, 2 to 10 ----------
# Normal: realistic sizes. The first pile is the biggest, like rss today (57 rss, 30 youtube).
NORMAL_INPUTS = {
    2: [57, 30],
    3: [57, 30, 10],
    4: [57, 30, 10, 8],
    5: [57, 30, 10, 8, 6],
    6: [57, 30, 10, 8, 6, 5],
    7: [57, 30, 10, 8, 6, 5, 4],
    8: [57, 30, 10, 8, 6, 5, 4, 3],
    9: [57, 30, 10, 8, 6, 5, 4, 3, 2],
    10: [57, 30, 10, 8, 6, 5, 4, 3, 2, 1],
}

# Edge case: only JUST possible. Every other pile has 1 post, and the biggest pile is exactly at the
# limit L = 4 x (S + 1). There is no slack, so one bad pick would make it fail.
# Example with 2 piles: [8, 1] can only be RRRR Y RRRR.
EDGE_INPUTS = {}
for number_of_piles in range(2, 11):
    others = number_of_piles - 1
    EDGE_INPUTS[number_of_piles] = [MAX_RUN * (others + 1)] + [1] * others


# ---------- The tests ----------
# @pytest.mark.parametrize turns one test function into 9 tests, one per number of piles.
# ids gives each one a readable name, e.g. test_normal[3_piles].
PILE_COUNTS = list(range(2, 11))
PILE_IDS = [str(n) + "_piles" for n in PILE_COUNTS]


@pytest.mark.parametrize("number_of_piles", PILE_COUNTS, ids=PILE_IDS)
def test_normal(number_of_piles, capsys):
    check_order(NORMAL_INPUTS[number_of_piles], capsys)


@pytest.mark.parametrize("number_of_piles", PILE_COUNTS, ids=PILE_IDS)
def test_edge(number_of_piles, capsys):
    check_order(EDGE_INPUTS[number_of_piles], capsys)
