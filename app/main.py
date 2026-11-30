from fastapi import FastAPI
from app.api.v1 import tasks, users
from app.core.database import Base,engine
from app.models.task import TaskModel
from app.api.v1.tasks import task_routes
from app.api.v1.users import user_routes
from app.models.user import UserModel
from app.api.v1.auth import auth_routes
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded

from app.core.rate_limit import limiter

app = FastAPI(title="This is my Tesk Management Application")

# slowapi looks up the limiter on app.state, and returns 429 responses when a limit is exceeded
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Creates any missing tables on startup; models must be imported above so they're registered on Base
Base.metadata.create_all(engine)



app.include_router(auth_routes)
app.include_router(user_routes)
app.include_router(task_routes)


