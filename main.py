from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from crew import run_crew

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class StudyRequest(BaseModel):
    goal: str
    duration: str

@app.post("/generate-plan")
def generate_plan(request: StudyRequest):
    result = run_crew(request.goal, request.duration)
    return {"plan": result.raw}
















