from fastapi import APIRouter, Depends
from authbackend.controllers.userService import create_user , login_user , get_user_by_id
from authbackend.schemas.userSchema import UserCreate, UserResponse,LoginResponse , Login
from authbackend.core.security import get_current_user
from typing import List
router = APIRouter(
    prefix="/user",
    tags=["User"]
)

@router.post("/", response_model=List[UserResponse])
def register_user(user: UserCreate):
    return create_user(user)

@router.post("/auth/login",response_model=LoginResponse)
def login(user: Login):
    return login_user(user)

@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int):
    return get_user_by_id(user_id)

@router.get("/auth/me", response_model=UserResponse)
def read_current_user(current_user: UserResponse = Depends(get_current_user)):
    return current_user