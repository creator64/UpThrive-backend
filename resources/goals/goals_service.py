from sqlalchemy.orm import Session
import models
from .goals_schema import GoalsCreate
from ..milestones.milestones_service import add_many_milestones_for_goal


def create_goal(goal: GoalsCreate, db: Session, user: models.User):
    db_goal = models.Goal(**goal.model_dump(exclude={"milestones"}))
    db_goal.user_id = user.id
    db.add(db_goal); db.commit(); db.refresh(db_goal)

    add_many_milestones_for_goal(db, goal.milestones, db_goal.id)
    db.refresh(db_goal)
    return db_goal