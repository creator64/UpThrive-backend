import datetime
from database import get_db
from lib.auth import get_current_user
from .users_service import *
from .users_schema import UserRead, UserCreate, UserUpdate
import os
import jwt
from fastapi import Depends, HTTPException, APIRouter

router = APIRouter(prefix="/user", tags=["Users"])


@router.post("/", response_model=UserRead)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    db_user = models.User(**user.dict())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


@router.get("/active", response_model=UserRead)
def get_user_data(user: models.User = Depends(get_current_user)):
    return user


@router.post("/authenticate")
def authenticate_user(user_credentials: UserCredentials, db: Session = Depends(get_db)):
    user = authentication(user_credentials, db)
    if user is None:
        raise HTTPException(
            status_code=404,
            detail="No user found with given credentials",
            headers={"X-Error": "%UserAuthenticationFailed%"}
        )

    payload = {
        "userId": user.id, "email": user.email, "role": user.role.name,
        "exp": datetime.datetime.now() + datetime.timedelta(days=1)
    }
    return jwt.encode(payload, os.getenv("JWT_SECRET"), algorithm="HS256")

@router.put("/", response_model=UserRead)
def user_update(user_data: UserUpdate, user: models.User = Depends(get_current_user), db: Session = Depends(get_db)):
    update_user(user, user_data, db)
    updated_user = db.query(models.User).where(models.User.id == user.id).first()
    return updated_user