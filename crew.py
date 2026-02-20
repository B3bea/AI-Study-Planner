from crewai import Crew
from agents import planner, organizer, scheduler
from tasks import create_tasks

def run_crew(user_input, duration):

    planning_task, organizing_task, scheduling_task = create_tasks(user_input, duration)

    crew = Crew(
        agents=[planner, organizer, scheduler],
        tasks=[planning_task, organizing_task, scheduling_task],
        verbose=True
    )

    result = crew.kickoff()
    return result