# cell.py

import random
import constants


class TumorCell:
    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y
        self.memory: dict[str, float] = {
            "division_boost": 0.0,
            "death_resistance": 0.0
        }  # start with no adaptation

    def attempt_divide(self) -> bool:
        """Return True if the cell attempts division this step."""
        adjusted_prob = constants.TUMOR_DIVISION_PROBABILITY * (
            1 + self.memory["division_boost"]
        )
        adjusted_prob = min(max(adjusted_prob, 0.0), 1.0)
        return random.random() < adjusted_prob

    def attempt_die(self, treatment_death_boost: float = 0.0) -> bool:
        """Return True if the cell dies this step."""
        adjusted_prob = (
            (constants.TUMOR_DEATH_PROBABILITY + treatment_death_boost) *
            (1 - self.memory["death_resistance"])
        )
        adjusted_prob = min(max(adjusted_prob, 0.0), 1.0)
        return random.random() < adjusted_prob


class ImmuneCell:
    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y
        self.learning: float = 0.0  # start naïve

    def attempt_attack(self) -> bool:
        """Return True if the immune cell kills a tumor cell."""
        adjusted_prob = constants.IMMUNE_ATTACK_PROBABILITY * (
            1 + self.learning
        )
        adjusted_prob = min(max(adjusted_prob, 0.0), 1.0)
        return random.random() < adjusted_prob

    @staticmethod
    def attempt_clone() -> bool:
        """Return True if the immune cell clones itself after tumor killing."""
        return random.random() < constants.IMMUNE_CLONE_PROBABILITY
