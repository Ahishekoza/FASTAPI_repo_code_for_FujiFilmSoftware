from backend.todos_model import ItemModel
from backend.schemas import ItemCreate, ItemUpdate
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from fastapi import HTTPException

#--- Item Controller Functions ---
# Create a new item
# requirements: db: AsyncSession, item_create: ItemCreate, owner_id: int
# returns: ItemModel
async def create_item(db: AsyncSession, item_create: ItemCreate) -> ItemModel:
    new_item = ItemModel(**item_create.model_dump())
    db.add(new_item)
    await db.commit()
    await db.refresh(new_item)
    return new_item

# Get item by ID
# requirements: db: AsyncSession, item_id: int
# returns: ItemModel | None
async def get_item_by_id(db: AsyncSession, item_id: int) -> ItemModel:
    result = await db.execute(select(ItemModel).where(ItemModel.id == item_id))
    item = result.scalar_one_or_none()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

