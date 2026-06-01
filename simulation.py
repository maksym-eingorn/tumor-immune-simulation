# simulation.py

import random
import constants
from treatment import get_treatment_death_boost, is_treatment_active
from validation import validate_constants
from grid import Grid
from stats import SimulationStats
from utils import print_grid
from visualization import grid_to_rgb_array, show_grid, save_animation


def run_simulation() -> None:
    """Run the tumor-immune simulation."""
    validate_constants()

    # Set random seed for reproducibility
    if constants.RANDOM_SEED is not None:
        random.seed(constants.RANDOM_SEED)

    # Initialize the grid
    grid = Grid()

    # Seed initial cells
    grid.seed_tumor()
    grid.seed_immune_cells()

    animation_frames = []
    step = 0
    stats = SimulationStats()

    # Run the simulation over time
    for step in range(constants.STEPS + 1):
        if step % constants.PRINT_INTERVAL == 0:
            print(f"Step {step}")
            print_grid(grid.grid)

        if (constants.SAVE_ANIMATION and
                step % constants.ANIMATION_INTERVAL == 0):
            animation_frames.append(grid_to_rgb_array(grid.grid))

        treatment_active = is_treatment_active(step)
        stats.record_step(step, grid.grid, treatment_active)

        if not grid.has_tumor_cells():
            print(f"Tumor eradicated at step {step}.")
            stats.set_stop_reason("tumor_eradicated")
            break

        if grid.tumor_reached_border():
            print(f"Tumor reached the grid border at step {step}.")
            stats.set_stop_reason("tumor_reached_border")
            break

        if step < constants.STEPS:
            treatment_death_boost = get_treatment_death_boost(step)

            if treatment_active:
                print(f"Treatment is active at step {step}.")
                print()

            event_counts = grid.step(treatment_death_boost)

            if treatment_active:
                event_counts["treatment_active_steps"] = 1

            stats.update_events(event_counts)

    stats.print_summary()

    if constants.SAVE_CSV:
        stats.export_time_series_csv(constants.TIME_SERIES_CSV_FILENAME)
        stats.export_summary_csv(constants.SUMMARY_CSV_FILENAME)

    if constants.SAVE_ANIMATION:
        save_animation(animation_frames, constants.ANIMATION_FILENAME)

    if constants.ENABLE_VISUALIZATION:
        show_grid(grid.grid, title=f"Final grid state after step {step}")
