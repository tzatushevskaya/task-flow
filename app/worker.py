import redis
from app.factory import TaskFactory
from app.db import save_task

r = redis.Redis(host="redis", port=6379)


def worker():
    while True:
        _, task_id = r.blpop("task_queue")

        task = TaskFactory.create("email")
        task.id = int(task_id)

        task.execute()
        save_task(task)

        print(f"Processed {task.id}")


if __name__ == "__main__":
    worker()
