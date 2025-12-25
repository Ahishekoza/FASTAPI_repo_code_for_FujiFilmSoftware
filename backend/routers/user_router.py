from fastapi import APIRouter, Depends,UploadFile , Body ,Query
from sqlalchemy.ext.asyncio import AsyncSession
from backend.database import get_db
from typing import Dict , Any
from backend.controllers import user_controller
from backend.schemas import UserCreate, UserOut , UserUpdate,UserOutWithoutTodos,MessageResponse

router = APIRouter(prefix="/users", tags=["users"])
# todo_router = APIRouter(prefix="/todos", tags=["todos"])

# --- User Routes ---
@router.post("/", response_model=MessageResponse)
async def create_user_endpoint(user_create: UserCreate, db: AsyncSession = Depends(get_db)):
    return await user_controller.create_user(db, user_create)

@router.post("/upload-excel/add-users")
async def create_users_using_excel_endpoint(file: UploadFile, db: AsyncSession=Depends(get_db)):
    print("Step 1")
    return await user_controller.upload_user_using_excel(db,file)

#---api_endpoint - /api/v1/users?page=x&limit=y
@router.get("/",response_model=Dict[str,Any])
async def get_all_users_endpoint(page:int = Query(1,ge=1),limit:int=Query(2,ge=1),db: AsyncSession = Depends(get_db)):
    return await user_controller.get_all_users(db,page,limit)

@router.get("/{user_id}", response_model=UserOut)
async def get_user_endpoint(user_id: int, db: AsyncSession = Depends(get_db)):
    print("STEP 1")
    return await user_controller.get_user_by_id(db, user_id)

@router.put("/{user_id}",response_model=UserOutWithoutTodos)
async def update_user_endpoint(user_id: int, user_data: UserUpdate, db: AsyncSession = Depends(get_db)):
    return await user_controller.update_user(db,user_id,user_data)

@router.post("/verify_password/{user_id}")
async def verify_password_endpoint(user_id: int , password: str = Body(...,embed=True) , db: AsyncSession = Depends(get_db)):
    print("Step1")
    return await user_controller.verify_password_check(db,user_id,password)

