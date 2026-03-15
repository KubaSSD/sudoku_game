from cells import Cell
from sudoku import (check_row, check_column, check_box, check,
sudoku_generator, playable_sudoku, choose_dificulty, lock_cells, clear_not_locked_cells
, solve_sudoku, ask_for_help, try_to_write_cell
)

test_mini_sudoku = [
    [Cell(1), Cell(2), Cell(3), Cell(4)],
    [Cell(3), Cell(0), Cell(3), Cell(2)],
    [Cell(1), Cell(2), Cell(3), Cell(4)],
    [Cell(1), Cell(3), Cell(0), Cell(0)],
]

test_sudoku = [
    [Cell(5), Cell(3), Cell(4), Cell(6), Cell(7), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(7), Cell(2), Cell(1), Cell(9), Cell(5), Cell(0), Cell(0), Cell(0)],
    [Cell(1), Cell(9), Cell(8), Cell(0), Cell(0), Cell(0), Cell(0), Cell(6), Cell(0)],
    [Cell(8), Cell(5), Cell(9), Cell(0), Cell(6), Cell(0), Cell(0), Cell(0), Cell(3)],
    [Cell(4), Cell(2), Cell(6), Cell(8), Cell(0), Cell(3), Cell(0), Cell(0), Cell(1)],
    [Cell(7), Cell(1), Cell(3), Cell(0), Cell(2), Cell(0), Cell(0), Cell(4), Cell(6)],
    [Cell(9), Cell(6), Cell(0), Cell(0), Cell(0), Cell(0), Cell(2), Cell(8), Cell(0)],
    [Cell(2), Cell(0), Cell(0), Cell(4), Cell(1), Cell(9), Cell(6), Cell(0), Cell(5)],
    [Cell(3), Cell(0), Cell(0), Cell(0), Cell(8), Cell(0), Cell(0), Cell(7), Cell(9)],
    ]


def test_check_row_can_be_written():
    sudoku = test_sudoku
    # we check if number (2) can be written in first row (row with number 0)
    assert check_row(sudoku, 2, 0) is True


def test_check_row_can_be_written_mini_sudoku():
    sudoku = test_mini_sudoku
    # we check if number (3) can be written in first row (row with number 0)
    assert check_row(sudoku, 3, 3) is False


def test_check_row_cannot_be_written():
    sudoku = test_sudoku
    # we check if number (3) can be written in first row (row with number 0)
    assert check_row(sudoku, 3, 0) is False


def test_check_row_cannot_be_written_mini_sudoku():
    sudoku = test_mini_sudoku
    # we check if number (2) can be written in first row (row with number 0)
    assert check_row(sudoku, 2, 0) is False


def test_check_column_can_be_written():
    sudoku = test_sudoku
    # we check if number (4) can be written in first column (column with number 1)
    assert check_column(sudoku, 4, 1) is True


def test_check_column_can_be_written_mini_sudoku():
    sudoku = test_mini_sudoku
    # we check if number (4) can be written in first column (column with number 1)
    assert check_column(sudoku, 4, 1) is True


def test_check_column_cannot_be_written():
    sudoku = test_sudoku
    # we check if number (5) can be written in first column (column with number 1)
    assert check_column(sudoku, 5, 1) is False


def test_check_column_cannot_be_written_mini_sudoku():
    sudoku = test_mini_sudoku
    # we check if number (2) can be written in first column (column with number 1)
    assert check_column(sudoku, 2, 1) is False


def test_check_box_can_be_written():
    sudoku = test_sudoku
    # we check if number (6) can be written in top left 3x3 box
    assert check_box(sudoku, 6, 1, 0) is True


def test_check_box_can_be_written_mini_sudoku():
    sudoku = test_mini_sudoku
    # we check if number (4) can be written in top left 2x2 box
    assert check_box(sudoku, 4, 1, 0, 4) is True


def test_check_box_cannot_be_written():
    sudoku = test_sudoku
    # we check if number (5) can be written in top left 3x3 box
    assert check_box(sudoku, 5, 1, 0) is False


def test_check_box_cannot_be_written_mini_sudoku():
    sudoku = test_mini_sudoku
    # we check if number (2) can be written in top left 2x2 box
    assert check_box(sudoku, 2, 1, 0, 4) is False


def test_check_can_be_written():
    sudoku = test_sudoku
    assert check(sudoku, 6, 1, 0) is True


def test_check_can_be_written_mini_sudoku():
    sudoku = test_mini_sudoku
    assert check(sudoku, 4, 1, 0, 4) is True


def test_check_cannot_be_written():
    sudoku = test_sudoku
    assert check(sudoku, 3, 1, 0) is False


def test_check_cannot_be_written_mini_sudoku():
    sudoku = test_mini_sudoku
    assert check(sudoku, 3, 1, 0, 4) is False


def test_sudoku_generator_defaults_size():
    sudoku = sudoku_generator()
    is_full = True
    for x in range(9):
        for y in range(9):
            if sudoku[x][y].number == 0:
                is_full = False
    assert is_full is True


def test_sudoku_generator_mini_sudoku():
    size = 4
    sudoku = sudoku_generator(size)
    is_full = True
    for x in range(size):
        for y in range(size):
            if sudoku[x][y].number == 0:
                is_full = False
    assert is_full is True


def test_playable_sudoku_default_size_difficulty_1():
    sudoku = playable_sudoku(1, sudoku_generator())
    empty_cells = 0
    for x in range(9):
        for y in range(9):
            if sudoku[x][y].number == 0:
                empty_cells += 1
    assert empty_cells == 35


def test_playable_sudoku_mini_sudoku_difficulty_1():
    size = 4
    sudoku = playable_sudoku(1, sudoku_generator(size), size)
    empty_cells = 0
    for x in range(size):
        for y in range(size):
            if sudoku[x][y].number == 0:
                empty_cells += 1
    assert empty_cells == 7


def test_playable_sudoku_default_size_difficulty_2():
    sudoku = playable_sudoku(2, sudoku_generator())
    empty_cells = 0
    for x in range(9):
        for y in range(9):
            if sudoku[x][y].number == 0:
                empty_cells += 1
    assert empty_cells == 41


def test_playable_sudoku_mini_sudoku_difficulty_2():
    size = 4
    sudoku = playable_sudoku(2, sudoku_generator(size), size)
    empty_cells = 0
    for x in range(size):
        for y in range(size):
            if sudoku[x][y].number == 0:
                empty_cells += 1
    assert empty_cells == 8


def test_playable_sudoku_default_size_difficulty_3():
    sudoku = playable_sudoku(3, sudoku_generator())
    empty_cells = 0
    for x in range(9):
        for y in range(9):
            if sudoku[x][y].number == 0:
                empty_cells += 1
    assert empty_cells == 47


def test_playable_sudoku_mini_sudoku_difficulty_3():
    size = 4
    sudoku = playable_sudoku(3, sudoku_generator(size), size)
    empty_cells = 0
    for x in range(size):
        for y in range(size):
            if sudoku[x][y].number == 0:
                empty_cells += 1
    assert empty_cells == 9


def test_choose_difficulty_1(monkeypatch):
    def return_one(_):
        return "1"
    monkeypatch.setattr('builtins.input', return_one)
    difficulty = choose_dificulty()
    assert difficulty == 1


def test_choose_difficulty_2(monkeypatch):
    def return_two(_):
        return "2"
    monkeypatch.setattr('builtins.input', return_two)
    difficulty = choose_dificulty()
    assert difficulty == 2


def test_choose_difficulty_3(monkeypatch):
    def return_three(_):
        return "3"
    monkeypatch.setattr('builtins.input', return_three)
    difficulty = choose_dificulty()
    assert difficulty == 3


def test_choose_difficulty_invalid_start(monkeypatch):
    inputs = iter(['7', 'z', '2'])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    assert choose_dificulty() == 2


def test_lock_cells():
    sudoku = test_sudoku
    lock_cells(sudoku)
    locked_correctly = True
    for x in range(9):
        for y in range(9):
            if sudoku[x][y].number == 0 and sudoku[x][y].if_locked is True:
                locked_correctly = False
            elif sudoku[x][y].number != 0 and sudoku[x][y].if_locked is False:
                locked_correctly = False
    assert locked_correctly is True


def test_lock_cells_mini_sudoku():
    sudoku = test_mini_sudoku
    size = 4
    lock_cells(sudoku, size)
    locked_correctly = True
    for x in range(size):
        for y in range(size):
            if sudoku[x][y].number == 0 and sudoku[x][y].if_locked is True:
                locked_correctly = False
            elif sudoku[x][y].number != 0 and sudoku[x][y].if_locked is False:
                locked_correctly = False
    assert locked_correctly is True


def test_clear_not_locked_cells():
    sudoku = [
    [Cell(1), Cell(0), Cell(9), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(2), Cell(3), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(8), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(5), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    ]
    sudoku[2][0].set_number(4)
    assert sudoku[2][0].number != 0
    clear_not_locked_cells(sudoku)
    assert sudoku[2][0].number == 0


def test_clear_not_locked_cells_mini_sudoku():
    sudoku = [
    [Cell(1), Cell(2), Cell(3), Cell(4)],
    [Cell(3), Cell(0), Cell(3), Cell(2)],
    [Cell(1), Cell(2), Cell(3), Cell(4)],
    [Cell(1), Cell(3), Cell(0), Cell(0)],
    ]
    sudoku[2][0].set_number(4)
    assert sudoku[2][0].number != 0
    clear_not_locked_cells(sudoku, 4)
    assert sudoku[2][0].number == 0
    pass


def test_solve_sudoku_possible_to_finish():
    sudoku = [
    [Cell(5), Cell(3), Cell(0), Cell(6), Cell(7), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(1), Cell(9), Cell(5), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(8), Cell(0), Cell(0), Cell(0), Cell(0), Cell(6), Cell(0)],
    [Cell(0), Cell(0), Cell(9), Cell(0), Cell(6), Cell(0), Cell(0), Cell(0), Cell(3)],
    [Cell(0), Cell(2), Cell(0), Cell(8), Cell(0), Cell(3), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(1), Cell(3), Cell(0), Cell(2), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(6), Cell(0), Cell(0), Cell(0), Cell(0), Cell(2), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(4), Cell(0), Cell(9), Cell(6), Cell(0), Cell(0)],
    [Cell(3), Cell(0), Cell(0), Cell(0), Cell(8), Cell(0), Cell(0), Cell(0), Cell(0)],
    ]
    assert solve_sudoku(sudoku) is True


def test_solve_sudoku_possible_to_finish_mini_sudoku():
    size = 4
    sudoku = [
    [Cell(4), Cell(3), Cell(0), Cell(0)],
    [Cell(2), Cell(0), Cell(0), Cell(4)],
    [Cell(0), Cell(2), Cell(0), Cell(3)],
    [Cell(3), Cell(4), Cell(0), Cell(1)],
    ]
    assert solve_sudoku(sudoku, size) is True


def test_solve_sudoku_unpossible_to_finish():
    sudoku = [
    [Cell(5), Cell(3), Cell(4), Cell(6), Cell(7), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(7), Cell(2), Cell(1), Cell(9), Cell(5), Cell(0), Cell(0), Cell(6)],
    [Cell(1), Cell(9), Cell(8), Cell(0), Cell(0), Cell(0), Cell(0), Cell(6), Cell(0)],
    [Cell(8), Cell(5), Cell(9), Cell(0), Cell(6), Cell(0), Cell(0), Cell(0), Cell(3)],
    [Cell(4), Cell(2), Cell(6), Cell(8), Cell(0), Cell(3), Cell(0), Cell(0), Cell(1)],
    [Cell(7), Cell(1), Cell(3), Cell(0), Cell(2), Cell(0), Cell(0), Cell(4), Cell(6)],
    [Cell(9), Cell(6), Cell(0), Cell(0), Cell(0), Cell(0), Cell(2), Cell(8), Cell(0)],
    [Cell(2), Cell(0), Cell(0), Cell(4), Cell(1), Cell(9), Cell(6), Cell(0), Cell(5)],
    [Cell(3), Cell(0), Cell(0), Cell(0), Cell(8), Cell(0), Cell(0), Cell(7), Cell(9)],
    ]
    assert solve_sudoku(sudoku) is False


def test_solve_sudoku_unpossible_to_finish_mini_sudoku():
    size = 4
    sudoku = [
    [Cell(4), Cell(3), Cell(2), Cell(0)],
    [Cell(2), Cell(0), Cell(0), Cell(4)],
    [Cell(0), Cell(2), Cell(0), Cell(3)],
    [Cell(3), Cell(4), Cell(0), Cell(1)],
    ]
    assert solve_sudoku(sudoku, size) is False


def test_ask_for_help_no_possible_numbers():
    sudoku = [
    [Cell(5), Cell(3), Cell(4), Cell(6), Cell(7), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(7), Cell(2), Cell(1), Cell(9), Cell(5), Cell(0), Cell(0), Cell(6)],
    [Cell(1), Cell(9), Cell(8), Cell(0), Cell(0), Cell(0), Cell(0), Cell(6), Cell(0)],
    [Cell(8), Cell(5), Cell(9), Cell(0), Cell(6), Cell(0), Cell(0), Cell(0), Cell(3)],
    [Cell(4), Cell(2), Cell(6), Cell(8), Cell(0), Cell(3), Cell(0), Cell(0), Cell(1)],
    [Cell(7), Cell(1), Cell(3), Cell(0), Cell(2), Cell(0), Cell(0), Cell(4), Cell(6)],
    [Cell(9), Cell(6), Cell(0), Cell(0), Cell(0), Cell(0), Cell(2), Cell(8), Cell(0)],
    [Cell(2), Cell(0), Cell(0), Cell(4), Cell(1), Cell(9), Cell(6), Cell(0), Cell(5)],
    [Cell(3), Cell(0), Cell(0), Cell(0), Cell(8), Cell(0), Cell(0), Cell(7), Cell(9)],
    ]
    mesage = ask_for_help(sudoku, 1, 0)
    assert mesage == "Nie ma możliwej liczby do wpisania, spróbuj pozmieniać plansze"


def test_ask_for_help_no_possible_numbers_mini_sudoku():
    size = 4
    sudoku = [
    [Cell(4), Cell(3), Cell(2), Cell(0)],
    [Cell(2), Cell(0), Cell(0), Cell(4)],
    [Cell(0), Cell(2), Cell(0), Cell(3)],
    [Cell(3), Cell(4), Cell(0), Cell(1)],
    ]
    mesage = ask_for_help(sudoku, 0, 3, size)
    assert mesage == "Nie ma możliwej liczby do wpisania, spróbuj pozmieniać plansze"


def test_ask_for_help():
    sudoku = [
    [Cell(1), Cell(0), Cell(9), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(2), Cell(3), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(8), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(5), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    ]
    message = ask_for_help(sudoku, 2, 0)
    assert message == "Możliwe liczby to 4 6 7"


def test_ask_for_help_mini_sudoku():
    size = 4
    sudoku = [
    [Cell(4), Cell(3), Cell(0), Cell(0)],
    [Cell(2), Cell(0), Cell(0), Cell(4)],
    [Cell(0), Cell(2), Cell(0), Cell(3)],
    [Cell(3), Cell(4), Cell(0), Cell(1)],
    ]
    message = ask_for_help(sudoku, 0, 2, size)
    assert message == "Możliwe liczby to 1 2"


def test_ask_for_help_already_filled_cell():
    sudoku = [
    [Cell(5), Cell(3), Cell(4), Cell(6), Cell(7), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(7), Cell(2), Cell(1), Cell(9), Cell(5), Cell(0), Cell(0), Cell(6)],
    [Cell(1), Cell(9), Cell(8), Cell(0), Cell(0), Cell(0), Cell(0), Cell(6), Cell(0)],
    [Cell(8), Cell(5), Cell(9), Cell(0), Cell(6), Cell(0), Cell(0), Cell(0), Cell(3)],
    [Cell(4), Cell(2), Cell(6), Cell(8), Cell(0), Cell(3), Cell(0), Cell(0), Cell(1)],
    [Cell(7), Cell(1), Cell(3), Cell(0), Cell(2), Cell(0), Cell(0), Cell(4), Cell(6)],
    [Cell(9), Cell(6), Cell(0), Cell(0), Cell(0), Cell(0), Cell(2), Cell(8), Cell(0)],
    [Cell(2), Cell(0), Cell(0), Cell(4), Cell(1), Cell(9), Cell(6), Cell(0), Cell(5)],
    [Cell(3), Cell(0), Cell(0), Cell(0), Cell(8), Cell(0), Cell(0), Cell(7), Cell(9)],
    ]
    message = ask_for_help(sudoku, 0, 0)
    assert message == "To pole już jest uzupełnione"


def test_ask_for_help_already_filled_cell_mini_sudoku():
    size = 4
    sudoku = [
    [Cell(4), Cell(3), Cell(0), Cell(0)],
    [Cell(2), Cell(0), Cell(0), Cell(4)],
    [Cell(0), Cell(2), Cell(0), Cell(3)],
    [Cell(3), Cell(4), Cell(0), Cell(1)],
    ]
    message = ask_for_help(sudoku, 0, 0, size)
    assert message == "To pole już jest uzupełnione"


def test_try_to_write_cell_possible_to_write():
    sudoku = [
    [Cell(1), Cell(0), Cell(9), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(2), Cell(3), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(8), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(5), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    ]
    message = try_to_write_cell(sudoku, 6, 2, 0)
    assert message == ""


def test_try_to_write_cell_possible_to_write_mini_sudoku():
    size = 4
    sudoku = [
    [Cell(4), Cell(3), Cell(0), Cell(0)],
    [Cell(2), Cell(0), Cell(0), Cell(4)],
    [Cell(0), Cell(2), Cell(0), Cell(3)],
    [Cell(3), Cell(4), Cell(0), Cell(1)],
    ]
    message = try_to_write_cell(sudoku, 2, 0, 2, size)
    assert message == ""


def test_try_to_write_cell_with_locked_cell():
    sudoku = [
    [Cell(1), Cell(0), Cell(9), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(2), Cell(3), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(8), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(5), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    ]
    lock_cells(sudoku)
    message = try_to_write_cell(sudoku, 6, 0, 0)
    assert message == "Nie możesz modyfikować tego pola"


def test_try_to_write_cell_with_locked_cell_mini_sudoku():
    size = 4
    sudoku = [
    [Cell(4), Cell(3), Cell(0), Cell(0)],
    [Cell(2), Cell(0), Cell(0), Cell(4)],
    [Cell(0), Cell(2), Cell(0), Cell(3)],
    [Cell(3), Cell(4), Cell(0), Cell(1)],
    ]
    lock_cells(sudoku, size)
    message = try_to_write_cell(sudoku, 2, 0, 0, size)
    assert message == "Nie możesz modyfikować tego pola"


def test_try_to_write_cell_cannot_write_number_in_cell():
    sudoku = [
    [Cell(1), Cell(0), Cell(9), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(2), Cell(3), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(8), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(5), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    [Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0), Cell(0)],
    ]
    message = try_to_write_cell(sudoku, 2, 2, 0)
    assert message == "Nie można wstawić tu tej liczby"


def test_try_to_write_cell_cannot_write_number_in_cell_mini_sudoku():
    size = 4
    sudoku = [
    [Cell(4), Cell(3), Cell(0), Cell(0)],
    [Cell(2), Cell(0), Cell(0), Cell(4)],
    [Cell(0), Cell(2), Cell(0), Cell(3)],
    [Cell(3), Cell(4), Cell(0), Cell(1)],
    ]
    message = try_to_write_cell(sudoku, 3, 0, 2, size)
    assert message == "Nie można wstawić tu tej liczby"
