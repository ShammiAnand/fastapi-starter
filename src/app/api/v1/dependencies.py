from sqlmodel import Session
from fastapi import Depends
from app.core.database import get_db_session
from app.repositories import UserRepository, FolderRepository, TodoRepository
from app.services import AuthService, FolderService, TodoService


def get_user_repository(session: Session = Depends(get_db_session)) -> UserRepository:
    return UserRepository(session)


def get_folder_repository(
    session: Session = Depends(get_db_session),
) -> FolderRepository:
    return FolderRepository(session)


def get_todo_repository(session: Session = Depends(get_db_session)) -> TodoRepository:
    return TodoRepository(session)


def get_auth_service(
    repo: UserRepository = Depends(get_user_repository),
) -> AuthService:
    return AuthService(repo)


def get_folder_service(
    repo: FolderRepository = Depends(get_folder_repository),
) -> FolderService:
    return FolderService(repo)


def get_todo_service(
    todo_repo: TodoRepository = Depends(get_todo_repository),
    folder_repo: FolderRepository = Depends(get_folder_repository),
) -> TodoService:
    return TodoService(todo_repo, folder_repo)
