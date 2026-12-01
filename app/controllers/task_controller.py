from sqlalchemy.orm import Session

from app.models.user import UserModel
from app.schemas.task import TaskSchema
from app.services import task_service

def create_task(body: TaskSchema, db:Session, user:UserModel):
    return task_service.create_tasks(body,db,user)

# def create_task(body: TaskSchema, db: Session, user: UserModel):
#     return task_service.create_tasks(body, db, user)

def get_tasks(db: Session,user:UserModel):
    return task_service.get_tasks(db,user)

def get_one_task(task_id: int,db:Session,user:UserModel):
    return task_service.get_one_task(task_id,db,user)

def update_task(body:TaskSchema,task_id: int,db:Session , user:UserModel):
    return task_service.update_task(body,task_id,db,user)

def delete_task(task_id:int,db:Session,user:UserModel):
    return task_service.delete_task(task_id,db,user)



