import os

import psycopg
import redis
from fastapi import FastAPI, Response

app = FastAPI(title="Shortly")

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://app:app@localhost:5432/app")


@app.get("/healthz")
def healthz():
    """Чи живий сам процес. Нічого зовнішнього не перевіряє."""
    return {"status": "ok"}


@app.get("/readyz")
def readyz(response: Response):
    """Чи готовий приймати трафік: доступні Redis і Postgres."""
    try:
        redis.from_url(REDIS_URL, socket_timeout=2).ping()
        with psycopg.connect(DATABASE_URL, connect_timeout=2) as conn:
            conn.execute("SELECT 1")
    except (redis.RedisError, psycopg.Error) as exc:
        response.status_code = 503
        return {"status": "not ready", "error": str(exc)}
    return {"status": "ready"}


@app.get("/")
def index():
    hits = redis.from_url(REDIS_URL).incr("hits")
    return {"message": "hello from shortly", "hits": hits}

