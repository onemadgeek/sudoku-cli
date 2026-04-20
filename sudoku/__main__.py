from sudoku.game import SudokuGame
from sudoku.puzzles import random_puzzle


def main():
    try:
        while SudokuGame(random_puzzle()).run():
            input("\nPress any key to play again.\n")
    except (KeyboardInterrupt, EOFError):
        print()


if __name__ == "__main__":
    main()
