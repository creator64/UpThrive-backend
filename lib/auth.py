from pydantic import BaseModel
import os
from typing import Annotated
import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jwt.exceptions import InvalidTokenError
from sqlalchemy.orm import Session
import models
from database import get_db


class TokenData(BaseModel):
    userId: int
    email: str
    role: models.UserRole


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)], db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = jwt.decode(token, os.getenv("JWT_SECRET"), algorithms=["HS256"])
        token_data = TokenData(**payload)
    except InvalidTokenError:
        raise credentials_exception

    user_model = models.User
    user = db.query(user_model).where(user_model.id == token_data.userId).first()
    if user is None:
        raise credentials_exception

    return user