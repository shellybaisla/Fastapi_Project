from fastapi import Depends, Request, HTTPException, status
from app.core.config import settings
from fastapi.security import APIKeyHeader
from sqlalchemy.orm import Session
import jwt
from jwt.exceptions import InvalidTokenError
from app.models.user import UserModel
from app.core.database import get_db


# Registers the Authorization header in Swagger so the "Authorize" button works.
# auto_error=False lets us return our own 401 message instead of FastAPI's default 403.
api_key_header = APIKeyHeader(name="Authorization", auto_error=False)


# Dependency for protected routes: validates the JWT and returns the logged-in user
def is_authenticated(request: Request, token: str = Depends(api_key_header), db: Session = Depends(get_db)):
    try:
        token = request.headers.get("authorization")
        if not token:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token are unauthorized")

        # Accepts both "Bearer <token>" and a raw "<token>"
        token = token.split(" ")[-1]

        # Checks the signature and the "exp" claim, so expired tokens raise InvalidTokenError
        data = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        user_id = data.get("id")

        # A valid token is not enough on its own: the user may have been deleted since it was issued
        user = db.query(UserModel).filter(UserModel.id == user_id).first()
        if not user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="user are unauthorized")

        return user
    except InvalidTokenError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token are unauthorized")