from sqlalchemy.orm import Session
from app.models.task import TaskModel

def create_task(db:Session,data:dict,user_id:int):
    new_task = TaskModel(
        title=data["title"],
        description = data["description"],
        is_completed = data["is_completed"],
        user_id = user_id
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task

def get_task(db:Session,user_id:int):
    return db.query(TaskModel).filter(
        TaskModel.user_id == user_id 
    ).all()

def get_one_task(db: Session, task_id: int, user_id: int):
    # Filtering by user_id stops users from reaching other users' tasks
    return db.query(TaskModel).filter(
        TaskModel.id == task_id,
        TaskModel.user_id == user_id
    ).first()

def update_task(db: Session, task: TaskModel, data: dict):
    # Sets attributes generically so new schema fields don't need code changes here
    for field, value in data.items():
        setattr(task, field, value)

    db.commit()
    db.refresh(task)

    return task

def delete_task(db: Session, task: TaskModel):
    db.delete(task)
    db.commit()