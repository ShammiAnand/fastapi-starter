from sqlmodel import Field, Relationship
from typing import Optional
from app.models.base import BaseModel


class Todo(BaseModel, table=True):
    __tablename__ = "todos"

    title: str = Field(index=True)
    description: Optional[str] = None
    completed: bool = Field(default=False)
    folder_id: int = Field(foreign_key="folders.id")

    folder: Optional["Folder"] = Relationship(back_populates="todos")
