# treatment.py

import constants


def is_treatment_active(step: int) -> bool:
    """Return True if cytotoxic treatment is active at the given timestep."""
    if not constants.TREATMENT_ENABLED:
        return False

    if step < constants.TREATMENT_START_STEP:
        return False

    steps_since_start = step - constants.TREATMENT_START_STEP
    position_in_cycle = steps_since_start % constants.TREATMENT_INTERVAL

    return position_in_cycle < constants.TREATMENT_DURATION


def get_treatment_death_boost(step: int) -> float:
    """Return the additional tumor death probability from active treatment."""
    if is_treatment_active(step):
        return constants.TREATMENT_TUMOR_DEATH_BOOST

    return 0.0
