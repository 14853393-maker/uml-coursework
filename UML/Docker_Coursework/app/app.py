import os
from flask import Flask, jsonify
import psycopg
import redis

app = Flask(__name__)

@app.get("/health")
def health():
    return jsonify(status="ok", service="backend")

@app.get("/")
def index():
    try:
        with psycopg.connect(host="db", dbname=os.getenv("POSTGRES_DB", "coursework"),
            user=os.getenv("POSTGRES_USER", "student"),
            password=os.getenv("POSTGRES_PASSWORD", "studentpass"),
            connect_timeout=3) as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1")
                cur.fetchone()
        db_status = "connected"
    except Exception as exc:
        db_status = f"unavailable: {type(exc).__name__}"
    try:
        cache = redis.Redis(host="redis", port=6379, socket_connect_timeout=2)
        cache.set("status", "ok", ex=60)
        redis_status = "connected" if cache.get("status") else "unavailable"
    except Exception as exc:
        redis_status = f"unavailable: {type(exc).__name__}"
    return jsonify(message="Hello from Flask Backend!", database=db_status, redis=redis_status)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
