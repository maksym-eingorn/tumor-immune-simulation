# stats.py

import csv
from dataclasses import dataclass, field
from cell import TumorCell, ImmuneCell


def create_event_counts() -> dict[str, int]:
    """Create a dictionary of simulation event counters."""
    return {
        "tumor_divisions": 0,
        "tumor_deaths": 0,
        "tumor_deaths_during_treatment": 0,
        "immune_attacks": 0,
        "successful_attacks": 0,
        "failed_attacks": 0,
        "immune_clones": 0,
        "immune_moves": 0,
        "treatment_active_steps": 0,
    }


@dataclass
class SimulationStats:
    """Track time-series values and event counts, summarize a simulation run."""
    time_series: list[dict[str, int | float | bool]] = field(
        default_factory=list
    )
    event_totals: dict[str, int] = field(default_factory=create_event_counts)
    stop_reason: str = "max_steps_reached"
    final_step: int = 0

    def record_step(
            self,
            step: int,
            grid: list[list[TumorCell | ImmuneCell | None]],
            treatment_active: bool
    ) -> None:
        """Record cell counts and mean adaptive traits at one timestep."""
        tumor_count = 0
        immune_count = 0

        total_division_boost = 0.0
        total_death_resistance = 0.0
        total_immune_learning = 0.0

        for column in grid:
            for cell in column:
                if isinstance(cell, TumorCell):
                    tumor_count += 1
                    total_division_boost += cell.memory["division_boost"]
                    total_death_resistance += cell.memory["death_resistance"]
                elif isinstance(cell, ImmuneCell):
                    immune_count += 1
                    total_immune_learning += cell.learning

        mean_division_boost = (
            total_division_boost / tumor_count if tumor_count > 0 else 0.0
        )
        mean_death_resistance = (
            total_death_resistance / tumor_count if tumor_count > 0 else 0.0
        )
        mean_immune_learning = (
            total_immune_learning / immune_count if immune_count > 0 else 0.0
        )

        self.time_series.append({
            "step": step,
            "tumor_cells": tumor_count,
            "immune_cells": immune_count,
            "mean_tumor_division_boost": mean_division_boost,
            "mean_tumor_death_resistance": mean_death_resistance,
            "mean_immune_learning": mean_immune_learning,
            "treatment_active": treatment_active,
        })

        self.final_step = step

    def update_events(self, event_counts: dict[str, int]) -> None:
        """Add event counts from one timestep to cumulative totals."""
        for event_name, count in event_counts.items():
            if event_name not in self.event_totals:
                self.event_totals[event_name] = 0
            self.event_totals[event_name] += count

    def set_stop_reason(self, stop_reason: str) -> None:
        """Store the reason why the simulation ended."""
        self.stop_reason = stop_reason

    def final_summary(self) -> dict[str, int | float | bool | str]:
        """Return a compact summary of the simulation run."""
        if self.time_series:
            final_record = self.time_series[-1]
        else:
            final_record = {
                "step": 0,
                "tumor_cells": 0,
                "immune_cells": 0,
                "mean_tumor_division_boost": 0.0,
                "mean_tumor_death_resistance": 0.0,
                "mean_immune_learning": 0.0,
                "treatment_active": False
            }

        return {
            "final_step": self.final_step,
            "stop_reason": self.stop_reason,
            "final_tumor_cells": final_record["tumor_cells"],
            "final_immune_cells": final_record["immune_cells"],
            "final_mean_tumor_division_boost": final_record[
                "mean_tumor_division_boost"
            ],
            "final_mean_tumor_death_resistance": final_record[
                "mean_tumor_death_resistance"
            ],
            "final_mean_immune_learning": final_record["mean_immune_learning"],
            **self.event_totals,
        }

    def export_time_series_csv(self, filename: str) -> None:
        """Export timestep-by-timestep simulation statistics to a CSV file."""
        if not self.time_series:
            return

        fieldnames = list(self.time_series[0].keys())

        with open(filename, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(self.time_series)

    def export_summary_csv(self, filename: str) -> None:
        """Export the final summary of the simulation to a CSV file."""
        summary = self.final_summary()
        fieldnames = list(summary.keys())

        with open(filename, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerow(summary)

    def print_summary(self) -> None:
        """Print a compact summary of the simulation run."""
        summary = self.final_summary()

        print("Simulation summary")
        print("------------------")
        for key, value in summary.items():
            print(f"{key}: {value}")
        print()
