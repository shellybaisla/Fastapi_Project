from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.user import UserSchema, UserResponseSchema, LoginSchema
from app.services import user_service

auth_routes = APIRouter(prefix="/auth", tags=["Auth"])


@auth_routes.post("/register", response_model=UserResponseSchema, status_code=status.HTTP_201_CREATED)
def register(body: UserSchema, db: Session = Depends(get_db)):
    return user_service.register(body, db)


@auth_routes.post("/login", status_code=status.HTTP_200_OK)
def login(body: LoginSchema, db: Session = Depends(get_db)):
    return user_service.login_user(body, db)

