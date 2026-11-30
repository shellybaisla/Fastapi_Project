from fastapi import APIRouter, Depends, status
from app.schemas.user import UserResponseSchema
from app.core.security import is_authenticated

user_routes = APIRouter(prefix="/users", tags=["users"])


@user_routes.get("/is_auth", status_code=status.HTTP_200_OK, response_model=UserResponseSchema)
def is_auth(user=Depends(is_authenticated)):
    return user

