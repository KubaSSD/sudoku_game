from board_operations import (decision, mistakes_display,
                              draw_board, draw_board_with_info
                             )
from sudoku import lock_cells
from blessed import Terminal
from cells import Cell

terminal = Terminal()

test_mini_sudoku = [
    [Cell(1), Cell(2), Cell(3), Cell(4)],
    [Cell(1), Cell(2), Cell(3), Cell(4)],
    [Cell(1), Cell(2), Cell(3), Cell(4)],
    [Cell(1), Cell(2), Cell(3), Cell(4)],
]

test_filled_sudoku = [
    [Cell(1), Cell(2), Cell(3), Cell(4), Cell(5), Cell(6), Cell(7), Cell(8), Cell(9)],
    [Cell(1), Cell(2), Cell(3), Cell(4), Cell(5), Cell(6), Cell(7), Cell(8), Cell(9)],
    [Cell(1), Cell(2), Cell(3), Cell(4), Cell(5), Cell(6), Cell(7), Cell(8), Cell(9)],
    [Cell(1), Cell(2), Cell(3), Cell(4), Cell(5), Cell(6), Cell(7), Cell(8), Cell(9)],
    [Cell(1), Cell(2), Cell(3), Cell(4), Cell(5), Cell(6), Cell(7), Cell(8), Cell(9)],
    [Cell(1), Cell(2), Cell(3), Cell(4), Cell(5), Cell(6), Cell(7), Cell(8), Cell(9)],
    [Cell(1), Cell(2), Cell(3), Cell(4), Cell(5), Cell(6), Cell(7), Cell(8), Cell(9)],
    [Cell(1), Cell(2), Cell(3), Cell(4), Cell(5), Cell(6), Cell(7), Cell(8), Cell(9)],
    [Cell(1), Cell(2), Cell(3), Cell(4), Cell(5), Cell(6), Cell(7), Cell(8), Cell(9)],
    ]

test_sudoku_middle_box_not_filled = [
    [Cell(1), Cell(2), Cell(3), Cell(4), Cell(5), Cell(6), Cell(7), Cell(8), Cell(9)],
    [Cell(1), Cell(2), Cell(3), Cell(4), Cell(5), Cell(6), Cell(7), Cell(8), Cell(9)],
    [Cell(1), Cell(2), Cell(3), Cell(4), Cell(5), Cell(6), Cell(7), Cell(8), Cell(9)],
    [Cell(1), Cell(2), Cell(3), Cell(0), Cell(0), Cell(0), Cell(7), Cell(8), Cell(9)],
    [Cell(1), Cell(2), Cell(3), Cell(0), Cell(0), Cell(0), Cell(7), Cell(8), Cell(9)],
    [Cell(1), Cell(2), Cell(3), Cell(0), Cell(0), Cell(0), Cell(7), Cell(8), Cell(9)],
    [Cell(1), Cell(2), Cell(3), Cell(4), Cell(5), Cell(6), Cell(7), Cell(8), Cell(9)],
    [Cell(1), Cell(2), Cell(3), Cell(4), Cell(5), Cell(6), Cell(7), Cell(8), Cell(9)],
    [Cell(1), Cell(2), Cell(3), Cell(4), Cell(5), Cell(6), Cell(7), Cell(8), Cell(9)],
    ]


def test_decision_whole_sudoku_filled():
    sudoku = test_filled_sudoku
    result = decision(sudoku)
    expected_return = (terminal.bright_green + """888       888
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
    assert result == expected_return


def test_decision_not_full_filled_sudoku(monkeypatch):
    def return_board(a, b, c, d, e):
        return "'Board'"
    # We can change draw_board because it is tested in other
    # tests and here we only want to check this function
    monkeypatch.setattr("board_operations.draw_board", return_board)
    sudoku = test_sudoku_middle_box_not_filled
    result = decision(sudoku)

    assert result == "Nie udało ci się wypełnić całego sudoku\n'Board'"


def test_mistakes_display_0_mistakes():
    result = mistakes_display(0)
    begining = "Po osiągnięciu 5 błędów koniec gry, błędy "
    assert result == begining + terminal.green + "0/5" + terminal.normal


def test_mistakes_display_1_mistakes():
    result = mistakes_display(1)
    begining = "Po osiągnięciu 5 błędów koniec gry, błędy "
    assert result == begining + terminal.green + "1/5" + terminal.normal


def test_mistakes_display_2_mistakes():
    result = mistakes_display(2)
    begining = "Po osiągnięciu 5 błędów koniec gry, błędy "
    assert result == begining + terminal.orange + "2/5" + terminal.normal


def test_mistakes_display_3_mistakes():
    result = mistakes_display(3)
    begining = "Po osiągnięciu 5 błędów koniec gry, błędy "
    assert result == begining + terminal.orange + "3/5" + terminal.normal


def test_mistakes_display_4_mistakes():
    result = mistakes_display(4)
    begining = "Po osiągnięciu 5 błędów koniec gry, błędy "
    assert result == begining + terminal.red + "4/5" + terminal.normal


def test_draw_board_filled_board_not_locked():
    sudoku = test_filled_sudoku
    result = draw_board(sudoku, 9, 9)

    def cell(value):
        if value == 0:
            return terminal.on_red + "   " + terminal.normal
        else:
            return terminal.bright_green + f" {value} " + terminal.normal

    expected_return = (f"""┌─────────┬─────────┬─────────┐
│{cell(1)}{cell(2)}{cell(3)}│{cell(4)}{cell(5)}{cell(6)}│{cell(7)}{cell(8)}{cell(9)}│
│{cell(1)}{cell(2)}{cell(3)}│{cell(4)}{cell(5)}{cell(6)}│{cell(7)}{cell(8)}{cell(9)}│
│{cell(1)}{cell(2)}{cell(3)}│{cell(4)}{cell(5)}{cell(6)}│{cell(7)}{cell(8)}{cell(9)}│
├─────────┼─────────┼─────────┤
│{cell(1)}{cell(2)}{cell(3)}│{cell(4)}{cell(5)}{cell(6)}│{cell(7)}{cell(8)}{cell(9)}│
│{cell(1)}{cell(2)}{cell(3)}│{cell(4)}{cell(5)}{cell(6)}│{cell(7)}{cell(8)}{cell(9)}│
│{cell(1)}{cell(2)}{cell(3)}│{cell(4)}{cell(5)}{cell(6)}│{cell(7)}{cell(8)}{cell(9)}│
├─────────┼─────────┼─────────┤
│{cell(1)}{cell(2)}{cell(3)}│{cell(4)}{cell(5)}{cell(6)}│{cell(7)}{cell(8)}{cell(9)}│
│{cell(1)}{cell(2)}{cell(3)}│{cell(4)}{cell(5)}{cell(6)}│{cell(7)}{cell(8)}{cell(9)}│
│{cell(1)}{cell(2)}{cell(3)}│{cell(4)}{cell(5)}{cell(6)}│{cell(7)}{cell(8)}{cell(9)}│
└─────────┴─────────┴─────────┘\n""")

    assert result == expected_return


def test_draw_board_filled_board_locked():
    sudoku = test_filled_sudoku
    lock_cells(sudoku)
    result = draw_board(sudoku, 9, 9)

    def cell(value):
        if value == 0:
            return terminal.on_red + "   " + terminal.normal
        else:
            return terminal.bright_blue + f" {value} " + terminal.normal

    expected_return = (f"""┌─────────┬─────────┬─────────┐
│{cell(1)}{cell(2)}{cell(3)}│{cell(4)}{cell(5)}{cell(6)}│{cell(7)}{cell(8)}{cell(9)}│
│{cell(1)}{cell(2)}{cell(3)}│{cell(4)}{cell(5)}{cell(6)}│{cell(7)}{cell(8)}{cell(9)}│
│{cell(1)}{cell(2)}{cell(3)}│{cell(4)}{cell(5)}{cell(6)}│{cell(7)}{cell(8)}{cell(9)}│
├─────────┼─────────┼─────────┤
│{cell(1)}{cell(2)}{cell(3)}│{cell(4)}{cell(5)}{cell(6)}│{cell(7)}{cell(8)}{cell(9)}│
│{cell(1)}{cell(2)}{cell(3)}│{cell(4)}{cell(5)}{cell(6)}│{cell(7)}{cell(8)}{cell(9)}│
│{cell(1)}{cell(2)}{cell(3)}│{cell(4)}{cell(5)}{cell(6)}│{cell(7)}{cell(8)}{cell(9)}│
├─────────┼─────────┼─────────┤
│{cell(1)}{cell(2)}{cell(3)}│{cell(4)}{cell(5)}{cell(6)}│{cell(7)}{cell(8)}{cell(9)}│
│{cell(1)}{cell(2)}{cell(3)}│{cell(4)}{cell(5)}{cell(6)}│{cell(7)}{cell(8)}{cell(9)}│
│{cell(1)}{cell(2)}{cell(3)}│{cell(4)}{cell(5)}{cell(6)}│{cell(7)}{cell(8)}{cell(9)}│
└─────────┴─────────┴─────────┘\n""")

    assert result == expected_return


def test_draw_board_middle_box_empty():
    sudoku = test_sudoku_middle_box_not_filled
    lock_cells(sudoku)
    result = draw_board(sudoku, 9, 9, failed_finish=True)

    def cell(value):
        if value == 0:
            return terminal.on_red + "   " + terminal.normal
        else:
            return terminal.bright_green + f" {value} " + terminal.normal

    expected_return = (f"""┌─────────┬─────────┬─────────┐
│{cell(1)}{cell(2)}{cell(3)}│{cell(4)}{cell(5)}{cell(6)}│{cell(7)}{cell(8)}{cell(9)}│
│{cell(1)}{cell(2)}{cell(3)}│{cell(4)}{cell(5)}{cell(6)}│{cell(7)}{cell(8)}{cell(9)}│
│{cell(1)}{cell(2)}{cell(3)}│{cell(4)}{cell(5)}{cell(6)}│{cell(7)}{cell(8)}{cell(9)}│
├─────────┼─────────┼─────────┤
│{cell(1)}{cell(2)}{cell(3)}│{cell(0)}{cell(0)}{cell(0)}│{cell(7)}{cell(8)}{cell(9)}│
│{cell(1)}{cell(2)}{cell(3)}│{cell(0)}{cell(0)}{cell(0)}│{cell(7)}{cell(8)}{cell(9)}│
│{cell(1)}{cell(2)}{cell(3)}│{cell(0)}{cell(0)}{cell(0)}│{cell(7)}{cell(8)}{cell(9)}│
├─────────┼─────────┼─────────┤
│{cell(1)}{cell(2)}{cell(3)}│{cell(4)}{cell(5)}{cell(6)}│{cell(7)}{cell(8)}{cell(9)}│
│{cell(1)}{cell(2)}{cell(3)}│{cell(4)}{cell(5)}{cell(6)}│{cell(7)}{cell(8)}{cell(9)}│
│{cell(1)}{cell(2)}{cell(3)}│{cell(4)}{cell(5)}{cell(6)}│{cell(7)}{cell(8)}{cell(9)}│
└─────────┴─────────┴─────────┘\n""")

    assert result == expected_return


def test_draw_board_mini_sudoku_filled():
    sudoku = test_mini_sudoku
    size = 4
    lock_cells(sudoku, size)
    result = draw_board(sudoku, 4, 4, size)

    def cell(value):
        if value == 0:
            return terminal.bright_green + "   " + terminal.normal
        else:
            return terminal.bright_blue + f" {value} " + terminal.normal

    expected_return = (f"""┌──────┬──────┐
│{cell(1)}{cell(2)}│{cell(3)}{cell(4)}│
│{cell(1)}{cell(2)}│{cell(3)}{cell(4)}│
├──────┼──────┤
│{cell(1)}{cell(2)}│{cell(3)}{cell(4)}│
│{cell(1)}{cell(2)}│{cell(3)}{cell(4)}│
└──────┴──────┘\n""")

    assert result == expected_return


def test_draw_board_with_info(monkeypatch):
    def return_board(a, b, c, d):
        return "'Board'"

    def return_mistakes(a):
        return "'mistakes_info'"
    # We can change draw_board and mistakes display because functions are
    # tested in other tests and here we only want to check this function
    monkeypatch.setattr("board_operations.draw_board", return_board)
    monkeypatch.setattr("board_operations.mistakes_display", return_mistakes)
    sudoku = test_filled_sudoku
    result = draw_board_with_info(sudoku, 9, 9, "'message'", 0)

    clear = terminal.home + terminal.clear
    moves = " Użyj WASD do poruszania się, 1-9 do wpisywania, "
    action = "P - pomoc, R - rozwiąż plansze, T - zakończ rozwiązywanie, Q - wyjście"
    expected_return = (clear + moves + action + "\n\n" +
                       "'mistakes_info'\n'message'\n'Board'\n"
                       )

    assert result == expected_return
