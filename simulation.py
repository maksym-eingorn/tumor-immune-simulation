# simulation.py

from grid import Grid
from utils import print_grid
import constants


def run_simulation() -> None:
    """Run the tumor-immune simulation."""

    # Initialize the grid
    grid = Grid()

    # Seed initial cells
    grid.seed_tumor()
    grid.seed_immune_cells()

    # Run the simulation over time
    for step in range(constants.STEPS + 1):
        if step % constants.PRINT_INTERVAL == 0:
            print(f"Step {step}")
            print_grid(grid.grid)

        if step < constants.STEPS:
            grid.step()
