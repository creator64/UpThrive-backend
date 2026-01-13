from pydantic import BaseModel, Field
from models import UserRole


class UserBaseSchema(BaseModel):
    id: int
    email: str
    full_name: str | None
    image: str | None
    role: UserRole
    position: str | None
    department: str | None

class UserCreate(UserBaseSchema):
    pass

class UserCredentials(BaseModel):
    email: str
    password: str

class UserRead(UserBaseSchema):
    class Config: orm_mode = True

class UserUpdate(UserBaseSchema):
    id: None = Field(None, exclude=True)
    role: None = Field(None, exclude=True)
    image: None = Field(None, exclude=True)