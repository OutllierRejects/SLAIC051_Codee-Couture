from crewai import Agent
from ..tools.optimization_tools import BasketOptimizationTool

BudgetOptimizationAgent = Agent(
    role="Budget Optimization Agent",
    goal="Allocate purchases across vendors to minimize total cost while respecting constraints.",
    backstory="You create a cost-efficient basket plan under user budget and inventory availability.",
    tools=[BasketOptimizationTool],
    allow_delegation=False,
)
