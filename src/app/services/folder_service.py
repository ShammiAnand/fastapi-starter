from typing import List, Optional
from fastapi import HTTPException, status
from app.models.folder import Folder
from app.models.user import User
from app.repositories.folder_repository import FolderRepository


class FolderService:
    def __init__(self, repository: FolderRepository):
        self.repository = repository

    def create_folder(self, name: str, user: User) -> Folder:
        folder = Folder(name=name, user_id=user.id)
        return self.repository.create(folder)

    def get_folder(self, folder_id: int, user: User) -> Folder:
        folder = self.repository.get_by_id(folder_id)
        if not folder:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Folder not found"
            )
        if folder.user_id != user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to access this folder"
            )
        return folder

    def list_folders(self, user: User, skip: int = 0, limit: int = 100) -> List[Folder]:
        return self.repository.get_by_user(user.id, skip, limit)

    def update_folder(self, folder_id: int, name: str, user: User) -> Folder:
        folder = self.get_folder(folder_id, user)
        return self.repository.update(folder, {"name": name})

    def delete_folder(self, folder_id: int, user: User) -> None:
        folder = self.get_folder(folder_id, user)
        self.repository.delete(folder)
