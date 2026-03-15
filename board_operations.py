from blessed import Terminal
from sudoku import try_to_write_cell, solve_sudoku, ask_for_help, clear_not_locked_cells
from math import sqrt

terminal = Terminal()


def decision(sudoku, size=9):
    """Display information about game decision when player decide to finish it.
    If sudoku is successfully filled it will be returned information about win,
    otherwise it will be returned information that player was not able to finish all
    cells and sudoku board where empty cells will be filled with red color.

    Arguments:
        sudoku (list): sudoku board when player decided to finish.
        size (int): size of the sudoku board.
            Defaults is 9.

    Returns:
        str: Returns information how game ends.
    """
    print(terminal.home + terminal.clear)
    is_completed = True
    for x in sudoku:
        for cell in x:
            if cell.number == 0:
                is_completed = False
    if is_completed:

        return (terminal.bright_green + """888       888
888   o   888
888  d8b  888
888 d888b 888 888  888  .d88b.  888d888 888  888 888  888  888  8888b.  .d8888b  8888888
888d88888b888 888  888 d88P"88b 888P"   888  888 888  888  888     "88b 88K         d88P
88888P Y88888 888  888 888  888 888     888  888 888  888  888 .d888888 "Y8888b.   d88P
8888P   Y8888 Y88b 888 Y88b 888 888     Y88b 888 Y88b 888 d88P 888  888      X88  d88P
888P     Y888  "Y88888  "Y88888 888      "Y88888  "Y8888888P"  "Y888888  88888P' 8888888
                   888      888              888
              Y8b d88P Y8b d88P         Y8b d88P
               "Y88P"   "Y88P"           "Y88P"
""")
    else:
        return ("Nie udało ci się wypełnić całego sudoku\n"
                 + draw_board(sudoku, 9, 9, size, True))


def mistakes_display(mistakes):
    """Returns information about how many mistakes have been already made.

    Arguments:
        mistakes (int): number of mistakes already made.

    Returns:
        str: Returns information about mistakes with coloured counter.
    """
    text = "Po osiągnięciu 5 błędów koniec gry, błędy "
    if mistakes in {0, 1}:
        return text + terminal.green + f"{mistakes}/5" + terminal.normal
    if mistakes in {2, 3}:
        return text + terminal.orange + f"{mistakes}/5" + terminal.normal
    if mistakes in {4}:
        return text + terminal.red + f"{mistakes}/5" + terminal.normal


def draw_board(sudoku, cursor_x, cursor_y, size=9, failed_finish=False):
    """Returns string of sudoku board, cells which cannot be changed are painted blue,
    cells player can change are painted green, cells that have number = 0 are empty,
    if player decide to finish game failed_finish is changed to True and all empty
    cells are coloured red.

    Arguments:
        sudoku (list): sudoku board with cells.
        cursor_x (int): position x of cursor in terminal.
        cursor_y (int): position y of cursor in terminal.
        size (int): size of the sudoku board.
            Defaults is 9.
        failed_finish (bool): If True then empty cells are painted red, otherwise cells
            are empty.
            Defaults is False.

    Returns:
        str: Returns string representation of sudoku board.
    """
    sudoku_str = ""
    sqr = int(sqrt(size))
    for x in range(size):
        if x == 0:
            sudoku_str += ("┌" + "─" * sqr * 3 + (("┬" + "─" * sqr * 3) if size == 9
                                            else "") + "┬" + "─" * sqr * 3 + "┐" + "\n")
        row = "│"
        for y in range(size):

            value = str(sudoku[x][y].number) if sudoku[x][y].number != 0 else " "

            if sudoku[x][y].if_locked:
                if sudoku[x][y].number != 0:
                    value = terminal.bright_blue + f" {value} " + terminal.normal
                else:
                    value = f" {value} "
            else:
                if sudoku[x][y].number != 0:
                    value = terminal.bright_green + f" {value} " + terminal.normal
                else:
                    if failed_finish:
                        value = terminal.on_red + f" {value} " + terminal.normal
                    else:
                        value = f" {value} "

            if x == cursor_x and y == cursor_y:
                row += terminal.reverse + value + terminal.normal
            else:
                row += value
            if y in [sqr - 1, 2 * sqr - 1, 3 * sqr - 1]:
                row += "│"
        sudoku_str += row + "\n"
        if x == (size - 1):
            sudoku_str += ("└" + "─" * sqr * 3 + (("┴" + "─" * sqr * 3) if size == 9
                                            else "") + "┴" + "─" * sqr * 3 + "┘" + "\n")
        elif x in [sqr - 1, 2 * sqr - 1]:
            sudoku_str += ("├" + "─" * sqr * 3 + (("┼" + "─" * sqr * 3) if size == 9
                                            else "") + "┼" + "─" * sqr * 3 + "┤" + "\n")
    return sudoku_str


def draw_board_with_info(sudoku, cursor_x, cursor_y, message, mistakes, size=9):
    """Draw sudoku board with informations like how to move or what operations can be
    made, also display information about mistakes

    Arguments:
        sudoku (list): sudoku board with cells.
        cursor_x (int): position x of cursor in terminal.
        cursor_y (int): position y of cursor in terminal.
        message (str): message is displayed if player try to do wrong action for example
            he tries to clear locked cell.
        mistakes (int): number of mistakes already made.
        size (int): size of the sudoku board.
            Defaults is 9.

    Returns:
        str: text about possible moves and actions, informations about mistakes,
                messages and representation of sudoku board.
    """
    info = terminal.home + terminal.clear
    action = "P - pomoc, R - rozwiąż plansze, T - zakończ rozwiązywanie, Q - wyjście"
    moves = (" Użyj WASD do poruszania się, 1-9 do wpisywania," if size == 9
                else " Użyj WASD do poruszania się, 1-4 do wpisywania,")
    info += (f"{moves} {action}\n\n")
    info += (mistakes_display(mistakes) + "\n")
    info += message + "\n"
    board = draw_board(sudoku, cursor_x, cursor_y, size) + "\n"
    return info + board


def start_sudoku_game(sudoku, size):
    """Player starts game, sudoku board is displayed after each move, information about
    mistakes and message are changing after each move. If mistakes >= 5 there is
    displayed information that player lost and program ends.

    Arguments:
        sudoku (list): sudoku board.
        size (int): size of the sudoku board.
            Defaults is 9.
    """
    mistakes = 0
    message = ""
    x, y = 0, 0
    with terminal.cbreak():
        while True:

            if mistakes >= 5:
                print(terminal.home + terminal.clear)
                # print(terminal.orange)
                print(terminal.orange + """
8888888b.
888   Y88b
888    888
888   d88P 888d888 88888888  .d88b.   .d88b.  888d888  8888b.  88888b.   8888b.
8888888P"  888P"      d88P  d8P  Y8b d88P"88b 888P"       "88b 888 "88b     "88b
888        888       d88P   88888888 888  888 888     .d888888 888  888 .d888888
888        888      d88P    Y8b.     Y88b 888 888     888  888 888  888 888  888
888        888     88888888  "Y8888   "Y88888 888     "Y888888 888  888 "Y888888
                                          888
                                     Y8b d88P
                                      "Y88P"    """)
                break
            print(draw_board_with_info(sudoku, x, y, message, mistakes, size))
            message = ""
            key = terminal.inkey()

            if key == "q":
                break
            elif key == "w":
                x = max(0, x - 1)
            elif key == "s":
                x = min(size - 1, x + 1)
            elif key == "a":
                y = max(0, y - 1)
            elif key == "d":
                y = min(size - 1, y + 1)
            elif key == "r":
                print(terminal.home + terminal.clear)
                if solve_sudoku(sudoku, size):
                    print("Przykładowa kontynuacja twojego rozwiązania ")
                    print(draw_board(sudoku, 9, 9, size))
                else:
                    clear_not_locked_cells(sudoku, size)
                    solve_sudoku(sudoku, size)
                    print("Nie było rozwiązania dla liczb które zostały wpisane.")
                    print("Przykład poprawnego rozwiązania:")
                    print(draw_board(sudoku, 9, 9, size))
                break
            elif key == "p":
                message = ask_for_help(sudoku, x, y, size)
            elif key == "t":
                print(decision(sudoku, size))
                break
            elif key.isdigit() and key != "0":
                if int(key) <= size:
                    message = try_to_write_cell(sudoku, int(key), x, y, size)
                    if message == "":
                        sudoku[x][y].set_number(int(key))
                    elif message == "Nie można wstawić tu tej liczby":
                        if sudoku[x][y].number != int(key):
                            mistakes += 1
                        else:
                            message = ""
            elif key == " ":
                if sudoku[x][y].if_locked:
                    message = "Nie możesz usunąć tego pola"
                else:
                    sudoku[x][y].set_number(0)
