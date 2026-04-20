import pytest

from sudoku.parser import parse_command


def test_quit():
    assert parse_command("quit").type == "quit"


def test_hint_and_check():
    assert parse_command("hint").type == "hint"
    assert parse_command("check").type == "check"


@pytest.mark.parametrize(
    "text,row,col,val",
    [
        ("A1 1", 0, 0, 1),
        ("B3 7", 1, 2, 7),
        ("i9 9", 8, 8, 9),
    ],
)
def test_place(text, row, col, val):
    cmd = parse_command(text)
    assert cmd.type == "place"
    assert cmd.coord == (row, col)
    assert cmd.value == val


def test_clear():
    cmd = parse_command("C5 clear")
    assert cmd.type == "clear"
    assert cmd.coord == (2, 4)


@pytest.mark.parametrize(
    "text", ["", "A1", "A10 3", "Z1 3", "A0 3", "A1 0", "A1 ten", "A1 clr"]
)
def test_invalid(text):
    cmd = parse_command(text)
    assert cmd.type == "invalid"
    assert cmd.error
