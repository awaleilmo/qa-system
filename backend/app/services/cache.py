import redis 
import json
from app.core.config import settings

class CacheService:
    def __init__(self):
        try:
            self.client = redis.Redis(
                host=settings.REDIS_HOST,
                port=settings.REDIS_PORT,
                db=0,
                decode_responses=True
            )
        except Exception as e:
            self.client = None
    
    def get_cache(self, key: str):
        if self.client:
            data = self.client.get(key)
            return json.loads(data) if data else None
        return None
    
    def set_cache(self, key: str, value: dict, ttl: int = 3600):
        if self.client:
            self.client.setex(key, ttl, json.dumps(value))
    
cache_service = CacheService()