from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db import get_db, redis_client
from app.models import UserDB
from app.schemas import User



router = APIRouter()

@router.get("/ai/developers")
async def get_ai_developers(db: AsyncSession = Depends(get_db)):
    cache_key = "ai_developers"
    
    cached_data = await redis_client.get_cache(cache_key)
    if cached_data:
        return JSONResponse(content=cached_data)
    
    result = await db.execute(select(UserDB).where(UserDB.profession == "AI Developer"))
    users = result.scalars().all()
    
    users_data = [User.from_orm(user).dict() for user in users]
    
    await redis_client.set_cache(cache_key, users_data, ttl=300)
    return JSONResponse(content=users_data)



@router.get("/web/developers")
async def get_web_developers(db: AsyncSession = Depends(get_db)):
    cache_key = "web_developers"
    
    cached_data = await redis_client.get_cache(cache_key)
    if cached_data:
        return JSONResponse(content=cached_data)
    
    result = await db.execute(select(UserDB).where(UserDB.profession == "Web Developer"))
    users = result.scalars().all()
    
    users_data = [User.from_orm(user).dict() for user in users]

    await redis_client.set_cache(cache_key, users_data, ttl=300)
    return JSONResponse(content=users_data)