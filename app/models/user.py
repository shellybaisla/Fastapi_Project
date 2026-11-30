from sqlalchemy import Column,String,Integer,DateTime,Boolean
from app.core.database import Base

class UserModel(Base):
    __tablename__ = "user_table"

    id = Column(Integer,primary_key=True)
    name = Column(String)
    username = Column(String,nullable=False)
    # Argon2 hash; the plain-text password is never stored
    hash_password = Column(String,nullable=False)
    email = Column(String)
    