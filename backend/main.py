
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.routers import (
    overview,
    developers,
    flow_states,
    interruptions,
    teams,
)

app = FastAPI(
    title="CogniStream API",
    description=(
        "Developer Flow-State and Cognitive Load Analytics API"
    ),
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(overview.router)
app.include_router(developers.router)
app.include_router(flow_states.router)
app.include_router(interruptions.router)
app.include_router(teams.router)


@app.get("/")
def root():
    return {
        "application": "CogniStream",
        "message": "Developer Analytics API is running",
        "docs": "/docs",
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "application": "CogniStream",
    }
