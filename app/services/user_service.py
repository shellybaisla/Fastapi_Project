from fastapi import HTTPException,status,Request,Depends
from fastapi.security import APIKeyHeader
from app.schemas.user import UserSchema,LoginSchema
from sqlalchemy.orm import Session
from app.models.user import UserModel
from app.core.config import settings
from datetime import datetime,timedelta,timezone
from pwdlib import PasswordHash
from app.core.database import get_db


import jwt
from jwt.exceptions import InvalidTokenError

password_hash = PasswordHash.recommended()

def get_password_hash(password):
    return password_hash.hash(password) 

def verify_password(plain_password,hashed_password):
    return password_hash.verify(plain_password,hashed_password)

def register(body:UserSchema,db:Session):
    ## 1. Username Validation
    # is_user = db.query(UserModel).filter(UserModel.username == body.username).first()
    # if is_user:
    #     raise HTTPException(400,detail="Username already exist..")

    # ## 2. Email Validation
    # is_user = db.query(UserModel).filter(UserModel.email == body.email).first()
    # if is_user:
    #     raise HTTPException(400,detail="Email Address already exist..")

    existing = db.query(UserModel).filter(
        (UserModel.username == body.username) | (UserModel.email == body.email)
    ).first()
    if existing:
        raise HTTPException(400, detail="Username or email already exists")

    hash_password = get_password_hash(body.password)

    new_user = UserModel(
        name = body.name,
        username = body.username,
        hash_password = hash_password,
        email = body.email
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


def login_user(body:LoginSchema,db:Session):
    user = db.query(UserModel).filter(UserModel.username == body.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid username or password")

    if not verify_password(body.password,user.hash_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid username or password")

    # if not user or not verify_password(body.password, user.hash_password):
    #     raise HTTPException(status.HTTP_401_UNAUTHORIZED, detail="Invalid username or password")

    exp_time = datetime.now(timezone.utc) + timedelta(minutes=30)
    token = jwt.encode({"id": user.id,"exp":exp_time.timestamp()},settings.SECRET_KEY,settings.ALGORITHM)

    return {"token":token}


## Token Send - 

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

    user = db.query(UserModel).filter(UserModel.id == data.get("id")).first()
    if not user:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, detail="User not found")
    return user

# def is_authenticated(
#     request: Request,
#     token: str = Depends(api_key_header),
#     db: Session = Depends(get_db),
# ):
#     try:
#         token = request.headers.get("authorization")
#         if not token:
#             raise HTTPException(
#                 status_code=status.HTTP_401_UNAUTHORIZED,
#                 detail="Token are unauthorized",
#             )

#         token = token.split(" ")[-1]

#         data = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
#         user_id = data.get("id")

#         user = db.query(UserModel).filter(UserModel.id == user_id).first()
#         if not user:
#             raise HTTPException(
#                 status_code=status.HTTP_401_UNAUTHORIZED,
#                 detail="user are unauthorized",
#             )

#         return user
#     except InvalidTokenError:
#         raise HTTPException(
#             status_code=status.HTTP_401_UNAUTHORIZED,
#             detail="Token are unauthorized",
#         )

 