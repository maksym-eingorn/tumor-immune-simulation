# validation.py

import constants


def _ensure_integer(
    name: str, value: object, minimum: int | None = None
) -> None:
    """Validate that a constant is an integer, optionally with a minimum."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(
            f"{name} must be an integer, got {type(value).__name__}."
        )
    if minimum is not None and value < minimum:
        raise ValueError(f"{name} must be >= {minimum}, got {value}.")


def _ensure_boolean(name: str, value: object) -> None:
    """Validate that a constant is a Boolean value."""
    if not isinstance(value, bool):
        raise ValueError(
            f"{name} must be a Boolean value, got {type(value).__name__}."
        )


def _ensure_number(
    name: str, value: object, minimum: float | None = None
) -> None:
    """Validate that a constant is a real number, optionally with a minimum."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(
            f"{name} must be a number, got {type(value).__name__}."
        )
    if minimum is not None and value < minimum:
        raise ValueError(f"{name} must be >= {minimum}, got {value}.")


def _ensure_nonempty_string(name: str, value: object) -> None:
    """Validate that a constant is a nonempty string."""
    if not isinstance(value, str) or not value:
        raise ValueError(
            f"{name} must be a nonempty string, got {type(value).__name__}."
        )


def _ensure_probability(name: str, value: object) -> None:
    """Validate that a constant is a probability in the interval [0, 1]."""
    _ensure_number(name, value)
    if not 0.0 <= float(value) <= 1.0:
        raise ValueError(f"{name} must be between 0 and 1, got {value}.")


def validate_constants() -> None:
    """Validate user-defined simulation constants before the run starts."""

    # --- Simulation control ---

    _ensure_integer("STEPS", constants.STEPS, minimum=0)
    _ensure_integer("PRINT_INTERVAL", constants.PRINT_INTERVAL, minimum=1)

    if constants.RANDOM_SEED is not None:
        _ensure_integer("RANDOM_SEED", constants.RANDOM_SEED, minimum=0)

    # --- Visualization ---

    _ensure_boolean(
        "ENABLE_VISUALIZATION", constants.ENABLE_VISUALIZATION
    )
    _ensure_boolean("SAVE_ANIMATION", constants.SAVE_ANIMATION)
    _ensure_integer(
        "ANIMATION_INTERVAL", constants.ANIMATION_INTERVAL, minimum=1
    )
    _ensure_nonempty_string(
        "ANIMATION_FILENAME", constants.ANIMATION_FILENAME
    )
    if not constants.ANIMATION_FILENAME.lower().endswith(".gif"):
        raise ValueError(
            f"ANIMATION_FILENAME must end with .gif, "
            f"got {constants.ANIMATION_FILENAME!r}."
        )

    # --- Data export ---

    _ensure_boolean("SAVE_CSV", constants.SAVE_CSV)
    _ensure_nonempty_string(
        "TIME_SERIES_CSV_FILENAME", constants.TIME_SERIES_CSV_FILENAME
    )
    if not constants.TIME_SERIES_CSV_FILENAME.lower().endswith(".csv"):
        raise ValueError(
            f"TIME_SERIES_CSV_FILENAME must end with .csv, "
            f"got {constants.TIME_SERIES_CSV_FILENAME!r}."
        )

    _ensure_nonempty_string(
        "SUMMARY_CSV_FILENAME", constants.SUMMARY_CSV_FILENAME
    )
    if not constants.SUMMARY_CSV_FILENAME.lower().endswith(".csv"):
        raise ValueError(
            f"SUMMARY_CSV_FILENAME must end with .csv, "
            f"got {constants.SUMMARY_CSV_FILENAME!r}."
        )

    # --- Treatment protocol ---

    _ensure_boolean("TREATMENT_ENABLED", constants.TREATMENT_ENABLED)
    _ensure_integer(
        "TREATMENT_START_STEP", constants.TREATMENT_START_STEP, minimum=0
    )
    _ensure_integer(
        "TREATMENT_INTERVAL", constants.TREATMENT_INTERVAL, minimum=1
    )
    _ensure_integer(
        "TREATMENT_DURATION", constants.TREATMENT_DURATION, minimum=1
    )
    _ensure_probability(
        "TREATMENT_TUMOR_DEATH_BOOST",
        constants.TREATMENT_TUMOR_DEATH_BOOST
    )

    if constants.TREATMENT_DURATION > constants.TREATMENT_INTERVAL:
        raise ValueError(
            "TREATMENT_DURATION must be <= TREATMENT_INTERVAL so that "
            "treatment pulses do not overlap."
        )

    if constants.TREATMENT_START_STEP > constants.STEPS:
        raise ValueError(
            "TREATMENT_START_STEP must be <= STEPS so that treatment can occur "
            "during the simulation."
        )

    # --- Grid geometry ---

    _ensure_integer("GRID_SIZE", constants.GRID_SIZE, minimum=3)

    # --- Initial seeding ---

    _ensure_integer(
        "INITIAL_TUMOR_RADIUS", constants.INITIAL_TUMOR_RADIUS, minimum=0
    )
    _ensure_integer(
        "INITIAL_IMMUNE_CELLS", constants.INITIAL_IMMUNE_CELLS, minimum=0
    )

    center = constants.GRID_SIZE // 2
    max_radius_not_touching_border = min(
        center,
        constants.GRID_SIZE - 1 - center
    ) - 1

    if constants.INITIAL_TUMOR_RADIUS > max_radius_not_touching_border:
        raise ValueError(
            "INITIAL_TUMOR_RADIUS is too large for the current setup "
            f"with a centered tumor. For GRID_SIZE={constants.GRID_SIZE}, "
            f"the maximum allowed radius is {max_radius_not_touching_border}. "
            "Choose a smaller value for INITIAL_TUMOR_RADIUS so that "
            "the initial tumor does not touch the grid border."
        )

    # --- Tumor baseline behavior ---

    _ensure_probability(
        "TUMOR_DIVISION_PROBABILITY", constants.TUMOR_DIVISION_PROBABILITY
    )
    _ensure_probability(
        "TUMOR_DEATH_PROBABILITY", constants.TUMOR_DEATH_PROBABILITY
    )

    # --- Tumor adaptation after surviving an immune attack ---

    _ensure_number(
        "TUMOR_DIVISION_BOOST_INCREMENT",
        constants.TUMOR_DIVISION_BOOST_INCREMENT,
        minimum=0.0
    )
    _ensure_number(
        "MAX_TUMOR_DIVISION_BOOST",
        constants.MAX_TUMOR_DIVISION_BOOST,
        minimum=0.0
    )
    _ensure_number(
        "TUMOR_DEATH_RESISTANCE_INCREMENT",
        constants.TUMOR_DEATH_RESISTANCE_INCREMENT,
        minimum=0.0
    )
    _ensure_probability(
        "MAX_TUMOR_DEATH_RESISTANCE",
        constants.MAX_TUMOR_DEATH_RESISTANCE
    )

    # --- Immune baseline behavior ---

    _ensure_probability(
        "IMMUNE_ATTACK_PROBABILITY", constants.IMMUNE_ATTACK_PROBABILITY
    )
    _ensure_probability(
        "IMMUNE_CLONE_PROBABILITY", constants.IMMUNE_CLONE_PROBABILITY
    )

    # --- Immune learning ---

    _ensure_number(
        "IMMUNE_LEARNING_INCREMENT",
        constants.IMMUNE_LEARNING_INCREMENT,
        minimum=0.0
    )
    _ensure_number(
        "MAX_IMMUNE_LEARNING",
        constants.MAX_IMMUNE_LEARNING,
        minimum=0.0
    )
    _ensure_number(
        "IMMUNE_LEARNING_DECREMENT",
        constants.IMMUNE_LEARNING_DECREMENT,
        minimum=0.0
    )
