from sqlalchemy.orm import Session
import models
from resources.goals.goals_schema import MilestoneCreateForGoal, GoalsBaseSchema


def add_many_milestones_for_goal(db: Session, milestones: list[MilestoneCreateForGoal], goal_id: int):
    db.add_all([
        models.Milestone(**milestone.model_dump(exclude={"goal_id"}), goal_id=goal_id)
        for milestone in milestones
    ])
    db.commit()