import itertools

from app.tasks import EmailTask

counter = itertools.count(1)


class TaskFactory:
    @staticmethod
    def create(task_type: str):
        task_id = next(counter)

        if task_type == "email":
            return EmailTask(task_id)

        raise ValueError("Unknown task type")
