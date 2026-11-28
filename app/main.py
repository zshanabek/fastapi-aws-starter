import os

import psycopg
from fastapi import FastAPI, HTTPException

app = FastAPI(title="FastAPI AWS Starter")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/db-health")
def db_health():
    try:
        with psycopg.connect(
            os.environ["DATABASE_URL"],
            connect_timeout=3,
        ) as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1")
                cur.fetchone()

        return {"database": "connected"}

    except psycopg.Error:
        raise HTTPException(
            status_code=503,
            detail="Database unavailable",
        )
