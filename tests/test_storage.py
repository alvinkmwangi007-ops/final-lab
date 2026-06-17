import json
from pathlib import Path

from project_tracker.storage import Storage

TEST_DATA_FILE = Path("tests_data.json")

import pytest


@pytest.fixture
def temp_data_file(tmp_path):
    return tmp_path / "data.json"

def test_add_and_list_user(temp_data_file):
    storage = Storage(temp_data_file)
    storage.add_user("Alex")
    assert len(storage.list_users()) == 1
    assert storage.list_users()[0].name == "Alex"

def test_add_project_to_user(temp_data_file):
    storage = Storage(temp_data_file)
    storage.add_user("Alex")
    project = storage.add_project("Alex", "CLI Tool", "Test project")
    assert project.title == "CLI Tool"
    assert project.owner == "Alex"
    assert storage.list_projects("Alex")

def test_add_task_and_complete(temp_data_file):
    storage = Storage(temp_data_file)
    storage.add_user("Alex")
    storage.add_project("Alex", "CLI Tool")
    task = storage.add_task("CLI Tool", "Implement add-task", due_date="2026-06-30", contributors=["Alex"])
    assert task.id == 1
    assert not task.completed
    updated = storage.complete_task("CLI Tool", 1)
    assert updated.completed is True

def test_persistence(temp_data_file):
    storage = Storage(temp_data_file)
    storage.add_user("Alex")
    storage.add_project("Alex", "CLI Tool")
    storage.add_task("CLI Tool", "Implement add-task")
    storage.save()

    with temp_data_file.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    assert "users" in data
    assert "projects" in data
    assert data["next_task_id"] == 2
