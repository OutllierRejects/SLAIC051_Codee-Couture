from crewai import Agent

class BudgetOptimizationAgent(Agent):
    def __init__(self):
        super().__init__(name="BudgetOptimizationAgent", role="Optimize budget allocation")
    
    def run(self, items, vendor_data):
        # Stub logic: Just pick the cheapest vendor per item
        optimized = {item: min(vendor_data[item], key=lambda v: v['price']) for item in items if item in vendor_data}
        return optimized
