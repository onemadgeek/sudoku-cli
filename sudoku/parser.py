from dataclasses import dataclass

from sudoku.board import COL_LABELS, ROW_LABELS


@dataclass(frozen=True)
class ParsedCommand:
    type: str
    coord: tuple = None
    value: int = None
    error: str = None


def parse_command(text):
    raw = text.strip()
    if not raw:
        return ParsedCommand("invalid", error="Please enter a command.")

    lowered = raw.lower()
    if lowered == "quit":
        return ParsedCommand("quit")
    if lowered == "hint":
        return ParsedCommand("hint")
    if lowered == "check":
        return ParsedCommand("check")

    parts = raw.split()
    if len(parts) != 2:
        return ParsedCommand(
            "invalid",
            error='Use "B3 7", "C5 clear", "hint", "check", or "quit".',
        )

    coord = _parse_coord(parts[0])
    if coord is None:
        return ParsedCommand(
            "invalid", error="Invalid coordinate. Use row A-I and column 1-9 (e.g. B3)."
        )

    action = parts[1].lower()
    if action == "clear":
        return ParsedCommand("clear", coord=coord)
    if len(action) == 1 and action in "123456789":
        return ParsedCommand("place", coord=coord, value=int(action))
    return ParsedCommand(
        "invalid", error='Invalid action. Use a number 1-9 or "clear".'
    )


def _parse_coord(token):
    if len(token) != 2:
        return None
    r, c = token[0].upper(), token[1]
    if r not in ROW_LABELS or c not in COL_LABELS:
        return None
    return ROW_LABELS.index(r), COL_LABELS.index(c)
