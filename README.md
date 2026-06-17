# Project Tracker CLI

A Python command-line project management tool for managing users, projects, and tasks.

## Features

- Create and list users
- Add projects to users
- Add tasks to projects
- Mark tasks as complete
- Search projects by user or title
- Persist data to local JSON file (`data.json`)
- Pretty CLI output using `rich`

## Setup

1. Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the CLI from the project root:

```bash
python -m project_tracker.cli <command> [options]
```

### Commands

- `add-user --name NAME`
- `list-users`
- `add-project --user USER --title TITLE --description DESCRIPTION`
- `list-projects [--user USER]`
- `search-projects --user USER`
- `add-task --project PROJECT --title TITLE [--due-date YYYY-MM-DD] [--contributors USER1,USER2]`
- `list-tasks --project PROJECT`
- `complete-task --project PROJECT --task TASK_ID`
- `assign-task --project PROJECT --task TASK_ID --contributors USER1,USER2`

### Examples

```bash
python -m project_tracker.cli add-user --name "Alex"
python -m project_tracker.cli add-project --user "Alex" --title "CLI Tool" --description "Build command UI"
python -m project_tracker.cli add-task --project "CLI Tool" --title "Implement add-task" --due-date 2026-06-30 --contributors Alex
python -m project_tracker.cli list-projects --user "Alex"
python -m project_tracker.cli complete-task --project "CLI Tool" --task 1
```

## Data

Data is stored in `data.json` at the repository root. If the file does not exist, it is created automatically.

## Testing

Run tests with:

```bash
pytest
```
