import argparse
from pathlib import Path
import sys

from .storage import Storage
from .utils import console, print_projects, print_tasks, print_users

DATA_FILE = Path("data.json")

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Project Tracker CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    user_parser = subparsers.add_parser("add-user", help="Create a new user")
    user_parser.add_argument("--name", required=True, help="Name of the user")

    subparsers.add_parser("list-users", help="List all users")

    project_parser = subparsers.add_parser("add-project", help="Create a new project")
    project_parser.add_argument("--user", required=True, help="User who owns the project")
    project_parser.add_argument("--title", required=True, help="Project title")
    project_parser.add_argument("--description", default="", help="Project description")

    list_projects = subparsers.add_parser("list-projects", help="List all projects")
    list_projects.add_argument("--user", help="Filter projects by user name")

    search_projects = subparsers.add_parser("search-projects", help="Search projects for a user")
    search_projects.add_argument("--user", required=True, help="User name to search projects for")

    task_parser = subparsers.add_parser("add-task", help="Add a task to a project")
    task_parser.add_argument("--project", required=True, help="Project title")
    task_parser.add_argument("--title", required=True, help="Task title")
    task_parser.add_argument("--due-date", help="Due date in YYYY-MM-DD format")
    task_parser.add_argument("--contributors", help="Comma-separated contributor names")

    list_tasks = subparsers.add_parser("list-tasks", help="List tasks for a project")
    list_tasks.add_argument("--project", required=True, help="Project title")

    complete_task = subparsers.add_parser("complete-task", help="Mark a task complete")
    complete_task.add_argument("--project", required=True, help="Project title")
    complete_task.add_argument("--task", type=int, required=True, help="Task ID")

    assign_task = subparsers.add_parser("assign-task", help="Assign contributors to a task")
    assign_task.add_argument("--project", required=True, help="Project title")
    assign_task.add_argument("--task", type=int, required=True, help="Task ID")
    assign_task.add_argument("--contributors", required=True, help="Comma-separated contributor names")

    return parser


def parse_contributors(value: str):
    return [name.strip() for name in value.split(",") if name.strip()]


def run(args=None):
    parser = build_parser()
    parsed = parser.parse_args(args=args)
    storage = Storage(DATA_FILE)

    try:
        if parsed.command == "add-user":
            user = storage.add_user(parsed.name)
            console.print(f"Created user: [bold green]{user.name}[/]")

        elif parsed.command == "list-users":
            users = storage.list_users()
            if users:
                print_users(users)
            else:
                console.print("No users available.")

        elif parsed.command == "add-project":
            project = storage.add_project(parsed.user, parsed.title, parsed.description)
            console.print(f"Added project: [bold green]{project.title}[/] for user [bold blue]{project.owner}[/]")

        elif parsed.command == "list-projects":
            projects = storage.list_projects(parsed.user)
            if projects:
                print_projects(projects)
            else:
                console.print("No projects found.")

        elif parsed.command == "search-projects":
            projects = storage.list_projects(parsed.user)
            if projects:
                print_projects(projects)
            else:
                console.print(f"No projects found for user [bold blue]{parsed.user}[/].")

        elif parsed.command == "add-task":
            contributors = parse_contributors(parsed.contributors) if parsed.contributors else []
            task = storage.add_task(parsed.project, parsed.title, parsed.due_date, contributors)
            console.print(f"Added task [bold green]{task.title}[/] to project [bold blue]{parsed.project}[/] with id {task.id}")

        elif parsed.command == "list-tasks":
            tasks = storage.list_tasks(parsed.project)
            if tasks:
                print_tasks(tasks)
            else:
                console.print("No tasks found for this project.")

        elif parsed.command == "complete-task":
            task = storage.complete_task(parsed.project, parsed.task)
            console.print(f"Marked task [bold green]{task.title}[/] complete.")

        elif parsed.command == "assign-task":
            contributors = parse_contributors(parsed.contributors)
            task = storage.assign_task(parsed.project, parsed.task, contributors)
            console.print(f"Assigned contributors to task [bold green]{task.title}[/]: [yellow]{', '.join(task.contributors)}[/]")

    except Exception as exc:
        console.print(f"[bold red]Error:[/] {exc}")
        sys.exit(1)


if __name__ == "__main__":
    run()
