import pytest
from app.db import get_conn
from app.tasks import EmailTask

@pytest.fixture
def sample_task():
    return EmailTask(task_id=999)

@pytest.fixture
def db_connection():
    with get_conn() as conn:
        yield conn