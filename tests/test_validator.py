from sudoku.board import Board
from sudoku.puzzles import PUZZLES
from sudoku.validator import check_board

PUZZLE = PUZZLES[0]


def test_row_violation():
    b = Board.from_puzzle(PUZZLE)
    b.place(0, 2, 5)
    assert "Number 5 already exists in Row A." in check_board(b)


def test_column_violation():
    b = Board.from_puzzle(PUZZLE)
    b.place(2, 0, 5)
    assert "Number 5 already exists in Column 1." in check_board(b)


def test_subgrid_violation():
    b = Board.from_puzzle(PUZZLE)
    b.place(0, 2, 6)
    assert "Number 6 already exists in the same 3x3 subgrid." in check_board(b)


def test_clean_puzzle():
    b = Board.from_puzzle(PUZZLE)
    assert check_board(b) == []
