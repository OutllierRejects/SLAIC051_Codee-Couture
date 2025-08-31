from crewai import Agent

class PersonalizationAgent(Agent):
    def __init__(self):
        super().__init__(name="PersonalizationAgent", role="Personalize shopping based on preferences")
    
    def run(self, user_profile, items):
        # Stub personalization: filter based on dietary restrictions
        filtered_items = [i for i in items if i not in user_profile.get("restricted", [])]
        return filtered_items
