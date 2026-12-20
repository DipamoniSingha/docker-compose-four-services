import time
import redis

cache = redis.Redis(host="redis", port=6379)

while True:
    count = cache.incr("background_tasks")
    print(f"Background task completed: {count}", flush=True)
    time.sleep(10)
