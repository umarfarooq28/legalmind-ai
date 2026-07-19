import redis
import hashlib
import json


import os
from dotenv import load_dotenv

load_dotenv()


redis_url = os.getenv("REDIS_URL")
redis_client = redis.Redis.from_url(redis_url, 
                                    decode_responses=True)

redis_client.flushdb()

cache_expiration_time = 3600  # Cache expiration time in seconds (1 hour)


def make_cache_key(question: str, top_k: int) -> str:
    """ 
    Generate a unique cache key based on the question and top_k value.
    """
    raw = f"{question.lower().strip()}_{top_k}"

    return hashlib.md5(raw.encode()).hexdigest()


def get_cache_answerL(question: str, top_k: int):
    """Retrieve cached answer from Redis if available."""
    cache_key = make_cache_key(question, top_k)
    cached_answer = redis_client.get(cache_key)

    if cached_answer:
        print(f"[Redis] Cache hit for question: {question[:50]}")
        return json.loads(cached_answer)  # Convert string back to dict
    else:
        print(f"[Redis] Cache miss for question: {question}")
        return None
    
def set_cache_answer(question: str, top_k: int, answer: dict):

    cahe_key = make_cache_key(question, top_k)

    redis_client.setex(
        cahe_key,
        cache_expiration_time,
        json.dumps(answer)  
    )
    print(f"[Redis] Cached answer for question: {question[:50]} with top_k: {top_k}")

def clear_cache():
    """Clear all cached answers in Redis."""
    redis_client.flushdb()
    print("[Redis] Cache cleared.")



