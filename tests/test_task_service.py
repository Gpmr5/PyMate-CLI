from services.task_service import TaskManager


def test_add_task(tmp_path, monkeypatch):
    import services.task_service as task_module

    monkeypatch.setattr(
        task_module,
        "TASKS_FILE",
        tmp_path / "tasks.json"
    )

    manager = task_module.TaskManager()

    manager.addTask("Learn Python")

    assert len(manager.tasks) == 1
    assert manager.tasks[0].title == "Learn Python"