def test_task_execution(sample_task):
    assert sample_task.status == "pending"
    sample_task.execute()
    assert sample_task.status == "done"