
from models.task import Task
from models.project import Project
from utils.storage import load_data, save_data
from utils.validation import validate_contributors
from utils.logger import logger


class TaskService:
    """Manage task creation, assignment, editing, and storage."""

    FILE_NAME = "tasks.json"
    PROJECT_FILE = "projects.json"
    USER_FILE = "users.json"

    @classmethod
    def get_all_tasks(cls):
        """Retrieve all tasks from JSON storage."""
        records = load_data(cls.FILE_NAME)
        return [Task.from_dict(record) for record in records]

    @classmethod
    def add_task(cls, project_id, title, assigned_to=None, priority="Medium"):
        """Create a task and assign it to an existing project."""
        project_id = int(project_id)
        assigned_to = assigned_to or []

        project_records = load_data(cls.PROJECT_FILE)
        projects = [
            Project.from_dict(record)
            for record in project_records
        ]

        users = load_data(cls.USER_FILE)
        tasks = cls.get_all_tasks()

        project = next(
            (item for item in projects if item.id == project_id),
            None
        )

        if project is None:
            logger.warning(
                "Task creation failed. Project ID %s not found",
                project_id
            )
            raise ValueError(
                f"Project with ID {project_id} was not found."
            )

        validate_contributors(assigned_to, users)

        new_task = Task(
            title=title,
            project_id=project_id,
            assigned_to=assigned_to,
            priority=priority
        )

        project.add_task(new_task)
        tasks.append(new_task)

        save_data(
            cls.FILE_NAME,
            [task.to_dict() for task in tasks]
        )

        save_data(
            cls.PROJECT_FILE,
            [item.to_dict() for item in projects]
        )

        logger.info(
            "Created task ID %s in project ID %s",
            new_task.id,
            project_id
        )

        return new_task

    @classmethod
    def get_project_tasks(cls, project_id):
        """Retrieve all tasks belonging to a project."""
        tasks = cls.get_all_tasks()

        return [
            task for task in tasks
            if task.project_id == int(project_id)
        ]

    @classmethod
    def find_task(cls, task_id):
        """Find a task using its unique ID."""
        tasks = cls.get_all_tasks()

        for task in tasks:
            if task.id == int(task_id):
                return task

        logger.warning("Task ID %s was not found", task_id)

        raise ValueError(
            f"Task with ID {task_id} was not found."
        )

    @classmethod
    def complete_task(cls, task_id):
        """Mark a task as completed and save the change."""
        tasks = cls.get_all_tasks()

        task = next(
            (item for item in tasks if item.id == int(task_id)),
            None
        )

        if task is None:
            logger.warning("Task ID %s was not found", task_id)
            raise ValueError(
                f"Task with ID {task_id} was not found."
            )

        task.complete()

        save_data(
            cls.FILE_NAME,
            [item.to_dict() for item in tasks]
        )

        logger.info("Completed task ID %s", task_id)

        return task

    @classmethod
    def update_task(
        cls,
        task_id,
        title=None,
        status=None,
        priority=None,
        assigned_to=None
    ):
        """Update task details and persist the changes."""
        tasks = cls.get_all_tasks()

        task = next(
            (item for item in tasks if item.id == int(task_id)),
            None
        )

        if task is None:
            logger.warning("Task ID %s was not found", task_id)
            raise ValueError(
                f"Task with ID {task_id} was not found."
            )

        if title is not None:
            task.title = title

        if status is not None:
            task.status = status

        if priority is not None:
            task.priority = priority

        if assigned_to is not None:
            users = load_data(cls.USER_FILE)
            validate_contributors(assigned_to, users)
            task.assigned_to = assigned_to

        save_data(
            cls.FILE_NAME,
            [item.to_dict() for item in tasks]
        )

        logger.info("Updated task ID %s", task_id)

        return task
