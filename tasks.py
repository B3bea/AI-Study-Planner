from crewai import Task
from agents import planner, organizer, scheduler

def create_tasks(user_input, duration):

    planning_task = Task(
        description=f"""
        The user wants to achieve the following goal:

        {user_input}

        They have {duration} to complete it.

        Create a high-level learning strategy
        that fits within this time constraint.
        """,
        expected_output="Structured study strategy aligned with timeframe",
        agent=planner
    )

    organizing_task = Task(
        description=f"""
        Based on the previous strategy,
        break it into structured modules
        proportionally distributed across {duration}.
        """,
        expected_output="Module breakdown adapted to timeframe",
        agent=organizer
    )

    scheduling_task = Task(
        description=f"""
        Create a detailed study schedule that:

        - Fully fits within {duration}
        - Distributes workload realistically
        - Avoids overload
        - Includes review days

        Make the timeline proportional to the total duration.
        """,
        expected_output="Time-adapted study plan",
        agent=scheduler
    )

    return planning_task, organizing_task, scheduling_task