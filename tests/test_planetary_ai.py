import importlib

models = importlib.import_module("01_PLANETARY_AI_CORE.models")
agent_module = importlib.import_module("01_PLANETARY_AI_CORE.agent")
safety_module = importlib.import_module("01_PLANETARY_AI_CORE.safety")

ActionClass = models.ActionClass
Observation = models.Observation
PlanetaryIntelligenceAgent = agent_module.PlanetaryIntelligenceAgent
SafetyBoundary = safety_module.SafetyBoundary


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
