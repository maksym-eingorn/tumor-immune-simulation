# utils.py

from cell import TumorCell, ImmuneCell


def print_grid(grid: list[list[TumorCell | ImmuneCell | None]]) -> None:
    """Print the current state of the grid."""
    for y in range(len(grid[0])):
        row = ""
        for x in range(len(grid)):
            cell = grid[x][y]

            if cell is None:
                row += ". "
            elif isinstance(cell, TumorCell):
                row += "T "
            elif isinstance(cell, ImmuneCell):
                row += "I "
            else:
                row += "? "  # unknown object (should not happen)

        print(row)

    print()
