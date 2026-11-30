from fastapi import HTTPException,status,Request,Depends
from fastapi.security import APIKeyHeader
from app.schemas.user import UserSchema,LoginSchema
from sqlalchemy.orm import Session
from app.models.user import UserModel
from app.core.config import settings
from datetime import datetime,timedelta,timezone
from pwdlib import PasswordHash
from app.repositories import user_repository

from app.core.database import get_db


import jwt
from jwt.exceptions import InvalidTokenError

# Uses pwdlib's recommended algorithm (Argon2), which also salts each hash
password_hash = PasswordHash.recommended()

def get_password_hash(password):
    return password_hash.hash(password) 

def verify_password(plain_password,hashed_password):
    return password_hash.verify(plain_password,hashed_password)

#register
def register(body:UserSchema,db:Session):
    existing  = user_repository.get_user_by_username_or_email(
        db,body.username,body.email
    )
    # Usernames and emails must be unique; the database has no unique constraint, so it's checked here
    if existing:
        raise HTTPException(400, detail="Username or email already exists")

    # The plain-text password is never stored, only its hash
    data = body.model_dump(exclude={"password"})

    data["hash_password"] = get_password_hash(body.password)

    return user_repository.create_user(db,data)

#login
def login_user(body:LoginSchema,db:Session):
    user = user_repository.get_user_by_username(
        db,body.username
    )
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid username ")

    if not verify_password(body.password,user.hash_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid  password")

    # Token holds only the user ID and an expiry; it's valid for 30 minutes
    exp_time = datetime.now(timezone.utc) + timedelta(minutes=30)
    token = jwt.encode({"id": user.id,"exp":exp_time.timestamp()},settings.SECRET_KEY,settings.ALGORITHM)

    return {"token":token}


# Alternative auth dependency. Routes don't use it; they use app.core.security.is_authenticated.
api_key_header = APIKeyHeader(name="Authorization", auto_error=False)

def is_authenticated(
    token: str = Depends(api_key_header),
    db: Session = Depends(get_db),
) -> UserModel:
    if not token:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, detail="Missing token")

    token = token.split(" ")[-1]
    try:
        data = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
    except InvalidTokenError:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired token")
    user = user_repository.get_user_by_id(
        db,data.get("id")
    )
    if not user:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, detail="User not found")
    return user

