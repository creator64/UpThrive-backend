from sqlalchemy.orm import Session
import models
from .users_schema import UserCredentials, UserUpdate
from argon2 import PasswordHasher
import argon2


def authentication(user_credentials: UserCredentials, db: Session):
    user_model = models.User
    found_user = db.query(user_model).where(user_model.email == user_credentials.email).first()
    if found_user is None: return

    ph = PasswordHasher()
    try:
        ph.verify(found_user.password, user_credentials.password)
    except argon2.exceptions.VerifyMismatchError:
        return

    return found_user

def update_user(current_user: models.User, user_data: UserUpdate, db: Session):
    current_user.position = user_data.position
    current_user.email = user_data.email
    current_user.department = user_data.department
    current_user.full_name = user_data.full_name
    db.add(current_user)
    db.commit()
    return current_user
