from datetime import date

from pydantic import BaseModel

from app.enums.task_status import TaskStatus
from app.enums.task_type import TaskType


class CreateTaskRes(BaseModel):
    title: str
    description: str
    type: TaskType
    status: TaskStatus
    due_date: date
    created_date: date
