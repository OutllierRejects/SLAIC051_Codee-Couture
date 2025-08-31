from agents.data_acquisition_agent import DataAcquisitionAgent
from agents.budget_optimization_agent import BudgetOptimizationAgent
from agents.personalization_agent import PersonalizationAgent
from agents.logistics_agent import LogisticsAgent
from agents.loyalty_aggregator_agent import LoyaltyAggregatorAgent
from agents.execution_agent import ExecutionAgent
import json

def run_pipeline():
    # Load user profile
    with open("data/sample_user.json") as f:
        user_profile = json.load(f)

    items = ["rice", "milk", "soda"]

    # Step 1: Acquire Data
    data_agent = DataAcquisitionAgent()
    vendor_data = {
        "rice": [{"vendor": "Keells", "price": 120}, {"vendor": "Cargills", "price": 115}],
        "milk": [{"vendor": "Keells", "price": 250}, {"vendor": "Cargills", "price": 245}]
    }

    # Step 2: Personalization
    personalization_agent = PersonalizationAgent()
    filtered_items = personalization_agent.run(user_profile, items)

    # Step 3: Budget Optimization
    budget_agent = BudgetOptimizationAgent()
    optimized_plan = budget_agent.run(filtered_items, vendor_data)

    # Step 4: Loyalty Discounts
    loyalty_agent = LoyaltyAggregatorAgent()
    discounted_plan = loyalty_agent.run(optimized_plan, user_profile.get("loyalty", False))

    # Step 5: Logistics
    logistics_agent = LogisticsAgent()
    best_vendor = logistics_agent.run([{"vendor": "Keells", "delivery_time": 2}, {"vendor": "Cargills", "delivery_time": 3}])

    # Step 6: Execution
    execution_agent = ExecutionAgent()
    order_status = execution_agent.run(discounted_plan)

    return {
        "filtered_items": filtered_items,
        "optimized_plan": optimized_plan,
        "discounted_plan": discounted_plan,
        "best_vendor": best_vendor,
        "order_status": order_status
    }

if __name__ == "__main__":
    results = run_pipeline()
    print(results)
