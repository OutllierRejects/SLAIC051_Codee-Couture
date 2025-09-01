from crewai import Agent, Task, Crew, Process

# Try to load extra tools (optional, not required to run)
try:
    from crewai_tools import FileReadTool, VisionTool
    FILE_READ_AVAILABLE = True
except ImportError:
    FileReadTool = None
    VisionTool = None
    FILE_READ_AVAILABLE = False


class SmartShoppingAssistantCrew:
    def __init__(self):
        self.tasks = []
        self.agents = []
        self.crew_instance = None

    def input_processing_agent(self):
        """Agent that processes user input."""
        tools = []
        if FILE_READ_AVAILABLE:
            tools = [FileReadTool(), VisionTool()]
        return Agent(
            role="Input Processor",
            goal="Understand and process user shopping queries",
            backstory="This agent parses user input and prepares it for other agents.",
            tools=tools,
        )

    def shopping_recommender_agent(self):
        """Agent that recommends products."""
        return Agent(
            role="Shopping Recommender",
            goal="Suggest best products for user needs",
            backstory="Expert in e-commerce and shopping recommendations.",
        )

    def checkout_agent(self):
        """Agent that simulates checkout process."""
        return Agent(
            role="Checkout Manager",
            goal="Help user finalize purchases",
            backstory="Handles shopping cart and checkout details.",
        )

    from crewai import Agent, Task, Crew, Process

# ... (imports + class setup as before)

    def crew(self):
        if self.crew_instance:
            return self.crew_instance

        # Define tasks
        process_input_task = Task(
            description="Process user input text or images",
            agent=self.input_processing_agent(),
            expected_output="A structured interpretation of the user query (e.g., category, intent).",
        )
        recommend_products_task = Task(
            description="Recommend shopping items based on user needs",
            agent=self.shopping_recommender_agent(),
            expected_output="A list of recommended products with details.",
        )
        checkout_task = Task(
            description="Guide user through checkout process",
            agent=self.checkout_agent(),
            expected_output="A completed checkout summary or confirmation message.",
        )

        # Build crew
        self.crew_instance = Crew(
            agents=[
                self.input_processing_agent(),
                self.shopping_recommender_agent(),
                self.checkout_agent(),
            ],
            tasks=[process_input_task, recommend_products_task, checkout_task],
            process=Process.sequential,
        )
        return self.crew_instance

if __name__ == "__main__":
    crew = SmartShoppingAssistantCrew().crew()
    result = crew.kickoff(inputs={"user_input": "I want to buy a new laptop"})
    print(result)
