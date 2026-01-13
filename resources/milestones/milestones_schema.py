from pydantic import BaseModel, Field
from datetime import date

from models import MilestoneStatus


class MilestoneBaseSchema(BaseModel):
    id: int
    title: str
    description: str
    completed_at: bool | None = None
    target_date: date
    status: MilestoneStatus = MilestoneStatus.NOT_STARTED
    comment: str | None = None
    goal_id: int


class MilestoneCreate(MilestoneBaseSchema):
    id: None = Field(None)


class MilestoneRead(MilestoneBaseSchema):
    class Config:
        orm_mode = True