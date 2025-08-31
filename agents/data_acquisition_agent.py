from crewai import Agent

class DataAcquisitionAgent(Agent):
    def __init__(self):
        super().__init__(name="DataAcquisitionAgent", role="Fetch product data")
    
    def run(self, query):
        # Stub: Replace with real API calls (WFP, World Bank, Sri Lanka open data)
        return {"rice": {"price": 120, "availability": True}, "milk": {"price": 250, "availability": True}}
