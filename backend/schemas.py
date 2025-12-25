from pydantic import BaseModel

# --- Item Schemas ---
class ItemBase(BaseModel):
    title: str
    description: str | None = None
    owner_id : int

class ItemCreate(ItemBase):
    pass

class ItemUpdate(ItemBase):
    title: str | None = None
    description: str | None = None

class ItemOut(ItemBase):
    id: int

    class Config:
        from_attributes = True
#---------------

# --- User Schemas ---
class UserBase(BaseModel):
    username: str
    email: str
    password : str

class UserCreate(UserBase):
    pass

class UserUpdate(UserBase):
    username: str | None = None
    email: str | None = None
    password : str | None =  None

# --- Output should use Basemodel so that we can manipulate the response
class UserOut(UserBase):
    id: int
    username: str
    email: str
    todos: list[ItemOut] = []

    class Config:
        from_attributes = True
        
#--- User withoutTodos
class UserOutWithoutTodos(BaseModel):
    id: int
    username: str
    email: str

    class Config:
        from_attributes = True


class MessageResponse(BaseModel):
    message:str
