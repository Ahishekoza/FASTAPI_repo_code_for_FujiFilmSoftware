from passlib.context import CryptContext
from jose import jwt
from datetime import datetime, timedelta , timezone
from authbackend.schemas.userSchema import TokenData

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# --Requirements for access token--
# payload
# exp: expiration time
# type: token type (access/refresh)
# secret key

def create_access_token(data:TokenData)->str:
    to_encode = data.model_dump(exclude_none=True)
    expire = datetime.now(timezone.utc) + timedelta(minutes=30)
    to_encode.update({"exp": expire,"type":"access"})
    # --- payload,secret key,algorithm
    token = jwt.encode(to_encode, "your_secret_key", algorithm="HS256")
    return token

# def decode_access_token(token:str) :
#     try:
#         payload = jwt.decode(token, "your_secret_key", algorithms=["HS256"])
#         if payload.get("type") != "access":
#             return None
#         token_data = TokenData(
#             id=payload.get("id"),
#             email=payload.get("email")
#         )
#         return token_data
#     except jwt.JWTError:
#         return None