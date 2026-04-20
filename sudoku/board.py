from sudoku.puzzles import Puzzle

ROW_LABELS = "ABCDEFGHI"
COL_LABELS = "123456789"


class Board:
    def __init__(self, values, givens):
        self.values = values
        self.givens = givens

    @classmethod
    def from_puzzle(cls, puzzle: Puzzle):
        values = [int(c) for c in puzzle.givens]
        givens = [v != 0 for v in values]
        return cls(values, givens)

    def is_editable(self, r, c):
        return not self.givens[r * 9 + c]

    def value_at(self, r, c):
        return self.values[r * 9 + c]

    def place(self, r, c, value):
        if not 1 <= value <= 9:
            raise ValueError("Value must be 1-9.")
        if not self.is_editable(r, c):
            raise ValueError("Cannot modify a pre-filled cell.")
        self.values[r * 9 + c] = value

    def clear(self, r, c):
        if not self.is_editable(r, c):
            raise ValueError("Cannot modify a pre-filled cell.")
        self.values[r * 9 + c] = 0

    def row_values(self, r):
        return self.values[r * 9 : (r + 1) * 9]

    def col_values(self, c):
        return [self.values[r * 9 + c] for r in range(9)]

    def is_complete(self):
        return all(v != 0 for v in self.values)

    def matches_solution(self, solution):
        return "".join(str(v) for v in self.values) == solution

    def render(self):
        def group(cells):
            return " | ".join(" ".join(cells[i : i + 3]) for i in (0, 3, 6))

        divider = "    " + "------+-------+------"
        lines = ["    " + group(list(COL_LABELS))]
        for r in range(9):
            cells = [str(v) if v else "_" for v in self.row_values(r)]
            lines.append(f"  {ROW_LABELS[r]} " + group(cells))
            if r in (2, 5):
                lines.append(divider)
        return "\n".join(lines)
