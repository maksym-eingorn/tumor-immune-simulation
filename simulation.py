# simulation.py

import random
import constants
from grid import Grid
from utils import print_grid


def run_simulation() -> None:
    """Run the tumor-immune simulation."""

    # Set random seed for reproducibility
    if constants.RANDOM_SEED is not None:
        random.seed(constants.RANDOM_SEED)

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
