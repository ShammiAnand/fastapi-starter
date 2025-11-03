from fastapi import APIRouter, Depends
from pydantic import BaseModel, EmailStr
from app.services import AuthService
from app.api.v1.dependencies import get_auth_service

router = APIRouter(prefix="/auth", tags=["auth"])


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserResponse(BaseModel):
    id: int
    email: str


@router.post("/register", response_model=UserResponse)
def register(
    request: RegisterRequest, service: AuthService = Depends(get_auth_service)
):
    user = service.register(request.email, request.password)
    return UserResponse(id=user.id, email=user.email)


@router.post("/login", response_model=TokenResponse)
def login(request: LoginRequest, service: AuthService = Depends(get_auth_service)):
    token = service.login(request.email, request.password)
    return TokenResponse(access_token=token)
