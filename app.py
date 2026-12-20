import redis
from flask import Flask

app = Flask(__name__)
cache = redis.Redis(host="redis", port=6379, decode_responses=True)

@app.route("/")
def home():
    visitors = cache.incr("visitors")
    tasks = cache.get("background_tasks") or "0"

    return f"""
    <h1>Welcome to Dipa's Docker Project!</h1>
    <h2>Visitors: {visitors}</h2>
    <h2>Background tasks completed: {tasks}</h2>
    <p>Running with Docker Compose!</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
