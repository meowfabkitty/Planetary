"""OpenAI Agents SDK integration boundary for Planetary Intelligence.

This adapter keeps provider-specific agent orchestration behind the Planetary
Intelligence safety boundary. The agent is advisory-only by default.
"""

from dataclasses import dataclass

from .agent import PlanetaryIntelligenceAgent
from .models import Observation, Recommendation


@dataclass(frozen=True)
class AgentsSDKConfig:
    model: str = "gpt-5.6"
    advisory_only: bool = True


class PlanetaryAgentsRuntime:
    """Provider adapter; consequential execution remains outside the model."""

    def __init__(self, config: AgentsSDKConfig | None = None) -> None:
        self.config = config or AgentsSDKConfig()
        self.core = PlanetaryIntelligenceAgent()

    def analyze(self, observations: list[Observation]) -> Recommendation:
        return self.core.run(observations)

    def execution_allowed(self) -> bool:
        return not self.config.advisory_only
