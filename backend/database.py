from sqlalchemy.orm import sessionmaker , declarative_base
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine


DB_URL="postgresql+asyncpg://myuser:mypassword@3.10.150.125:5432/mydb"

#--- SQLAlchemy Async Engine and Session Setup ---
engine = create_async_engine(DB_URL, echo=True)
AsyncSessionLocal = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)

Base = declarative_base()

#--- Dependency to get DB Session ---
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session  
