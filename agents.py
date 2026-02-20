from crewai import Agent
from llm_config import get_llm

llm = get_llm()

planner = Agent(
    role="Study Strategy Planner",
    goal="Create a structured study strategy based on user goals",
    backstory="You are an expert academic mentor with 15 years of experience.",
    llm=llm,
    verbose=True
)

organizer = Agent(
    role="Content Organizer",
    goal="Break down topics into modules",
    backstory="You are specialized in curriculum design.",
    llm=llm,
    verbose=True
)

scheduler = Agent(
    role="Schedule Builder",
    goal="Distribute study modules across available time",
    backstory="You are an expert in productivity and time management.",
    llm=llm,
    verbose=True
)