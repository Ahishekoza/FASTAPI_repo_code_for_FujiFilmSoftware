from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from backend.database import get_db
from backend.controllers import todos_controller
from backend.schemas import ItemCreate,ItemOut

router = APIRouter(prefix="/todos", tags=["todos"])



# # --- Todo Routes ---
@router.post("/", response_model=ItemOut)
async def create_todo_endpoint(item_create: ItemCreate, db: AsyncSession = Depends(get_db)):
    return await todos_controller.create_item(db, item_create)

@router.get("/{item_id}",response_model=ItemOut)
async def get_todo_by_id_endpoint(item_id: int, db: AsyncSession = Depends(get_db)):
    return await todos_controller.get_item_by_id(db,item_id)