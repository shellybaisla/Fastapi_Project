
from sqlalchemy.orm import Session
from app.models.user import UserModel


# Find user by username or email
def get_user_by_username_or_email(db: Session, username: str, email: str):
    return db.query(UserModel).filter(
        (UserModel.username == username) |
        (UserModel.email == email)
    ).first()


# Create new user
def create_user(db: Session, data: dict):
    new_user = UserModel(**data)

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# Find user by username
def get_user_by_username(db: Session, username: str):
    return db.query(UserModel).filter(
        UserModel.username == username
    ).first()


# Find user by ID
def get_user_by_id(db: Session, user_id: int):
    return db.query(UserModel).filter(
        UserModel.id == user_id
    ).first()
