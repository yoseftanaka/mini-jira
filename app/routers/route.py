from fastapi import APIRouter, Depends
from sqlmodel import Session

from app.dependencies import get_task_service
from app.schemas.tasks.create_task_req import CreateTaskReq
from app.schemas.tasks.create_task_res import CreateTaskRes
from app.schemas.tasks.get_task import GetTask
from app.services.task_service import TaskService
from database.database import get_db_session

task_router = APIRouter(prefix="/task", tags=["Tasks"])


@task_router.get("/tasks", response_model=list[GetTask])
def get_all_tasks(
    task_service: TaskService = Depends(get_task_service),
    db: Session = Depends(get_db_session),
):
    return task_service.get_all_tasks(db)


@task_router.get("/tasks/{task_id}", response_model=GetTask)
def get_task(
    task_id: str,
    task_service: TaskService = Depends(get_task_service),
    db: Session = Depends(get_db_session),
):
    return task_service.get_task(task_id, db)


@task_router.post("/tasks", response_model=CreateTaskRes)
def create_task(
    webReq: CreateTaskReq,
    task_service: TaskService = Depends(get_task_service),
    db: Session = Depends(get_db_session),
):
    return task_service.create_task(webReq, db)


@task_router.patch("/tasks/{task_id}", response_model=CreateTaskRes)
def update_task(
    task_id: str,
    webReq: CreateTaskReq,
    task_service: TaskService = Depends(get_task_service),
    db: Session = Depends(get_db_session),
):
    return task_service.update_task(task_id, webReq, db)


@task_router.delete("/tasks/{task_id}", response_model=GetTask)
def delete_task(
    task_id: str,
    task_service: TaskService = Depends(get_task_service),
    db: Session = Depends(get_db_session),
):
    return task_service.delete_task(task_id, db)
