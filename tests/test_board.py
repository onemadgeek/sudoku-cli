import pytest

from sudoku.board import Board
from sudoku.puzzles import PUZZLES

PUZZLE = PUZZLES[0]


def test_cannot_modify_given():
    b = Board.from_puzzle(PUZZLE)
    with pytest.raises(ValueError, match="pre-filled"):
        b.place(0, 0, 1)
    with pytest.raises(ValueError, match="pre-filled"):
        b.clear(0, 0)


def test_place_and_clear():
    b = Board.from_puzzle(PUZZLE)
    assert b.value_at(0, 2) == 0
    b.place(0, 2, 4)
    assert b.value_at(0, 2) == 4
    b.clear(0, 2)
    assert b.value_at(0, 2) == 0


def test_place_rejects_out_of_range():
    b = Board.from_puzzle(PUZZLE)
    with pytest.raises(ValueError, match="1-9"):
        b.place(0, 2, 0)
    with pytest.raises(ValueError, match="1-9"):
        b.place(0, 2, 10)


def test_fill_with_solution():
    b = Board.from_puzzle(PUZZLE)
    for i, ch in enumerate(PUZZLE.solution):
        r, c = divmod(i, 9)
        if b.is_editable(r, c):
            b.place(r, c, int(ch))
    assert b.is_complete()
    assert b.matches_solution(PUZZLE.solution)
