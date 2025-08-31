from crewai import Agent

CoordinatorAgent = Agent(
    role="Coordinator",
    goal="Orchestrate all agents to produce a transparent, privacy-respecting shopping plan.",
    backstory="You coordinate agents and compose a final explanation with cost, logistics, and savings.",
    allow_delegation=True,
)
