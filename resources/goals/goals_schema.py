from pydantic import BaseModel, Field
from datetime import date, datetime
from resources.milestones.milestones_schema import MilestoneBaseSchema, MilestoneCreate


class GoalsBaseSchema(BaseModel):
    id: int
    title: str
    description: str | None = None
    target_date: date | None = None
    needs: str | None = None
    category: str | None = None
    user_id: int
    created_at: datetime
    milestones: list[MilestoneBaseSchema]
    
class MilestoneCreateForGoal(MilestoneCreate):
    goal_id: None = Field(None)

class GoalsCreate(GoalsBaseSchema):
    id: None = Field(None)
    user_id: None = Field(None)
    created_at: None = Field(None)
    milestones: list[MilestoneCreateForGoal] = []

class GoalsRead(GoalsBaseSchema):
    class Config: orm_mode = True