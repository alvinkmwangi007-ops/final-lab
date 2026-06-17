from __future__ import annotations
from dataclasses import dataclass, field
from datetime import date
from typing import List, Optional

@dataclass
class Task:
    id: int
    title: str
    completed: bool = False
    due_date: Optional[date] = None
    contributors: List[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "completed": self.completed,
            "due_date": self.due_date.isoformat() if self.due_date else None,
            "contributors": self.contributors,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        due_date = None
        if data.get("due_date"):
            from dateutil.parser import parse

            due_date = parse(data["due_date"]).date()
        return cls(
            id=data["id"],
            title=data["title"],
            completed=data.get("completed", False),
            due_date=due_date,
            contributors=data.get("contributors", []),
        )

@dataclass
class Project:
    id: int
    title: str
    owner: str
    description: str = ""
    tasks: List[Task] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "owner": self.owner,
            "description": self.description,
            "tasks": [task.to_dict() for task in self.tasks],
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Project":
        return cls(
            id=data["id"],
            title=data["title"],
            owner=data["owner"],
            description=data.get("description", ""),
            tasks=[Task.from_dict(task_data) for task_data in data.get("tasks", [])],
        )

    def add_task(self, task: Task) -> None:
        self.tasks.append(task)

    def get_task(self, task_id: int) -> Optional[Task]:
        return next((task for task in self.tasks if task.id == task_id), None)

@dataclass
class User:
    name: str
    projects: List[int] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {"name": self.name, "projects": self.projects}

    @classmethod
    def from_dict(cls, data: dict) -> "User":
        return cls(name=data["name"], projects=data.get("projects", []))
