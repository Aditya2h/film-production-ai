# backend/main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from routers import actors, scenes, schedule, analysis, agent

load_dotenv()

app = FastAPI(
    title="Film Production AI",
    description="Autonomous Production Manager Backend",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(actors.router,   prefix="/actors",   tags=["Actors"])
app.include_router(scenes.router,   prefix="/scenes",   tags=["Scenes"])
app.include_router(schedule.router, prefix="/schedule", tags=["Schedule"])
app.include_router(analysis.router, prefix="/analysis", tags=["Analysis"])
app.include_router(agent.router,    prefix="/agent",    tags=["AI Agent"])

@app.get("/")
def root():
    return {"status": "Film Production AI is running"}

@app.get("/health")
def health():
    return {"status": "healthy"}