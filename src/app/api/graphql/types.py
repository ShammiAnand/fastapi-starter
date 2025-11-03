import strawberry
from typing import Optional
from datetime import datetime


@strawberry.type
class UserType:
    id: int
    email: str
    created_at: datetime


@strawberry.type
class FolderType:
    id: int
    name: str
    user_id: int
    created_at: datetime


@strawberry.type
class TodoType:
    id: int
    title: str
    description: Optional[str]
    completed: bool
    folder_id: int
    created_at: datetime


@strawberry.input
class FolderInput:
    name: str


@strawberry.input
class TodoInput:
    title: str
    description: Optional[str] = None
    folder_id: int


@strawberry.input
class TodoUpdateInput:
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None
