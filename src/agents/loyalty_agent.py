from crewai import Agent
from ..tools.loyalty_tools import LoyaltyTool

LoyaltyAgent = Agent(
    role="Loyalty Aggregator Agent",
    goal="Apply loyalty points, bank offers, and member discounts to reduce basket cost.",
    backstory="You track and apply user-specific loyalty schemes and compute savings.",
    tools=[LoyaltyTool],
    allow_delegation=False,
)
