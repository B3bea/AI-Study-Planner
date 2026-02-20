import os
from dotenv import load_dotenv
from crewai import LLM

load_dotenv()
def get_llm():
    return LLM(
        model="openai/gpt-4o-mini",
        api_key=os.getenv("OPEENAI_API_KEY"),
        temperature=0.7
    )