from fastapi import FastAPI
from app.api import api_router
from app.db.database import engine, Base
app = FastAPI()

Base.metadata.create_all(bind=engine)
app.include_router(api_router, prefix="/api")

@app.get("/")
async def root():
    return {"message": "Hello World"}