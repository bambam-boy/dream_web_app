from fastapi import FastAPI
from app.settings.config import settings
from contextlib import asynccontextmanager
from app.database.db import create_connection


@asynccontextmanager
async def lifespan(_app:FastAPI):
    # INFO: creating database
    await create_connection()

    # onstratup

    yield

    # onshutdown


app=FastAPI(
    title=settings.NAME,
    version=settings.VERSION,
    openapi_url=f"{settings.API_PATH}/openapi.json",
    lifespan=lifespan
)