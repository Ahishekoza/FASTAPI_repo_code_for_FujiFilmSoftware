from authbackend.schemas.userSchema import UserCreate , UserBase , Login , LoginResponse , TokenData , UserResponse
from typing import List, Dict, Any
from authbackend.utils import create_access_token

users_db = [{"id":1,"email": "aoza@chip1stop.com","password":"aoza"}]  # Dummy in-memory user "database"

def create_user(user: UserCreate) -> List[Dict[str, Any]]:
    new_user = UserBase(
        email=user.email,
    )
    users_db.append({
        "id": len(users_db) + 1,
        "email": new_user.email,
        "password": user.password,  # In a real app, hash the password!
    })
    return users_db

def get_user_by_id(user_id: int)->UserResponse:
    for user in users_db:
        if user["id"] == user_id:
            # -- dict to pydantic model
            return UserResponse.model_validate(user)
    return None


def login_user(user_info: Login)-> LoginResponse:
    for user in users_db:
        if user["email"] == user_info.email and user["password"] == user_info.password:
            token_date = TokenData(id=user["id"], email=user["email"])
            token = create_access_token(data=token_date)
            return LoginResponse(access_token=token)