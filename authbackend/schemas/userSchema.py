from pydantic import BaseModel , EmailStr , Field

# --- User Schemas ---
class UserBase(BaseModel):
    email: EmailStr = Field(..., example="John@example.com")
    

class UserCreate(UserBase):
    password : str = Field(..., min_length=6 , example="strongpassword123")

class UserResponse(UserBase):
    id: int
    is_active: bool = True

    class Config:
        from_attributes = True
        

# --- Token Schemas ---
class Token(BaseModel):
    access_token: str

class TokenData(BaseModel):
    id: int | None = None
    email: EmailStr | None = None

class Login(BaseModel):
    email: EmailStr = Field(..., example="johndoe@example.com")
    password: str = Field(..., example="strongpassword123")

class LoginResponse(Token):
    token_type: str = "bearer"
    
class PasswordResetRequest(BaseModel):
    email: EmailStr = Field(..., example="johndoe@example.com")

class PasswordResetConfirm(BaseModel):
    token: str = Field(..., example="reset_token_here")
    new_password: str = Field(..., min_length=6 , example="newstrongpassword123")