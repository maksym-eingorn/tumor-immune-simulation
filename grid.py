# grid.py

import random
import constants
from cell import TumorCell, ImmuneCell


class Grid:
    def __init__(self) -> None:
        self.size = constants.GRID_SIZE
        self.grid: list[list[TumorCell | ImmuneCell | None]] = [
            [None for _ in range(self.size)] for _ in range(self.size)
        ]

    def seed_tumor(self) -> None:
        """Seed an initial circular tumor at the grid center."""
        center = self.size // 2
        radius = constants.INITIAL_TUMOR_RADIUS

        for x in range(center - radius, center + radius + 1):
            for y in range(center - radius, center + radius + 1):
                if (self.is_in_bounds(x, y) and
                        (x - center) ** 2 + (y - center) ** 2 <= radius ** 2):
                    self.grid[x][y] = TumorCell(x, y)

    def seed_immune_cells(self) -> None:
        """Randomly place initial immune cells in empty grid positions."""
        empty_positions = [
            (x, y) for x in range(self.size) for y in range(self.size)
            if self.grid[x][y] is None
        ]

        num_to_place = min(constants.INITIAL_IMMUNE_CELLS, len(empty_positions))

        for x, y in random.sample(empty_positions, num_to_place):
            self.grid[x][y] = ImmuneCell(x, y)

    def is_in_bounds(self, x: int, y: int) -> bool:
        """Return True if coordinates are inside the grid."""
        return 0 <= x < self.size and 0 <= y < self.size

    def get_neighbors(self, x: int, y: int) -> list[tuple[int, int]]:
        """Return valid neighboring coordinates around a grid position."""
        neighbors = []
        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:
                if dx == 0 and dy == 0:
                    continue  # skip self
                nx, ny = x + dx, y + dy
                if self.is_in_bounds(nx, ny):
                    neighbors.append((nx, ny))
        return neighbors

    def get_empty_neighbors(self, x: int, y: int) -> list[tuple[int, int]]:
        """Return empty neighboring coordinates around a grid position."""
        return [
            (nx, ny) for nx, ny in self.get_neighbors(x, y)
            if self.grid[nx][ny] is None
        ]

    def has_tumor_cells(self) -> bool:
        """Return True if at least one tumor cell is present on the grid."""
        return any(
            isinstance(cell, TumorCell)
            for column in self.grid
            for cell in column
        )

    def tumor_reached_border(self) -> bool:
        """Return True if any tumor cell occupies a border position."""
        for x in range(self.size):
            for y in range(self.size):
                if (
                        isinstance(self.grid[x][y], TumorCell) and
                        (x == 0 or x == self.size - 1 or
                         y == 0 or y == self.size - 1)
                ):
                    return True
        return False

    def step(self, treatment_death_boost: float = 0.0) -> dict[str, int]:
        """
        Update start-of-step tumor and immune cells for one timestep
        in randomized sequential order using live-grid interactions.
        """
        event_counts = {
            "tumor_divisions": 0,
            "tumor_deaths": 0,
            "tumor_deaths_during_treatment": 0,
            "immune_attacks": 0,
            "successful_attacks": 0,
            "failed_attacks": 0,
            "immune_clones": 0,
            "immune_moves": 0,
        }

        grid_snapshot = [row[:] for row in self.grid]

        positions = [(x, y) for x in range(self.size) for y in range(self.size)]
        random.shuffle(positions)

        for x, y in positions:
            cell = grid_snapshot[x][y]

            # Skip cells no longer occupying the original position this timestep
            if self.grid[x][y] is not cell:
                continue

            if isinstance(cell, TumorCell):
                if cell.attempt_die(treatment_death_boost):
                    self.grid[x][y] = None  # tumor cell dies
                    event_counts["tumor_deaths"] += 1

                    if treatment_death_boost > 0:
                        event_counts["tumor_deaths_during_treatment"] += 1
                elif cell.attempt_divide():
                    empty_neighbors = self.get_empty_neighbors(x, y)
                    if empty_neighbors:
                        nx, ny = random.choice(empty_neighbors)
                        new_tumor_cell = TumorCell(nx, ny)
                        # Inherit parent's adaptation
                        new_tumor_cell.memory["division_boost"] = (
                            cell.memory["division_boost"]
                        )
                        new_tumor_cell.memory["death_resistance"] = (
                            cell.memory["death_resistance"]
                        )
                        self.grid[nx][ny] = new_tumor_cell
                        event_counts["tumor_divisions"] += 1

            elif isinstance(cell, ImmuneCell):
                neighbors = self.get_neighbors(x, y)
                random.shuffle(neighbors)

                # Try to attack first
                attacked = False
                for nx, ny in neighbors:
                    neighbor_cell = self.grid[nx][ny]
                    if isinstance(neighbor_cell, TumorCell):
                        event_counts["immune_attacks"] += 1

                        if cell.attempt_attack():
                            self.grid[nx][ny] = None  # tumor cell killed
                            event_counts["successful_attacks"] += 1

                            # Immune cell learns
                            cell.learning = min(
                                cell.learning +
                                constants.IMMUNE_LEARNING_INCREMENT,
                                constants.MAX_IMMUNE_LEARNING
                            )

                            # Attempt to clone after successful attack
                            if cell.attempt_clone():
                                empty_neighbors = self.get_empty_neighbors(x, y)
                                if empty_neighbors:
                                    ex, ey = random.choice(empty_neighbors)
                                    clone = ImmuneCell(ex, ey)
                                    # Inherit parent's learning
                                    clone.learning = cell.learning
                                    self.grid[ex][ey] = clone
                                    event_counts["immune_clones"] += 1

                        else:  # failed attack
                            event_counts["failed_attacks"] += 1

                            # Tumor cell adapts
                            neighbor_cell.memory["division_boost"] = min(
                                neighbor_cell.memory["division_boost"] +
                                constants.TUMOR_DIVISION_BOOST_INCREMENT,
                                constants.MAX_TUMOR_DIVISION_BOOST
                            )
                            neighbor_cell.memory["death_resistance"] = min(
                                neighbor_cell.memory["death_resistance"] +
                                constants.TUMOR_DEATH_RESISTANCE_INCREMENT,
                                constants.MAX_TUMOR_DEATH_RESISTANCE
                            )

                            # Immune cell's learning decreases
                            cell.learning = max(
                                cell.learning -
                                constants.IMMUNE_LEARNING_DECREMENT, 0.0
                            )

                        attacked = True
                        break  # attack only once per step

                # If didn't attack, try to move
                if not attacked:
                    empty_neighbors = [
                        (nx, ny) for (nx, ny) in neighbors
                        if self.grid[nx][ny] is None
                    ]
                    if empty_neighbors:
                        nx, ny = random.choice(empty_neighbors)
                        self.grid[nx][ny] = cell  # move immune cell
                        self.grid[x][y] = None    # clear old spot
                        cell.x, cell.y = nx, ny   # update cell's position
                        event_counts["immune_moves"] += 1

        return event_counts
