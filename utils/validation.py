
def validate_unique_email(email, users):
    """Check whether an email address is already registered."""
    for user in users:
        if user["email"].lower() == email.lower():
            raise ValueError("A user with this email already exists.")

    return True


def find_user_by_name(name, users):
    """Find a user by name without considering letter case."""
    for user in users:
        if user["name"].lower() == name.lower():
            return user

    raise ValueError(f"User '{name}' was not found.")


def find_project_by_title(title, projects):
    """Find a project by title without considering letter case."""
    for project in projects:
        if project["title"].lower() == title.lower():
            return project

    raise ValueError(f"Project '{title}' was not found.")


def find_task_by_id(task_id, tasks):
    """Find a task using its unique ID."""
    for task in tasks:
        if task["id"] == task_id:
            return task

    raise ValueError(f"Task with ID {task_id} was not found.")


def validate_contributors(user_ids, users):
    """Check that every assigned contributor exists."""
    existing_ids = {user["id"] for user in users}

    for user_id in user_ids:
        if user_id not in existing_ids:
            raise ValueError(f"User ID {user_id} does not exist.")

    return True
