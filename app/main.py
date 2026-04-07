"""
main.py

FastAPI entrypoint exposing REST endpoints for task management.

Improvements over initial version:
- Uses async Redis client (aioredis) instead of blocking redis-py
- Adds proper error handling
- Introduces response models
- Avoids silent failures
- Prepares ground for scalability and observability

Concepts covered:
- Async I/O (FastAPI + Redis)
- Pydantic request/response models
- Queue-based architecture (producer role)
- Clean API design
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import redis.asyncio as redis  # ✅ async Redis client

from app.factory import TaskFactory
from app.db import save_task, get_task

app = FastAPI()

# Create Redis client (async)
# In production: use env vars + connection pool tuning
redis_client = redis.Redis(host="redis", port=6379, decode_responses=True)


# =========================
# REQUEST / RESPONSE MODELS
# =========================

class TaskRequest(BaseModel):
    """
    Incoming request for task creation.

    Theme:
    - Input validation
    """
    type: str


class TaskResponse(BaseModel):
    """
    Response after task creation.

    Theme:
    - Explicit API contracts (important for large systems)
    """
    task_id: int


# =========================
# ROUTES
# =========================

@app.post("/tasks", response_model=TaskResponse)
async def create_task(req: TaskRequest):
    """
    Create a new task.

    Flow:
    1. Validate task type via Factory
    2. Persist task in PostgreSQL
    3. Push task ID to Redis queue

    Improvements:
    - Proper exception handling
    - Async Redis usage
    - Clear API response schema

    Themes:
    - Factory Pattern
    - Async architecture
    - Queue-based decoupling
    """

    try:
        # Factory may raise error for unknown types
        task = TaskFactory.create(req.type)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    try:
        save_task(task)
    except Exception as e:
        # DB failure → critical
        raise HTTPException(status_code=500, detail="Failed to save task")

    try:
        # Push to Redis queue (non-blocking)
        await redis_client.rpush("task_queue", task.id)
    except Exception:
        # Queue failure → system inconsistency risk
        raise HTTPException(status_code=500, detail="Failed to enqueue task")

    return TaskResponse(task_id=task.id)


@app.get("/tasks/{task_id}")
async def get_status(task_id: int):
    """
    Retrieve task status.

    Improvements:
    - Handles missing task
    - Avoids leaking internal errors

    Possible extensions:
    - Add Redis cache (read-through)
    - Add response model
    """

    try:
        task = get_task(task_id)
    except Exception:
        raise HTTPException(status_code=500, detail="Database error")

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    return task