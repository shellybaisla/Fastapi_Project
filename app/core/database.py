from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
from app.core.config import settings

# Parent class for all ORM models; its metadata is used by create_all and by Alembic
Base = declarative_base()

engine = create_engine(url=settings.DB_CONNECTION)


LocalSession  = sessionmaker(bind=engine)

# FastAPI dependency: one session per request, always closed afterwards (even on errors)
def get_db():
    session = LocalSession()
    try:
        yield session
    finally:
        session.close()

