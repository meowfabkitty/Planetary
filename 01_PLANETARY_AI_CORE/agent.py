"""Safe, advisory control loop for Planetary Intelligence."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from .models import ActionClass, Observation, Recommendation


@dataclass
class PlanetaryIntelligenceAgent:
    """Reference advisory agent.

    The agent may observe, model, explain, and recommend. It does not execute
    consequential physical actions. Execution belongs behind a separate
    authorization and human-approval boundary.
    """

    name: str = "planetary-intelligence-agent"

    def observe(self, observations: Iterable[Observation]) -> list[Observation]:
        return list(observations)

    def model(self, observations: Iterable[Observation]) -> dict[str, float]:
        """Produce a deterministic baseline model for simulation-first work."""
        result: dict[str, float] = {}
        for observation in observations:
            result[observation.metric] = observation.value
        return result

    def explain(self, model: dict[str, float]) -> str:
        if not model:
            return "No observations are available for analysis."
        return "Observed state: " + ", ".join(
            f"{metric}={value}" for metric, value in sorted(model.items())
        )

    def recommend(self, model: dict[str, float]) -> Recommendation:
        return Recommendation(
            summary="Review the observed state and determine an authorized response.",
            rationale=self.explain(model),
            confidence=0.5 if model else 0.0,
            action_class=ActionClass.INFORMATIONAL,
            alternatives=("Collect more observations", "Run a simulation", "Escalate to local authority"),
            requires_human_approval=True,
        )

    def run(self, observations: Iterable[Observation]) -> Recommendation:
        observed = self.observe(observations)
        model = self.model(observed)
        return self.recommend(model)
