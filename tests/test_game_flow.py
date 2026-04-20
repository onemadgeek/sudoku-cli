from collections import deque

from sudoku.board import COL_LABELS, ROW_LABELS
from sudoku.game import SudokuGame
from sudoku.puzzles import PUZZLES

PUZZLE = PUZZLES[0]


def _solution_moves(puzzle):
    moves = []
    for i, ch in enumerate(puzzle.solution):
        if puzzle.givens[i] == "0":
            r, c = divmod(i, 9)
            moves.append(f"{ROW_LABELS[r]}{COL_LABELS[c]} {ch}")
    return moves


def test_end_to_end(monkeypatch, capsys):
    inputs = deque(["A1 1", "A3 5", "check", "A3 clear", "hint", "check", "quit"])
    monkeypatch.setattr("builtins.input", lambda _="": inputs.popleft())

    solved = SudokuGame(PUZZLE).run()
    out = capsys.readouterr().out

    assert solved is False
    assert "Welcome to Sudoku!" in out
    assert "Invalid move. A1 is pre-filled." in out
    i = out.index("Invalid move. A1 is pre-filled.")
    assert "Current grid:" in out[i:]
    assert "Move accepted." in out
    assert "Number 5 already exists in Row A." in out
    assert "Hint: Cell" in out
    assert "No rule violations detected." in out
    assert "Goodbye." in out


def test_win_path(monkeypatch, capsys):
    inputs = deque(_solution_moves(PUZZLE))
    monkeypatch.setattr("builtins.input", lambda _="": inputs.popleft())

    solved = SudokuGame(PUZZLE).run()
    out = capsys.readouterr().out

    assert solved is True
    assert "You have successfully completed the Sudoku puzzle!" in out


def test_no_hints_when_board_is_full(monkeypatch, capsys):
    moves = _solution_moves(PUZZLE)
    cell, val = moves[-1].split()
    moves[-1] = f"{cell} {'2' if val != '2' else '3'}"

    inputs = deque(moves + ["hint", "quit"])
    monkeypatch.setattr("builtins.input", lambda _="": inputs.popleft())

    SudokuGame(PUZZLE).run()
    out = capsys.readouterr().out

    assert "No hints available." in out
