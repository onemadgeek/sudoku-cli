import random

from sudoku.board import Board, COL_LABELS, ROW_LABELS
from sudoku.parser import parse_command
from sudoku.validator import SudokuValidator

PROMPT = "Enter command (e.g., A3 4, C5 clear, hint, check, quit):"


class SudokuGame:
    def __init__(self, puzzle):
        self.puzzle = puzzle
        self.board = Board.from_puzzle(puzzle)
        self.validator = SudokuValidator()

    def run(self):
        print("Welcome to Sudoku!\n")
        print("Here is your puzzle:")
        print(self.board.render())

        while True:
            print(f"\n{PROMPT}")
            cmd = parse_command(input())

            if cmd.type == "invalid":
                print(cmd.error)
                continue
            if cmd.type == "quit":
                print("Goodbye.")
                return False
            if cmd.type == "check":
                self._check()
                continue
            if cmd.type == "hint":
                self._hint()
                continue

            row, col = cmd.coord

            if not self.board.is_editable(row, col):
                print(
                    f"Invalid move. {ROW_LABELS[row]}{COL_LABELS[col]} is pre-filled."
                )
                self._show()
                continue

            if cmd.type == "clear":
                self.board.clear(row, col)
                self._show()
                continue

            self.board.place(row, col, cmd.value)
            print("Move accepted.")
            self._show()
            if self.board.matches_solution(self.puzzle.solution):
                print("\nYou have successfully completed the Sudoku puzzle!")
                return True

    def _check(self):
        msgs = self.validator.check_board(self.board)
        if not msgs:
            print("No rule violations detected.")
            return
        seen = set()
        for m in msgs:
            if m not in seen:
                print(m)
                seen.add(m)

    def _hint(self):
        empty = [
            (r, c)
            for r in range(9)
            for c in range(9)
            if self.board.is_editable(r, c) and self.board.value_at(r, c) == 0
        ]
        if not empty:
            print("No hints available.")
            return
        r, c = random.choice(empty)
        print(
            f"Hint: Cell {ROW_LABELS[r]}{COL_LABELS[c]} = {self.puzzle.solution[r * 9 + c]}"
        )

    def _show(self):
        print("\nCurrent grid:")
        print(self.board.render())
