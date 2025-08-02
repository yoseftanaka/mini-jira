from datetime import datetime

from fastapi import HTTPException
from sqlmodel import Session, select

from app.models.task import Task
from app.schemas.tasks.create_task_req import CreateTaskReq
from app.schemas.tasks.create_task_res import CreateTaskRes


class TaskService:
    def create_task(self, webReq: CreateTaskReq, db: Session):
        new_task = Task(
            title=webReq.title,
            description=webReq.description,
            type=webReq.type,
            status=webReq.status,
            due_date=webReq.due_date,
            created_date=datetime.now(),
        )
        db.add(new_task)
        db.commit()
        db.refresh(new_task)

        res = CreateTaskRes(
            id=new_task.id,
            title=new_task.title,
            description=new_task.description,
            type=new_task.type,
            status=new_task.status,
            due_date=new_task.due_date,
            created_date=new_task.created_date,
        )

        return res.model_dump()

    def get_all_tasks(self, db: Session):
        tasks = db.exec(select(Task)).all()
        return tasks

    def get_task(self, id: int, db: Session):
        task = db.exec(select(Task).where(Task.id == id)).first()
        if not task:
            raise HTTPException(status_code=400, detail="Task not found")
        return task

    def delete_task(self, id: int, db: Session):
        task = self.get_task(id, db)
        db.delete(task)
        db.commit()

        return task

    def update_task(self, id: int, webReq: CreateTaskReq, db: Session):
        task = self.get_task(id, db)

        task.title = webReq.title
        task.description = webReq.description
        task.type = webReq.type
        task.status = webReq.status
        task.due_date = webReq.due_date
        task.modified_date = datetime.now()

        db.commit()
        db.refresh(task)

        res = CreateTaskRes(
            id=task.id,
            title=task.title,
            description=task.description,
            type=task.type,
            status=task.status,
            due_date=task.due_date,
            created_date=task.created_date,
        )

        return res.model_dump()
