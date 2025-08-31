import os
import json
import redis.asyncio as redis
from dotenv import load_dotenv
load_dotenv()


class RedisClient:
    def __init__(self):
        self.redis = None
    
    async def connect(self):
        try:
            self.redis = redis.Redis(
                host=os.getenv("REDIS_HOST", "localhost"),
                port=int(os.getenv("REDIS_PORT", 6379)),
                db=0,
                decode_responses=True
            )
            await self.redis.ping()
        except Exception as e:
            print(e)
            raise
    
    async def disconnect(self):
        if self.redis:
            await self.redis.close()
    
    async def set_cache(self, key: str, value: any, ttl: int = 3600):
        try:
            if isinstance(value, (dict, list)):
                value = json.dumps(value, ensure_ascii=False)
            await self.redis.setex(key, ttl, value)
        except Exception as e:
            print(e)
            raise
    
    async def get_cache(self, key: str):
        try:
            value = await self.redis.get(key)
            if value is None:
                return None
            
            try:
                return json.loads(value)
            except (json.JSONDecodeError, TypeError):
                return value
        except Exception as e:
            print(e)
            return None
    
    async def delete_cache(self, key: str):
        try:
            result = await self.redis.delete(key)
            return result
        except Exception as e:
            print(e)
            return 0
    
    async def get_stats(self):
        try:
            info = await self.redis.info()
            return {
                "redis_version": info.get("redis_version"),
                "connected_clients": info.get("connected_clients"),
                "used_memory_human": info.get("used_memory_human"),
                "total_keys": await self.redis.dbsize(),
                "uptime_in_seconds": info.get("uptime_in_seconds")
            }
        except Exception as e:
            print(e)
            return None
