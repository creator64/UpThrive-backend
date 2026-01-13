import enum
from datetime import date

from sqlalchemy import String, Enum, Date, ForeignKey, text
from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy.sql.sqltypes import TIMESTAMP

from database import Base


# --- Enum definition ---
class UserRole(enum.Enum):
    ADMIN = "ADMIN"
    MANAGER = "MANAGER"
    EMPLOYEE = "EMPLOYEE"

class GoalCategory(enum.Enum):
    TECHNICAL = "TECHNICAL"
    LEADERSHIP = "LEADERSHIP"
    COMMUNICATION = "COMMUNICATION"
    PERSONAL = "PERSONAL"

class MilestoneStatus(enum.Enum):
    NOT_STARTED = "NOT_STARTED"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED   = "COMPLETED"


# --- User model ---
class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    email: Mapped[str] = mapped_column(String, unique=True, nullable=False)
    password: Mapped[str] = mapped_column(String, nullable=False)
    full_name: Mapped[str | None] = mapped_column(String)
    image: Mapped[str | None] = mapped_column(String)  # reference or URL
    role: Mapped[UserRole] = mapped_column(Enum(UserRole), nullable=False)
    position: Mapped[str | None] = mapped_column(String)
    department: Mapped[str | None] = mapped_column(String)
    manager_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"))


# --- Goal model ---
class Goal(Base):
    __tablename__ = "goals"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String, nullable=False)
    description: Mapped[str | None] = mapped_column(String)
    target_date: Mapped[date | None] = mapped_column(Date)
    needs: Mapped[str | None] = mapped_column(String)
    category: Mapped[str | None] = mapped_column(String)
    created_at: Mapped[date] = mapped_column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    milestones = relationship('Milestone', uselist=True)


# --- Milestone model ---
class Milestone(Base):
    __tablename__ = "milestones"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String, nullable=False)
    description: Mapped[str] = mapped_column(String)
    status: Mapped[MilestoneStatus] = mapped_column(Enum(MilestoneStatus), server_default="NOT_STARTED")
    target_date: Mapped[date] = mapped_column(Date)
    completed_at: Mapped[date | None] = mapped_column(Date)
    comment: Mapped[str | None] = mapped_column(String)
    goal_id: Mapped[int] = mapped_column(ForeignKey("goals.id", ondelete='CASCADE'))