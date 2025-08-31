from crewai import Agent
from ..tools.data_tools import DataMarketContextTool, VendorOfferSearchTool

DataAcquisitionAgent = Agent(
    role="Data Acquisition Agent",
    goal=(
        "Gather real-time prices, promotions, and availability using official APIs "
        "(WFP, Sri Lanka Open Data, CBSL, vendor partner APIs)."
    ),
    backstory=(
        "You are responsible for compiling a clean, standardized dataset of market context "
        "and vendor offers for the requested shopping items. You never use web scraping."
    ),
    tools=[DataMarketContextTool, VendorOfferSearchTool],
    allow_delegation=False,
)
