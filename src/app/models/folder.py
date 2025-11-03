from sqlmodel import Field, Relationship
from typing import Optional, List
from app.models.base import BaseModel


class Folder(BaseModel, table=True):
    __tablename__ = "folders"

    name: str = Field(index=True)
    user_id: int = Field(foreign_key="users.id")

    user: Optional["User"] = Relationship(back_populates="folders")
    todos: List["Todo"] = Relationship(back_populates="folder", cascade_delete=True)
