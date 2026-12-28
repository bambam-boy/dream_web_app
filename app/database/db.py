from sqlalchemy.ext.asyncio import AsyncSession,create_async_engine,async_sessionmaker
from app.settings.config import settings
from sqlalchemy import text

engine=create_async_engine(
    url=settings.DB_URL,
    pool_pre_ping=True,
)

session=async_sessionmaker(
    bind=engine,
    autoflush=True,
    expire_on_commit=False
)


async def get_session():        
    async with session.begin() as se:
        yield se