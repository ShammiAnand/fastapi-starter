from sqlmodel import Session, select
from typing import List
from app.models.todo import Todo
from app.repositories.base import BaseRepository


class TodoRepository(BaseRepository[Todo]):
    def __init__(self, session: Session):
        super().__init__(session, Todo)

    def get_by_folder(self, folder_id: int, skip: int = 0, limit: int = 100) -> List[Todo]:
        statement = select(Todo).where(Todo.folder_id == folder_id).offset(skip).limit(limit)
        return list(self.session.exec(statement).all())

    def get_completed(self, folder_id: int) -> List[Todo]:
        statement = select(Todo).where(Todo.folder_id == folder_id, Todo.completed == True)
        return list(self.session.exec(statement).all())
