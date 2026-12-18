
# DevTrack Project Management CLI

## 1. Project Overview

DevTrack is a Python command-line project management system. It helps users organize projects, assign tasks to contributors, monitor progress, and manage project information.

The application uses Object-Oriented Programming (OOP), JSON file storage, and command-line arguments.

## 2. Features

- Register and list users.
- Create projects for registered users.
- Display all projects or projects belonging to a specific user.
- Create tasks within projects.
- Assign multiple contributors to tasks.
- Set task priorities.
- Track task statuses.
- Edit project and task details.
- Mark tasks as completed.
- Store information in JSON files.
- Validate user input and handle errors.
- Record application activities using logging.
- Display information using Rich tables.

## 3. Technologies Used

- Python 3.12
- Object-Oriented Programming
- argparse
- JSON
- Rich
- pytest
- Git and GitHub

## 4. Project Structure

```text
devtrack-project-management-cli/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── models/
│   ├── __init__.py
│   ├── person.py
│   ├── user.py
│   ├── project.py
│   └── task.py
│
├── services/
│   ├── __init__.py
│   ├── user_service.py
│   ├── project_service.py
│   └── task_service.py
│
├── utils/
│   ├── __init__.py
│   ├── storage.py
│   ├── validation.py
│   └── logger.py
│
├── data/
│   ├── users.json
│   ├── projects.json
│   └── tasks.json
│
├── tests/
│   ├── __init__.py
│   ├── test_models.py
│   ├── test_services.py
│   └── test_cli.py
│
└── logs/
```

## 5. Installation and Setup

### Requirements

- Python 3.10 or later
- Git
- uv package manager

### Clone the repository

```bash
git clone https://github.com/ndungubridget/devtrack-project-management-cli.git
cd devtrack-project-management-cli
```

### Create a virtual environment

```bash
uv venv
```

### Activate the environment

Linux and macOS:

```bash
source .venv/bin/activate
```

### Install dependencies

```bash
uv pip install -r requirements.txt
```

## 6. CLI Usage

Run commands from the project directory.

### Add a user

```bash
python3 main.py add-user --name "Bridget" --email "bridget@example.com"
```

### List users

```bash
python3 main.py list-users
```

### Add a project

```bash
python3 main.py add-project --user 1 --title "DevTrack" --description "Project management system" --due-date 2027-01-30
```

### List projects

```bash
python3 main.py list-projects
```

### List projects belonging to a user

```bash
python3 main.py list-projects --user 1
```

### Update a project

```bash
python3 main.py update-project --project 1 --title "Updated DevTrack"
```

### Add a task

```bash
python3 main.py add-task --project 1 --title "Build homepage" --contributors 1 2 --priority High
```

### List tasks

```bash
python3 main.py list-tasks
```

### List tasks belonging to a project

```bash
python3 main.py list-tasks --project 1
```

### Update a task

```bash
python3 main.py update-task --task 1 --title "Build authentication" --status "In Progress" --priority High
```

### Complete a task

```bash
python3 main.py complete-task --task 1
```

### View available commands

```bash
python3 main.py --help
```

## 7. Data Persistence

DevTrack stores application records in JSON files.

- `users.json` stores user information.
- `projects.json` stores project information.
- `tasks.json` stores task information.

The application loads records from these files and saves changes when users create, edit, or complete records.

## 8. Testing

Run the complete test suite:

```bash
python3 -m pytest tests/ -v
```

The tests cover:

- Model creation and validation.
- User registration.
- Project creation and editing.
- Task creation and assignment.
- Task completion.
- JSON persistence.
- CLI argument parsing.

Current test result: 26 tests passed.

## 9. Logging

DevTrack uses Python's logging module to record important application activities.

The log file is:

```text
logs/devtrack.log
```

It records successful operations and selected errors, including missing users and projects.

## 10. Object-Oriented Design

The application uses:

- Inheritance through the Person and User classes.
- Encapsulation through properties and setters.
- Class methods for retrieving and reconstructing records.
- Unique ID counters for users, projects, and tasks.
- Object relationships between users, projects, and tasks.

## 11. Known Limitations

- Data is stored locally in JSON files.
- The application does not currently provide a graphical interface.
- User authentication is not implemented.
- Multiple users do not share data through a remote database.

## 12. Author

Developed as a Python Project Management CLI summative project.

GitHub repository:

https://github.com/ndungubridget/devtrack-project-management-cli

