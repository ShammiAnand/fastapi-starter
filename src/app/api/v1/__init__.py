from fastapi import APIRouter
from app.api.v1.endpoints import auth, folders, todos

api_router = APIRouter()
api_router.include_router(auth.router)
api_router.include_router(folders.router)
api_router.include_router(todos.router)

__all__ = ["api_router"]
