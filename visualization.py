# visualization.py

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import ArtistAnimation
import constants
from cell import TumorCell, ImmuneCell


def _clamp(value: float) -> float:
    """Clamp a value to the interval [0, 1]."""
    return min(max(value, 0.0), 1.0)


def _tumor_adaptation_score(cell: TumorCell) -> float:
    """Return normalized tumor adaptation strength."""
    division_score = 0.0
    if constants.MAX_TUMOR_DIVISION_BOOST > 0:
        division_score = (
            cell.memory["division_boost"] /
            constants.MAX_TUMOR_DIVISION_BOOST
        )

    resistance_score = 0.0
    if constants.MAX_TUMOR_DEATH_RESISTANCE > 0:
        resistance_score = (
            cell.memory["death_resistance"] /
            constants.MAX_TUMOR_DEATH_RESISTANCE
        )

    return _clamp(0.4 * division_score + 0.6 * resistance_score)


def _immune_learning_score(cell: ImmuneCell) -> float:
    """Return normalized immune learning strength."""
    if constants.MAX_IMMUNE_LEARNING > 0:
        return _clamp(cell.learning / constants.MAX_IMMUNE_LEARNING)

    return 0.0


def grid_to_rgb_array(
    grid: list[list[TumorCell | ImmuneCell | None]]
) -> np.ndarray:
    """Convert the simulation grid into an RGB image array."""
    size = len(grid)
    image = np.ones((size, size, 3))

    for x in range(size):
        for y in range(size):
            cell = grid[x][y]

            if isinstance(cell, TumorCell):
                score = _tumor_adaptation_score(cell)
                image[y, x] = [1.0, 0.75 - 0.55 * score, 0.75 - 0.55 * score]

            elif isinstance(cell, ImmuneCell):
                score = _immune_learning_score(cell)
                image[y, x] = [0.75 - 0.55 * score, 1.0, 0.75 - 0.55 * score]

    return image


def show_grid(
    grid: list[list[TumorCell | ImmuneCell | None]],
    title: str = "Tumor–Immune Simulation"
) -> None:
    """Display the current grid state as a colored image."""
    image = grid_to_rgb_array(grid)

    plt.figure(figsize=(7, 7))
    plt.imshow(image, origin="upper")
    plt.title(title)
    plt.xticks([])
    plt.yticks([])
    plt.show()


def save_animation(
    frames: list[np.ndarray], filename: str, interval: int = 300
) -> None:
    """Save collected RGB grid frames as an animated GIF."""
    if not frames:
        return

    fig, ax = plt.subplots(figsize=(7, 7))
    ax.set_title("Tumor–Immune Simulation")
    ax.set_xticks([])
    ax.set_yticks([])

    artists = []
    for frame in frames:
        image_artist = ax.imshow(frame, origin="upper", animated=True)
        artists.append([image_artist])

    animation = ArtistAnimation(
        fig,
        artists,
        interval=interval,
        blit=True
    )

    animation.save(filename, writer="pillow")
    plt.close(fig)
