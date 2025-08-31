from crewai import Agent

class ExecutionAgent(Agent):
    def __init__(self):
        super().__init__(name="ExecutionAgent", role="Place and track orders")
    
    def run(self, final_plan):
        # Stub: Simulate placing order
        return {"status": "Order placed", "details": final_plan}
