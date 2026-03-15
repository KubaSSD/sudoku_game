from cells import Cell
from random import shuffle, choice
from math import sqrt


def check_row(sudoku, number, x):
    """Checks if number can be written in x row.

    Arguments:
        sudoku (list): sudoku we check.
        number (int): we check if number already exist in row.
        x (int): number of row we check.

    Returns:
        bool: True if we can write number in row, False otherwise.
    """
    for cell in sudoku[x]:
        if type(cell) is Cell:
            if cell.number == number:
                return False
    return True


def check_column(sudoku, number, y):
    """Checks if number can be written in y column.

    Arguments:
        sudoku (list): sudoku we check.
        number (int): we check if number already exist in column.
        y (int): number of column we check.

    Returns:
        bool: True if we can write number in column, False otherwise.
    """
    for row in sudoku:
        if type(row[y]) is Cell:
            if row[y].number == number:
                return False
    return True


def check_box(sudoku, number, x, y, size=9):
    """Checks if number can be written in box.

    Arguments:
        sudoku (list): sudoku we check.
        number (int): we check if number already exist in box.
        x (int): coordinate x to choose box.
        y (int): coordinate y to choose box.
        size (int): size of the sudoku board.
            Defaults is 9.

    Returns:
        bool: True if we can write number in box, False otherwise.
    """
    sqr = int(sqrt(size))
    box_x = x // sqr
    box_y = y // sqr
    for i in range(sqr):
        for j in range(sqr):
            if type(sudoku[sqr * box_x + i][sqr * box_y + j]) is Cell:
                if sudoku[sqr * box_x + i][sqr * box_y + j].number == number:
                    return False
    return True


def check(sudoku, number, x, y, size=9):
    """Checks if number can be written in cell.

    Arguments:
        sudoku (list): sudoku we check.
        number (int): number we check if can be written in cell.
        x (int): coordinate x.
        y (int): coordinate y.
        size (int): size of the sudoku board.
            Defaults is 9.

    Returns:
        bool: True if we can write number in cell, False otherwise.
    """
    if not check_row(sudoku, number, x):
        return False
    if not check_column(sudoku, number, y):
        return False
    if not check_box(sudoku, number, x, y, size):
        return False
    return True


def sudoku_generator(size=9):
    """Generates sudoku board with all filled cells. Sudoku is in accordance with
    the sudoku rules.

    Arguments:
        size (int): size of the sudoku board.
            Defaults is 9.

    Returns:
        sudoku (list): List in which each element is list that represents row.
    """
    x = 0
    shuffled = 0
    sudoku = [[Cell(0) for _ in range(size)] for _ in range(size)]  # Makes empty sudoku
    while x < size:
        numbers = list(range(1, size + 1))
        shuffle(numbers)  # Shuffle list of numbers to make sudoku more random
        for y in range(size):
            if sudoku[x][y] == Cell(0):
                for number in numbers:
                    if check(sudoku, number, x, y, size):
                        sudoku[x][y] = Cell(number)
                        numbers.remove(number)
                        break
        if Cell(0) in sudoku[x]:
            for i in range(size):
                sudoku[x][i] = Cell(0)
            shuffle(numbers)
            shuffled += 1
        else:
            x += 1
        if shuffled > 5:
            sudoku = [[Cell(0) for _ in range(size)] for _ in range(size)]
            x = 0
            shuffled = 0
    return sudoku


def playable_sudoku(difficulty, sudoku, size=9):
    """Removes from sudoku random cells to make it ready to play.

    Arguments:
        difficulty (int): information that tells how much cell should be removed.
        sudoku (list): full filled sudoku ready to remove cells.
        size (int): size of the sudoku board.
            Defaults is 9.

    Returns:
        sudoku (list): Modified sudoku with empty cells ready to play.
    """
    if difficulty == 1:
        empty_cells = round(size * size * 0.432)
    elif difficulty == 2:
        empty_cells = round(size * size * 0.506)
    elif difficulty == 3:
        empty_cells = round(size * size * 0.580)
    while empty_cells > 0:
        random_x = choice(range(size))
        random_y = choice(range(size))
        if sudoku[random_x][random_y] != Cell(0):
            sudoku[random_x][random_y].set_number(0)
            empty_cells -= 1
    lock_cells(sudoku, size)
    return sudoku


def choose_dificulty():
    """Player chooses difficulty level.

    Raises:
        ValueError: if decision is not 1, 2 or 3.

    Returns:
        int: chosen difficulty.
    """

    text = """\tWybierz poziom trudności
1 - Łatwy
2 - Średni
3 - Trudny\n
> """
    try:
        decision = int(input(text))
        if decision not in [1, 2, 3]:
            raise ValueError
    except ValueError:
        print("\nWpisz liczbę 1, 2 lub 3!\n")
        return choose_dificulty()
    return decision


def lock_cells(sudoku, size=9):
    """Changes not empty cells attribute if_locked status to True.

    Arguments:
        sudoku (list): sudoku with no locked cells.
        size (int): size of the sudoku board.
            Defaults is 9.
    """
    for x in range(size):
        for y in range(size):
            if sudoku[x][y].number != 0:
                sudoku[x][y].change_if_locked()


def clear_not_locked_cells(sudoku, size=9):
    """Clears not locked cells.

    Arguments:
        sudoku (list): sudoku which will be cleared.
        size (int): size of the sudoku board.
            Defaults is 9.
    """
    for x in range(size):
        for y in range(size):
            if not sudoku[x][y].if_locked:
                sudoku[x][y].set_number(0)


def solve_sudoku(sudoku, size=9):
    """Algorithm that fill empty sudoku cells.

    Arguments:
        sudoku (list): sudoku which will be filled.
        size (int): size of the sudoku board.
            Defaults is 9.

    Returns:
        bool: True if sudoku can be solved, False otherwise.
    """
    for x in range(size):
        for y in range(size):
            if sudoku[x][y].number == 0:
                numbers = list(range(1, size + 1))
                shuffle(numbers)
                for number in numbers:
                    if check(sudoku, number, x, y, size):
                        sudoku[x][y].set_number(number)
                        if solve_sudoku(sudoku, size):
                            return True
                        sudoku[x][y].set_number(0)
                return False
    return True


def ask_for_help(sudoku, x, y, size=9):
    """Gives information which numbers can be written in cell to keep sudoku rules.

    Arguments:
        sudoku (list): sudoku board in which we want check possible numbers in cell.
        x (int): coordinate x.
        y (int): coordinate y.
        size (int): size of the sudoku board.
            Defaults is 9.

        Returns:
            str: Information that will be displayed about which number can be written
                in cell.
    """
    matching_numbers = ""
    for possible_number in range(1, size + 1):
        if check(sudoku, possible_number, x, y, size):
            matching_numbers += (" " + str(possible_number))
    if sudoku[x][y].number == 0:
        if not matching_numbers:
            return "Nie ma możliwej liczby do wpisania, spróbuj pozmieniać plansze"
        else:
            return "Możliwe liczby to" + matching_numbers
    else:
        return "To pole już jest uzupełnione"


def try_to_write_cell(sudoku, new_number, x, y, size=9):
    """Changes cell in sudoku if new_number can be written in chosen cell.

    Arguments:
        sudoku (list): sudoku board in which we want change cell.
        new_number (int): number that will be written in cell.
        x (int): coordinate x.
        y (int): coordinate y.
        size (int): size of the sudoku board.
            Defaults is 9.

        Returns:
            str: "" if number can be written in cell, otherwise returns information
                why cell cannot be modified.
    """
    if sudoku[x][y].if_locked:
        mesage = "Nie możesz modyfikować tego pola"
    else:
        if check(sudoku, new_number, x, y, size):
            sudoku[x][y].set_number(new_number)
            mesage = ""
        else:
            mesage = "Nie można wstawić tu tej liczby"
    return mesage


def choose_mode():
    """Player chooses game mode.

    Raises:
        ValueError: if decision is not 1, or 2.

    Returns:
        int: chosen mode.
    """

    text = """ZACZYNAMY ROZGRYWKĘ\n
\tWybierz tryb gry
1 - Mini-sudoku (4 wiersze/kulumny)
2 - Sudoku (9x9)\n
> """
    try:
        decision = int(input(text))
        if decision not in [1, 2]:
            raise ValueError
    except ValueError:
        print("\nWpisz liczbę 1 lub 2!\n")
        return choose_mode()
    if decision == 1:
        return 4
    elif decision == 2:
        return 9
