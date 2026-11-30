from sqlalchemy import Column,Integer,String,Boolean,ForeignKey
from app.core.database import Base

class TaskModel(Base):
    __tablename__ = "user_tasks"

    id = Column(Integer,primary_key=True)
    title = Column(String)
    description = Column(String)
    is_completed = Column(Boolean,default=False)

    # Owner of the task; deleting a user also deletes their tasks
    user_id = Column(Integer,ForeignKey("user_table.id",ondelete="CASCADE"))
    