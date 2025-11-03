from fastapi import APIRouter, Depends
from pydantic import BaseModel
from typing import List
from app.services import FolderService
from app.api.v1.dependencies import get_folder_service
from app.core.security import get_current_user
from app.models.user import User

router = APIRouter(prefix="/folders", tags=["folders"])


class FolderCreate(BaseModel):
    name: str


class FolderUpdate(BaseModel):
    name: str


class FolderResponse(BaseModel):
    id: int
    name: str
    user_id: int


@router.post("/", response_model=FolderResponse)
def create_folder(
    request: FolderCreate,
    service: FolderService = Depends(get_folder_service),
    current_user: User = Depends(get_current_user),
):
    folder = service.create_folder(request.name, current_user)
    return FolderResponse(id=folder.id, name=folder.name, user_id=folder.user_id)


@router.get("/", response_model=List[FolderResponse])
def list_folders(
    skip: int = 0,
    limit: int = 100,
    service: FolderService = Depends(get_folder_service),
    current_user: User = Depends(get_current_user),
):
    folders = service.list_folders(current_user, skip, limit)
    return [FolderResponse(id=f.id, name=f.name, user_id=f.user_id) for f in folders]


@router.get("/{folder_id}", response_model=FolderResponse)
def get_folder(
    folder_id: int,
    service: FolderService = Depends(get_folder_service),
    current_user: User = Depends(get_current_user),
):
    folder = service.get_folder(folder_id, current_user)
    return FolderResponse(id=folder.id, name=folder.name, user_id=folder.user_id)


@router.put("/{folder_id}", response_model=FolderResponse)
def update_folder(
    folder_id: int,
    request: FolderUpdate,
    service: FolderService = Depends(get_folder_service),
    current_user: User = Depends(get_current_user),
):
    folder = service.update_folder(folder_id, request.name, current_user)
    return FolderResponse(id=folder.id, name=folder.name, user_id=folder.user_id)


@router.delete("/{folder_id}")
def delete_folder(
    folder_id: int,
    service: FolderService = Depends(get_folder_service),
    current_user: User = Depends(get_current_user),
):
    service.delete_folder(folder_id, current_user)
    return {"message": "Folder deleted successfully"}
