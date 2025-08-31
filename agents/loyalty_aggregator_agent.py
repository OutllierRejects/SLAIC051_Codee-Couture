from crewai import Agent

class LoyaltyAggregatorAgent(Agent):
    def __init__(self):
        super().__init__(name="LoyaltyAggregatorAgent", role="Apply loyalty programs and discounts")
    
    def run(self, items, user_loyalty):
        # Stub: Apply 5% discount if loyalty membership exists
        if user_loyalty:
            for i in items:
                items[i]['price'] *= 0.95
        return items
