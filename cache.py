import redis
import json
from app.config import REDIS_URL

redis_client = redis.Redis.from_url(REDIS_URL)


def get_cache(key: str):
    data = redis_client.get(key)
    if data:
        return json.loads(data)
    return None


def set_cache(key: str, value: dict, expire_seconds: int):
    redis_client.setex(key, expire_seconds, json.dumps(value))
