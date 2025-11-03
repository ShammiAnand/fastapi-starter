from sqlmodel import Session, select
from typing import List
from app.models.folder import Folder
from app.repositories.base import BaseRepository


class FolderRepository(BaseRepository[Folder]):
    def __init__(self, session: Session):
        super().__init__(session, Folder)

    def get_by_user(self, user_id: int, skip: int = 0, limit: int = 100) -> List[Folder]:
        statement = select(Folder).where(Folder.user_id == user_id).offset(skip).limit(limit)
        return list(self.session.exec(statement).all())
