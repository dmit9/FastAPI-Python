from fastapi.params import Depends
from sqlalchemy.orm import Session

from app.services.task import TaskService
from app.db.session import get_db


def get_task_service(db: Session = Depends(get_db)) :
    """"Функция для получения экземпляра TaskService с зависимостью от сессии базы данных"""
    return TaskService(db)