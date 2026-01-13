from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import models
from database import get_db
from .milestones_schema import MilestoneRead, MilestoneCreate

router = APIRouter(prefix="/milestone", tags=["Milestones"])


@router.post("/", response_model=MilestoneRead)
def create_milestone(milestone: MilestoneCreate, db: Session = Depends(get_db)):
    db_milestone = models.Milestone(**milestone.dict())
    db.add(db_milestone)
    db.commit()
    db.refresh(db_milestone)
    return db_milestone


@router.get("/", response_model=list[MilestoneRead])
def read_all_milestones(db: Session = Depends(get_db)):
    return db.query(models.Milestone).all()