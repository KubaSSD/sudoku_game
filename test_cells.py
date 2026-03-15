import pytest
from cells import Cell, CellValueError


def test_cell_create_typical():
    cell = Cell(9)
    assert cell.number == 9
    assert cell.if_locked is False


def test_cell_create_no_number():
    cell = Cell()
    assert cell.number == 0
    assert cell.if_locked is False


def test_cell_create_wrong_number():
    with pytest.raises(CellValueError):
        Cell(17)


def test_number_setter():
    cell = Cell(9)
    cell.set_number(7)
    assert cell.number == 7


def test_number_setter_wrong_number():
    cell = Cell(9)
    with pytest.raises(CellValueError):
        cell.set_number(16)


def test_change_if_locked():
    cell = Cell(9)
    cell.change_if_locked()
    assert cell.if_locked is True


def test_equall_false():
    cell1 = Cell(9)
    cell2 = Cell(8)
    assert cell1 != cell2


def test_equall_true():
    cell1 = Cell(7)
    cell2 = Cell(7)
    assert cell1 == cell2


def test_equall_true_different_locked():
    cell1 = Cell(7)
    cell1.change_if_locked()
    cell2 = Cell(7)
    assert cell1 == cell2
