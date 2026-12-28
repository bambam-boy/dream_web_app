from fastapi import FastAPI
from app.settings.config import settings
from contextlib import asynccontextmanager
from app.database.db import get_session


@asynccontextmanager
async def lifespan(_app:FastAPI):
    get_session()
    yield
    print("good by")
app=FastAPI(
    title=settings.NAME,
    version=settings.VERSION,
    openapi_url=f"{settings.API_PATH}/openapi.json",
    lifespan=lifespan
)