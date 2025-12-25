from fastapi import Depends
from jose import jwt
from fastapi.security import OAuth2PasswordBearer
from authbackend.controllers.userService import get_user_by_id

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, "your_secret_key", algorithms=["HS256"])
        user_id: str = payload.get("id")
        if user_id is None:
            return None
        user = get_user_by_id(user_id)  # Assume this function retrieves user from DB
        return user
    except jwt.JWTError:
        return None
