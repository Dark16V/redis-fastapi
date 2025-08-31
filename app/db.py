from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from app.redis import RedisClient

redis_client = RedisClient()
engine = create_async_engine("sqlite+aiosqlite:///./users.db", echo=False)
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False)

async def get_db():
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()