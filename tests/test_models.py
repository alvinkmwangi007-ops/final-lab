from datetime import date

from project_tracker.models import Project, Task, User


def test_task_to_from_dict():
    task = Task(id=1, title="Example", completed=False, due_date=date(2026, 6, 30), contributors=["Alex"])
    data = task.to_dict()
    assert data["title"] == "Example"
    restored = Task.from_dict(data)
    assert restored.title == task.title
    assert restored.due_date == task.due_date
    assert restored.contributors == task.contributors


def test_project_with_task_roundtrip():
    project = Project(id=1, title="CLI Tool", owner="Alex", description="Example")
    project.add_task(Task(id=1, title="Implement feature"))
    data = project.to_dict()
    restored = Project.from_dict(data)
    assert restored.title == project.title
    assert restored.owner == project.owner
    assert len(restored.tasks) == 1


def test_user_to_from_dict():
    user = User(name="Alex", projects=[1, 2])
    data = user.to_dict()
    restored = User.from_dict(data)
    assert restored.name == user.name
    assert restored.projects == user.projects
