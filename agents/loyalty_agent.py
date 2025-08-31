from crewai import Agent

class LoyaltyAgent(Agent):
    def __init__(self):
        super().__init__(name="Loyalty Agent", role="Apply loyalty benefits")

    def run(self, task):
        items = task.get("logistics", {})
        for k, v in items.items():
            v["final_price"] = v["price"] * 0.95  # 5% loyalty discount
        return {"discounted_items": items}
