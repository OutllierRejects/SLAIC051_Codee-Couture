from crewai import Agent

class LogisticsAgent(Agent):
    def __init__(self):
        super().__init__(name="LogisticsAgent", role="Optimize logistics and delivery")
    
    def run(self, vendors):
        # Stub: Pick vendor with fastest delivery
        best_vendor = min(vendors, key=lambda v: v.get("delivery_time", 999))
        return best_vendor
