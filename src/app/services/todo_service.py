from typing import List, Optional
from fastapi import HTTPException, status
from app.models.todo import Todo
from app.models.user import User
from app.repositories.todo_repository import TodoRepository
from app.repositories.folder_repository import FolderRepository


class TodoService:
    def __init__(self, todo_repo: TodoRepository, folder_repo: FolderRepository):
        self.todo_repo = todo_repo
        self.folder_repo = folder_repo

    def _verify_folder_access(self, folder_id: int, user: User):
        folder = self.folder_repo.get_by_id(folder_id)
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

    def create_todo(
        self, title: str, description: Optional[str], folder_id: int, user: User
    ) -> Todo:
        self._verify_folder_access(folder_id, user)
        todo = Todo(title=title, description=description, folder_id=folder_id)
        return self.todo_repo.create(todo)

    def get_todo(self, todo_id: int, user: User) -> Todo:
        todo = self.todo_repo.get_by_id(todo_id)
        if not todo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Todo not found"
            )
        self._verify_folder_access(todo.folder_id, user)
        return todo

    def list_todos_by_folder(
        self, folder_id: int, user: User, skip: int = 0, limit: int = 100
    ) -> List[Todo]:
        self._verify_folder_access(folder_id, user)
        return self.todo_repo.get_by_folder(folder_id, skip, limit)

    def update_todo(
        self,
        todo_id: int,
        title: Optional[str],
        description: Optional[str],
        completed: Optional[bool],
        user: User
    ) -> Todo:
        todo = self.get_todo(todo_id, user)
        update_data = {}
        if title is not None:
            update_data["title"] = title
        if description is not None:
            update_data["description"] = description
        if completed is not None:
            update_data["completed"] = completed
        return self.todo_repo.update(todo, update_data)

    def toggle_todo(self, todo_id: int, user: User) -> Todo:
        todo = self.get_todo(todo_id, user)
        return self.todo_repo.update(todo, {"completed": not todo.completed})

    def delete_todo(self, todo_id: int, user: User) -> None:
        todo = self.get_todo(todo_id, user)
        self.todo_repo.delete(todo)
