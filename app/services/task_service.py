from app.schemas.task import TaskSchema
from sqlalchemy.orm import Session
from app.models.task import TaskModel
from fastapi import HTTPException
from app.models.user import UserModel
from app.repositories import task_repository


def create_tasks(body:TaskSchema,db:Session,user:UserModel):
    data = body.model_dump() 

    return task_repository.create_task(
        db,data,user.id
    )

def get_tasks(db:Session,user:UserModel):
    return task_repository.get_task(db,user.id)

def get_one_task(task_id: int, db: Session, user: UserModel):
    # Looks up the task by ID and owner, so another user's task returns 404 (its existence isn't revealed)
    task = task_repository.get_one_task(
        db,task_id,user.id
    )
    if not task:
        raise HTTPException(404, detail="Task not found")
    return task


def update_task(body: TaskSchema, task_id: int, db: Session, user: UserModel):
    task = task_repository.get_one_task(
        db,task_id,user.id
    )
    if not task:
        raise HTTPException(404, detail="Task not found")

    # Full replacement (PUT): every field is overwritten, and is_completed falls back to False if omitted
    data = body.model_dump()

    return task_repository.update_task(
        db,task,data
    )

def delete_task(task_id:int,db:Session,user:TaskModel):
    task  = task_repository.get_one_task(
        db,task_id,user.id
    )
    if not task:
        raise HTTPException(404,detail="Task ID is Incorrect")

    # Extra ownership check; the owner-filtered query above already guarantees this
    if task.user_id != user.id:
            raise HTTPException(404,detail="You are not allowed to delete this task")


    task_repository.delete_task(db,task)
    return None

