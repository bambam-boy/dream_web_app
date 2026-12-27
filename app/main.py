from fastapi import FastAPI
from app.settings.config import settings

app=FastAPI(
    title=settings.NAME,
    version=settings.VERSION,
    openapi_url=f"{settings.API_PATH}/openapi.json"
)