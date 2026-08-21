from 01_PLANETARY_AI_CORE.models import ActionClass, Observation
from 01_PLANETARY_AI_CORE.agent import PlanetaryIntelligenceAgent
from 01_PLANETARY_AI_CORE.safety import SafetyBoundary


def test_agent_produces_advisory_recommendation():
    agent = PlanetaryIntelligenceAgent()
    recommendation = agent.run([
        Observation(source="mars-sim", metric="water_reserve_percent", value=82.0, unit="percent")
    ])

    assert recommendation.action_class is ActionClass.INFORMATIONAL
    assert recommendation.requires_human_approval is True


def test_execution_requires_human_approval():
    agent = PlanetaryIntelligenceAgent()
    recommendation = agent.run([])

    try:
        SafetyBoundary.authorize_execution(recommendation, human_approved=False)
    except PermissionError:
        pass
    else:
        raise AssertionError("Execution must require human approval")
