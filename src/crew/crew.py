from crewai import Crew, Process, Task
from typing import Dict, Any

from ..agents.coordinator import CoordinatorAgent
from ..agents.data_acquisition_agent import DataAcquisitionAgent
from ..agents.budget_optimization_agent import BudgetOptimizationAgent
from ..agents.personalization_agent import PersonalizationAgent
from ..agents.logistics_agent import LogisticsAgent
from ..agents.loyalty_agent import LoyaltyAgent
from ..agents.execution_agent import ExecutionAgent

from ..tools.data_tools import DataMarketContextTool, VendorOfferSearchTool
from ..tools.optimization_tools import BasketOptimizationTool
from ..tools.personalization_tools import PersonalizationTool
from ..tools.logistics_tools import LogisticsTool
from ..tools.loyalty_tools import LoyaltyTool
from ..tools.execution_tools import ExecutionTool

def build_crew() -> Crew:
    t1 = Task(
        description=(
            "Collect market context and vendor offers for the provided item list. "
            "Return a JSON with keys: market_context, offers."
        ),
        expected_output="JSON with market_context and offers",
        agent=DataAcquisitionAgent,
        tools=[DataMarketContextTool, VendorOfferSearchTool],
    )

    t2 = Task(
        description=(
            "Given items, offers, and budget, compute an optimized basket allocation across vendors."
        ),
        expected_output="JSON plan with lines, total, remaining_budget",
        agent=BudgetOptimizationAgent,
        tools=[BasketOptimizationTool],
    )

    t3 = Task(
        description="Apply personalization (brands/dietary) to the plan.",
        expected_output="Personalized plan JSON",
        agent=PersonalizationAgent,
        tools=[PersonalizationTool],
    )

    t4 = Task(
        description="Compute logistics (ETAs/fees) and consolidation details.",
        expected_output="Plan JSON with logistics",
        agent=LogisticsAgent,
        tools=[LogisticsTool],
    )

    t5 = Task(
        description="Apply loyalty/bank offers to plan lines and recompute totals.",
        expected_output="Plan JSON with loyalty savings",
        agent=LoyaltyAgent,
        tools=[LoyaltyTool],
    )

    t6 = Task(
        description="Place orders based on the final plan and return order_reference and status.",
        expected_output="Order placement response JSON",
        agent=ExecutionAgent,
        tools=[ExecutionTool],
    )

    crew = Crew(
        agents=[
            CoordinatorAgent,
            DataAcquisitionAgent,
            BudgetOptimizationAgent,
            PersonalizationAgent,
            LogisticsAgent,
            LoyaltyAgent,
            ExecutionAgent,
        ],
        tasks=[t1, t2, t3, t4, t5],
        process=Process.sequential,
        verbose=False,
    )
    crew.execution_task = t6
    return crew


async def run_planning(payload: Dict[str, Any]) -> Dict[str, Any]:
    crew = build_crew()
    result = await crew.kickoff_async(inputs=payload)
    return result.raw if hasattr(result, "raw") else result


async def run_execution(plan: Dict[str, Any]) -> Dict[str, Any]:
    crew = build_crew()
    t6 = crew.execution_task
    res = await t6.execute_async(inputs={"plan": plan})
    return res
