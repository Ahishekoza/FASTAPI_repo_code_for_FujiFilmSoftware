from fastapi import FastAPI
from pathlib import Path
from backend.routers import user_router,todos_router
from backend.database import Base,engine
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.include_router(user_router.router,prefix="/api/v1")
app.include_router(todos_router.router,prefix="/api/v1")

# CORS---
# It’s a browser security feature that controls whether
# a web page running at one origin (domain + port + protocol) 
# can request resources from another origin.
app.add_middleware(CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.on_event("shutdown")
async def shutdown():
    await engine.dispose()

@app.get("/health_check")
async def read_root():
    return "App is running"



