from sqlmodel import Field, Relationship
from typing import Optional, List
from app.models.base import BaseModel


class User(BaseModel, table=True):
    __tablename__ = "users"

    email: str = Field(unique=True, index=True)
    hashed_password: str

    folders: List["Folder"] = Relationship(back_populates="user")


class UserCreate:
    email: str
    password: str


class UserLogin:
    email: str
    password: str


class UserResponse:
    id: int
    email: str
    created_at: str
