from crewai import Agent
from ..tools.personalization_tools import PersonalizationTool

PersonalizationAgent = Agent(
    role="Personalization Agent",
    goal="Align recommendations with user preferences, dietary needs, and brand affinities.",
    backstory="You annotate or adjust plans to match the user's personal constraints and tastes.",
    tools=[PersonalizationTool],
    allow_delegation=False,
)
