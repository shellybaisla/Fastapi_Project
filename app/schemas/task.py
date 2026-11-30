from pydantic import BaseModel

# Request body for both creating and updating a task
class TaskSchema(BaseModel):
    title : str
    description : str
    is_completed : bool = False

class TaskResponseSchema(BaseModel):
    id : int
    title : str
    description : str
    is_completed : bool
    user_id : int | None = 0