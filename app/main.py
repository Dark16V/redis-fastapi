from fastapi import FastAPI, Request
from app.db import engine, redis_client
from app.models import Base
from app.router import router as api_router
from app.utils import create_users
import time
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    await redis_client.connect()
    await create_users()
    yield

    await redis_client.disconnect()

app = FastAPI(lifespan=lifespan)

app.include_router(api_router)

@app.middleware("http")
async def performance_middleware(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    
    return response






