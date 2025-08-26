import os
from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task

# Handle tool imports with fallbacks
try:
    from crewai_tools import FileReadTool, VisionTool
    TOOLS_AVAILABLE = True
except ImportError:
    print("Warning: Some tools not available. Using fallbacks.")
    TOOLS_AVAILABLE = False
    
    # Create fallback tools
    class FileReadTool:
        def __init__(self):
            pass
    
    class VisionTool:
        def __init__(self):
            pass

@CrewBase
class SmartShoppingAssistantCrew:
    """SmartShoppingAssistant crew"""

    
    @agent
    def data_acquisition_agent(self) -> Agent:
        
        return Agent(
            config=self.agents_config["data_acquisition_agent"],
            tools=[

            ],
            reasoning=False,
            inject_date=True,
            llm=LLM(
                model="gpt-4o-mini",
                temperature=0.7,
            ),
        )
    
    @agent
    def budget_optimization_agent(self) -> Agent:
        
        return Agent(
            config=self.agents_config["budget_optimization_agent"],
            tools=[

            ],
            reasoning=False,
            inject_date=True,
            llm=LLM(
                model="gpt-4o-mini",
                temperature=0.7,
            ),
        )
    
    @agent
    def personalization_agent(self) -> Agent:
        
        return Agent(
            config=self.agents_config["personalization_agent"],
            tools=[
				FileReadTool()
            ],
            reasoning=False,
            inject_date=True,
            llm=LLM(
                model="gpt-4o-mini",
                temperature=0.7,
            ),
        )
    
    @agent
    def logistics_agent(self) -> Agent:
        
        return Agent(
            config=self.agents_config["logistics_agent"],
            tools=[

            ],
            reasoning=False,
            inject_date=True,
            llm=LLM(
                model="gpt-4o-mini",
                temperature=0.7,
            ),
        )
    
    @agent
    def smart_shopping_coordinator(self) -> Agent:
        
        return Agent(
            config=self.agents_config["smart_shopping_coordinator"],
            tools=[

            ],
            reasoning=False,
            inject_date=True,
            llm=LLM(
                model="gpt-4o-mini",
                temperature=0.7,
            ),
        )
    
    @agent
    def input_processing_agent(self) -> Agent:
        
        return Agent(
            config=self.agents_config["input_processing_agent"],
            tools=[
				FileReadTool(),
				VisionTool()
            ],
            reasoning=False,
            inject_date=True,
            llm=LLM(
                model="gpt-4o-mini",
                temperature=0.7,
            ),
        )
    
    @agent
    def loyalty_aggregator_agent(self) -> Agent:
        
        return Agent(
            config=self.agents_config["loyalty_aggregator_agent"],
            tools=[

            ],
            reasoning=False,
            inject_date=True,
            llm=LLM(
                model="gpt-4o-mini",
                temperature=0.7,
            ),
        )
    
    @agent
    def execution_agent(self) -> Agent:
        
        return Agent(
            config=self.agents_config["execution_agent"],
            tools=[

            ],
            reasoning=False,
            inject_date=True,
            llm=LLM(
                model="gpt-4o-mini",
                temperature=0.7,
            ),
        )
    

    
    @task
    def process_shopping_input(self) -> Task:
        return Task(
            config=self.tasks_config["process_shopping_input"],
        )
    
    @task
    def gather_market_data(self) -> Task:
        return Task(
            config=self.tasks_config["gather_market_data"],
        )
    
    @task
    def apply_personal_preferences(self) -> Task:
        return Task(
            config=self.tasks_config["apply_personal_preferences"],
        )
    
    @task
    def optimize_budget_allocation(self) -> Task:
        return Task(
            config=self.tasks_config["optimize_budget_allocation"],
        )
    
    @task
    def coordinate_logistics(self) -> Task:
        return Task(
            config=self.tasks_config["coordinate_logistics"],
        )
    
    @task
    def aggregate_loyalty_rewards(self) -> Task:
        return Task(
            config=self.tasks_config["aggregate_loyalty_rewards"],
        )
    
    @task
    def execute_multi_vendor_orders(self) -> Task:
        return Task(
            config=self.tasks_config["execute_multi_vendor_orders"],
        )
    
    @task
    def generate_final_shopping_plan(self) -> Task:
        return Task(
            config=self.tasks_config["generate_final_shopping_plan"],
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the SmartShoppingAssistant crew"""
        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
        )
