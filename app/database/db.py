from sqlalchemy.ext.asyncio import create_async_engine,async_sessionmaker
from app.settings.config import settings
from app.models.base import Base

engine=create_async_engine(
    url=settings.DB_URL,
    pool_pre_ping=True,
)

session=async_sessionmaker(
    bind=engine,
    autoflush=True,
    expire_on_commit=False
)

async def create_connection():
    # manual way
    async with engine.connect() as e:
        try:
            await e.run_sync(Base.metadata.create_all)
            await e.commit()
        except Exception as e:
            await e.roalback()
    # begin func way
    """
    async with engine.begin() as e:
        await e.run_sync(Base.metadata.create_all)
    """
            


async def get_session():        
    async with session.begin() as se:
        yield se