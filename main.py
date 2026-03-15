from sudoku import sudoku_generator, playable_sudoku, choose_dificulty, choose_mode
from board_operations import start_sudoku_game


def main():
    mode = choose_mode()
    difficulty = choose_dificulty()
    sudoku = playable_sudoku(difficulty, sudoku_generator(mode), mode)
    start_sudoku_game(sudoku, mode)


if __name__ == "__main__":
    main()
