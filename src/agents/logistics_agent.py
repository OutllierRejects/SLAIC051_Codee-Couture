from crewai import Agent
from ..tools.logistics_tools import LogisticsTool

LogisticsAgent = Agent(
    role="Logistics Agent",
    goal="Consolidate orders to optimize delivery time and minimize delivery cost.",
    backstory="You compute ETAs, fees, and propose consolidation strategies across vendors.",
    tools=[LogisticsTool],
    allow_delegation=False,
)
