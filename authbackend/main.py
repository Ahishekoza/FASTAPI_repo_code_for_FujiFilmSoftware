from fastapi import FastAPI
from authbackend.routers import userRoute

app = FastAPI()

app.include_router(userRoute.router, prefix="/api/v1")

@app.get("/health_check")
def read_root():
    return {"message": "App is running"}