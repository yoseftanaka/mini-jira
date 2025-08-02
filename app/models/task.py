from datetime import date
from typing import Optional

from sqlmodel import Field, SQLModel

from app.enums.task_status import TaskStatus
from app.enums.task_type import TaskType


class Task(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    title: str = Field(default="untitled")
    description: Optional[str]
    type: TaskType
    status: TaskStatus
    due_date: Optional[date]
    created_date: date
    modified_date: Optional[date]
