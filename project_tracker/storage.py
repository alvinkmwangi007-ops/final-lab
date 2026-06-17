from __future__ import annotations
import json
from pathlib import Path
from typing import Dict, List, Optional

from .models import Project, Task, User

DEFAULT_DATA_FILE = Path("data.json")

class Storage:
    def __init__(self, path: Optional[Path] = None):
        self.path = path or DEFAULT_DATA_FILE
        self.users: Dict[str, User] = {}
        self.projects: Dict[int, Project] = {}
        self.next_project_id = 1
        self.next_task_id = 1
        self.load()

    def load(self) -> None:
        if not self.path.exists():
            self.save()
            return

        with self.path.open("r", encoding="utf-8") as handle:
            data = json.load(handle)

        self.users = {name: User.from_dict(user_data) for name, user_data in data.get("users", {}).items()}
        self.projects = {int(pid): Project.from_dict(project_data) for pid, project_data in data.get("projects", {}).items()}
        self.next_project_id = data.get("next_project_id", max(self.projects.keys(), default=0) + 1)
        self.next_task_id = data.get("next_task_id", self._compute_next_task_id())

    def save(self) -> None:
        data = {
            "users": {name: user.to_dict() for name, user in self.users.items()},
            "projects": {str(pid): project.to_dict() for pid, project in self.projects.items()},
            "next_project_id": self.next_project_id,
            "next_task_id": self.next_task_id,
        }
        with self.path.open("w", encoding="utf-8") as handle:
            json.dump(data, handle, indent=2)

    def _compute_next_task_id(self) -> int:
        highest = 0
        for project in self.projects.values():
            for task in project.tasks:
                highest = max(highest, task.id)
        return highest + 1

    def add_user(self, name: str) -> User:
        if name in self.users:
            raise ValueError(f"User '{name}' already exists.")
        user = User(name=name)
        self.users[name] = user
        self.save()
        return user

    def list_users(self) -> List[User]:
        return list(self.users.values())

    def add_project(self, user_name: str, title: str, description: str = "") -> Project:
        user = self.users.get(user_name)
        if user is None:
            raise ValueError(f"User '{user_name}' does not exist.")
        project = Project(id=self.next_project_id, title=title, owner=user_name, description=description)
        self.next_project_id += 1
        self.projects[project.id] = project
        user.projects.append(project.id)
        self.save()
        return project

    def list_projects(self, owner: Optional[str] = None) -> List[Project]:
        if owner:
            return [project for project in self.projects.values() if project.owner == owner]
        return list(self.projects.values())

    def find_project(self, title: str) -> Project:
        project = next((project for project in self.projects.values() if project.title == title), None)
        if project is None:
            raise ValueError(f"Project '{title}' not found.")
        return project

    def add_task(self, project_title: str, title: str, due_date: Optional[str] = None, contributors: Optional[List[str]] = None) -> Task:
        project = self.find_project(project_title)
        from dateutil.parser import parse

        parsed_date = None
        if due_date:
            parsed_date = parse(due_date).date()
        contributors = contributors or []
        for contributor in contributors:
            if contributor not in self.users:
                raise ValueError(f"Contributor '{contributor}' is not a registered user.")
        task = Task(id=self.next_task_id, title=title, due_date=parsed_date, contributors=contributors)
        self.next_task_id += 1
        project.add_task(task)
        self.save()
        return task

    def list_tasks(self, project_title: str) -> List[Task]:
        project = self.find_project(project_title)
        return project.tasks

    def complete_task(self, project_title: str, task_id: int) -> Task:
        project = self.find_project(project_title)
        task = project.get_task(task_id)
        if task is None:
            raise ValueError(f"Task with id {task_id} not found in project '{project_title}'.")
        task.completed = True
        self.save()
        return task

    def assign_task(self, project_title: str, task_id: int, contributors: List[str]) -> Task:
        project = self.find_project(project_title)
        task = project.get_task(task_id)
        if task is None:
            raise ValueError(f"Task with id {task_id} not found in project '{project_title}'.")
        for contributor in contributors:
            if contributor not in self.users:
                raise ValueError(f"Contributor '{contributor}' is not a registered user.")
        task.contributors = list(dict.fromkeys(task.contributors + contributors))
        self.save()
        return task
