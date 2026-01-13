from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import models
from database import get_db
from lib.auth import get_current_user
from . import goals_service
from .goals_schema import GoalsRead, GoalsCreate

router = APIRouter(prefix="/goal", tags=["Goals"])


@router.post("/", response_model=GoalsRead)
def create_goal(goal: GoalsCreate, db: Session = Depends(get_db), user: models.User = Depends(get_current_user)):
    return goals_service.create_goal(goal, db, user)


@router.get("/", response_model=list[GoalsRead])
def get_all_goals(db: Session = Depends(get_db), user: models.User = Depends(get_current_user)):
    return db.query(models.Goal).where(models.Goal.user_id == user.id).all()