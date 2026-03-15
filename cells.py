class CellValueError(ValueError):
    pass


class Cell:
    """Class that repesents a single cells in sudoku board with number.

    Attributes:
        _number (int): The value of single cell, must be between 0 and 9.
        _if_locked (bool): tells if cell is locked."""

    def __init__(self, number=0):
        """Creates cell with a given number.

        Arguments:
            number (int): main value of each single cell. Must be between 0 and 9.
                Defaults to 0.

        Raises:
            CellValueError: If number is not integer between 0 and 9 inclusive.
        """
        if number not in {0, 1, 2, 3, 4, 5, 6, 7, 8, 9}:
            raise CellValueError("Invalid number")
        self._number = number
        self._if_locked = False

    @property
    def number(self):
        return self._number

    @property
    def if_locked(self):
        return self._if_locked

    def set_number(self, new_number):
        """Sets _number attribute as new_number argument.

        Arguments:
            new_number (int): main value of each single cell. Must be between 0 and 9.

        Raises:
            CellValueError: If new_number is not integer between 0 and 9 inclusive.
        """
        if new_number not in {0, 1, 2, 3, 4, 5, 6, 7, 8, 9}:
            raise CellValueError("Invalid number")
        else:
            self._number = new_number

    def change_if_locked(self):
        """Lock cell by changing _if_locked cell's attribute to True."""
        self._if_locked = True

    def __eq__(self, other_cell):
        """Check if two cells are equall by comparing their _number attribute.

        Arguments:
            other_cell (Cell): cell to compare.

        Returns:
            bool: True if cells' numbers are the same, False otherwise.
        """
        if isinstance(other_cell, Cell):
            return self.number == other_cell.number
        return False

    def __str__(self):
        """Returns string representation of cell (it's number).

        Returns:
            str: The number of cell as string.
        """
        return str(self.number)

    def __repr__(self):
        """Returns representation of cell.

        Returns:
            str: The number of cell as string.
        """
        return str(self._number)
