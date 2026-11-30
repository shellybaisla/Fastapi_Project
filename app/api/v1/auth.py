from fastapi import APIRouter, Depends, status,Request
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.user import UserSchema, UserResponseSchema, LoginSchema
from app.controllers import user_controller
from app.core.rate_limit import limiter

auth_routes = APIRouter(prefix="/auth", tags=["Auth"])


@auth_routes.post("/register", response_model=UserResponseSchema, status_code=status.HTTP_201_CREATED)
# @limiter.limit("5/minute")
def register(request:Request,body: UserSchema, db: Session = Depends(get_db)):
    return user_controller.register(body, db)


# Rate-limited to slow down brute-force password guessing.
# slowapi needs the `request` argument to identify the client.
@auth_routes.post("/login", status_code=status.HTTP_200_OK)
@limiter.limit("3/minute")
def login(request:Request,body: LoginSchema, db: Session = Depends(get_db)):
    return user_controller.login(body, db)

