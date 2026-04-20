import random

import pytest

from sudoku.puzzles import PUZZLES, random_puzzle

DIGITS = set("123456789")


def _is_valid(grid):
    if len(grid) != 81 or "0" in grid:
        return False
    for r in range(9):
        if set(grid[r * 9 : (r + 1) * 9]) != DIGITS:
            return False
    for c in range(9):
        if {grid[r * 9 + c] for r in range(9)} != DIGITS:
            return False
    for br in (0, 3, 6):
        for bc in (0, 3, 6):
            block = {
                grid[r * 9 + c] for r in range(br, br + 3) for c in range(bc, bc + 3)
            }
            if block != DIGITS:
                return False
    return True


def test_three_puzzles():
    assert len(PUZZLES) >= 3


@pytest.mark.parametrize("p", PUZZLES)
def test_thirty_givens(p):
    assert sum(1 for ch in p.givens if ch != "0") == 30


@pytest.mark.parametrize("p", PUZZLES)
def test_solution_valid(p):
    assert _is_valid(p.solution)


@pytest.mark.parametrize("p", PUZZLES)
def test_givens_match_solution(p):
    for g, s in zip(p.givens, p.solution):
        if g != "0":
            assert g == s


def test_random_picks_from_library():
    assert random_puzzle() in PUZZLES


def test_seeded_pick_is_deterministic():
    assert random_puzzle(random.Random(42)) is random_puzzle(random.Random(42))
