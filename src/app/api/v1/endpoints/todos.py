from fastapi import APIRouter, Depends
from pydantic import BaseModel
from typing import List, Optional
from app.services import TodoService
from app.api.v1.dependencies import get_todo_service
from app.core.security import get_current_user
from app.models.user import User

router = APIRouter(prefix="/todos", tags=["todos"])


class TodoCreate(BaseModel):
    title: str
    description: Optional[str] = None
    folder_id: int


class TodoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None


class TodoResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    completed: bool
    folder_id: int


@router.post("/", response_model=TodoResponse)
def create_todo(
    request: TodoCreate,
    service: TodoService = Depends(get_todo_service),
    current_user: User = Depends(get_current_user),
):
    todo = service.create_todo(
        request.title, request.description, request.folder_id, current_user
    )
    return TodoResponse(
        id=todo.id,
        title=todo.title,
        description=todo.description,
        completed=todo.completed,
        folder_id=todo.folder_id,
    )


@router.get("/folder/{folder_id}", response_model=List[TodoResponse])
def list_todos_by_folder(
    folder_id: int,
    skip: int = 0,
    limit: int = 100,
    service: TodoService = Depends(get_todo_service),
    current_user: User = Depends(get_current_user),
):
    todos = service.list_todos_by_folder(folder_id, current_user, skip, limit)
    return [
        TodoResponse(
            id=t.id,
            title=t.title,
            description=t.description,
            completed=t.completed,
            folder_id=t.folder_id,
        )
        for t in todos
    ]


@router.get("/{todo_id}", response_model=TodoResponse)
def get_todo(
    todo_id: int,
    service: TodoService = Depends(get_todo_service),
    current_user: User = Depends(get_current_user),
):
    todo = service.get_todo(todo_id, current_user)
    return TodoResponse(
        id=todo.id,
        title=todo.title,
        description=todo.description,
        completed=todo.completed,
        folder_id=todo.folder_id,
    )


@router.put("/{todo_id}", response_model=TodoResponse)
def update_todo(
    todo_id: int,
    request: TodoUpdate,
    service: TodoService = Depends(get_todo_service),
    current_user: User = Depends(get_current_user),
):
    todo = service.update_todo(
        todo_id, request.title, request.description, request.completed, current_user
    )
    return TodoResponse(
        id=todo.id,
        title=todo.title,
        description=todo.description,
        completed=todo.completed,
        folder_id=todo.folder_id,
    )


@router.post("/{todo_id}/toggle", response_model=TodoResponse)
def toggle_todo(
    todo_id: int,
    service: TodoService = Depends(get_todo_service),
    current_user: User = Depends(get_current_user),
):
    todo = service.toggle_todo(todo_id, current_user)
    return TodoResponse(
        id=todo.id,
        title=todo.title,
        description=todo.description,
        completed=todo.completed,
        folder_id=todo.folder_id,
    )


@router.delete("/{todo_id}")
def delete_todo(
    todo_id: int,
    service: TodoService = Depends(get_todo_service),
    current_user: User = Depends(get_current_user),
):
    service.delete_todo(todo_id, current_user)
    return {"message": "Todo deleted successfully"}
