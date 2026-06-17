from datetime import date
from typing import Optional

from rich.console import Console
from rich.table import Table

console = Console()

def format_date(value: Optional[date]) -> str:
    return value.isoformat() if value else "-"

def print_users(users):
    table = Table(title="Users")
    table.add_column("Name", style="cyan")
    table.add_column("Projects", justify="right")
    for user in users:
        table.add_row(user.name, str(len(user.projects)))
    console.print(table)

def print_projects(projects):
    table = Table(title="Projects")
    table.add_column("ID", style="green")
    table.add_column("Title", style="cyan")
    table.add_column("Owner", style="magenta")
    table.add_column("Tasks", justify="right")
    table.add_column("Description", style="white")
    for project in projects:
        table.add_row(str(project.id), project.title, project.owner, str(len(project.tasks)), project.description)
    console.print(table)

def print_tasks(tasks):
    table = Table(title="Tasks")
    table.add_column("ID", style="green")
    table.add_column("Title", style="cyan")
    table.add_column("Completed", style="magenta")
    table.add_column("Due Date", style="yellow")
    table.add_column("Contributors", style="white")
    for task in tasks:
        table.add_row(
            str(task.id),
            task.title,
            "✅" if task.completed else "❌",
            format_date(task.due_date),
            ", ".join(task.contributors) if task.contributors else "-",
        )
    console.print(table)
