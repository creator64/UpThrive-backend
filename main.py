from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import models
from database import engine
from resources.users.users_controller import router as user_router
from resources.goals.goals_controller import router as goal_router
from resources.milestones.milestones_controller import router as milestone_router

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI + PostgreSQL Backend")

app.include_router(user_router)
app.include_router(goal_router)
app.include_router(milestone_router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/")
def read_root():
    return {"message": "Postgres-backed FastAPI is running!"}
