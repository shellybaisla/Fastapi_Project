from sqlalchemy.orm import Session

from app.schemas.user import UserSchema, LoginSchema
from app.services import user_service

def register(body: UserSchema,db: Session):
    return user_service.register(body,db)

def login(body: LoginSchema,db:Session):
    return user_service.login_user(body,db)

