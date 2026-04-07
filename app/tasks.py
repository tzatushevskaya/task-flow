import time


class BaseTask:
    def __init__(self, task_id):
        self.id = task_id
        self.status = "pending"

    def execute(self):
        raise NotImplementedError


class LoggingMixin:
    def log(self):
        print(f"Executing task {self.id}")


class EmailTask(LoggingMixin, BaseTask):  # MRO demo
    def execute(self):
        self.log()
        time.sleep(2)
        self.status = "done"
