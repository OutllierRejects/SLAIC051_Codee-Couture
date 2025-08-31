from crewai import Agent
from ..tools.execution_tools import ExecutionTool

ExecutionAgent = Agent(
    role="Execution Agent",
    goal="Place and track multi-vendor orders automatically via partner APIs.",
    backstory="You finalize checkout and return a single consolidated order reference.",
    tools=[ExecutionTool],
    allow_delegation=False,
)
