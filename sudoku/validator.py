from sudoku.board import COL_LABELS, ROW_LABELS


class SudokuValidator:
    def check_board(self, board):
        msgs = []
        for r in range(9):
            msgs.extend(_dups_in(board.row_values(r), f"Row {ROW_LABELS[r]}"))
        for c in range(9):
            msgs.extend(_dups_in(board.col_values(c), f"Column {COL_LABELS[c]}"))
        for r0 in (0, 3, 6):
            for c0 in (0, 3, 6):
                cells = [
                    board.value_at(r, c)
                    for r in range(r0, r0 + 3)
                    for c in range(c0, c0 + 3)
                ]
                msgs.extend(_dups_in(cells, "the same 3x3 subgrid"))
        return msgs


def _dups_in(values, where):
    seen = set()
    out = []
    for v in values:
        if v == 0:
            continue
        if v in seen:
            out.append(f"Number {v} already exists in {where}.")
        else:
            seen.add(v)
    return out
