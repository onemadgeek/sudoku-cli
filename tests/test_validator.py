from sudoku.board import Board
from sudoku.puzzles import PUZZLES

PUZZLE = PUZZLES[0]
from sudoku.validator import SudokuValidator


def test_row_violation():
    b = Board.from_puzzle(PUZZLE)
    b.place(0, 2, 5)
    assert "Number 5 already exists in Row A." in SudokuValidator().check_board(b)


def test_column_violation():
    b = Board.from_puzzle(PUZZLE)
    b.place(2, 0, 5)
    assert "Number 5 already exists in Column 1." in SudokuValidator().check_board(b)


def test_subgrid_violation():
    b = Board.from_puzzle(PUZZLE)
    b.place(0, 2, 6)
    assert (
        "Number 6 already exists in the same 3x3 subgrid."
        in SudokuValidator().check_board(b)
    )


def test_clean_puzzle():
    b = Board.from_puzzle(PUZZLE)
    assert SudokuValidator().check_board(b) == []
