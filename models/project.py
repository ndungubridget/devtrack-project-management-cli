
from datetime import date


class Project:
    """Represent a project managed by a DevTrack user."""

    _next_id = 1

    def __init__(
        self,
        title,
        description,
        due_date,
        owner_id,
        project_id=None
    ):
        """Initialize a project with validated details."""
        self.title = title
        self.description = description
        self.due_date = due_date

        if project_id is None:
            self.id = Project._next_id
            Project._next_id += 1
        else:
            self.id = int(project_id)
            Project._next_id = max(Project._next_id, self.id + 1)

        self.owner_id = int(owner_id)
        self._tasks = []
        self._task_ids = []

    @property
    def title(self):
        """Return the project title."""
        return self._title

    @title.setter
    def title(self, value):
        """Validate and update the project title."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Project title cannot be empty.")

        self._title = value.strip()

    @property
    def description(self):
        """Return the project description."""
        return self._description

    @description.setter
    def description(self, value):
        """Validate and update the project description."""
        if not isinstance(value, str):
            raise ValueError("Description must be text.")

        self._description = value.strip()

    @property
    def due_date(self):
        """Return the project due date."""
        return self._due_date

    @due_date.setter
    def due_date(self, value):
        """Validate and update the project due date."""
        if not isinstance(value, str):
            raise ValueError("Due date must be text in YYYY-MM-DD format.")

        try:
            date.fromisoformat(value)
        except ValueError:
            raise ValueError("Due date must use YYYY-MM-DD format.")

        self._due_date = value

    @property
    def tasks(self):
        """Return a copy of the project's tasks."""
        return self._tasks.copy()

    @property
    def task_ids(self):
        """Return the IDs of tasks belonging to this project."""
        return self._task_ids.copy()

    def add_task(self, task):
        """Add a task to the project."""
        if task.id in self._task_ids:
            raise ValueError("This task already belongs to the project.")

        self._tasks.append(task)
        self._task_ids.append(task.id)

    def to_dict(self):
        """Convert the project into a dictionary for JSON storage."""
        task_ids = [task.id for task in self._tasks]

        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "owner_id": self.owner_id,
            "task_ids": task_ids or self._task_ids
        }

    @classmethod
    def from_dict(cls, data):
        """Create a Project object from a dictionary."""
        project = cls(
            title=data["title"],
            description=data["description"],
            due_date=data["due_date"],
            owner_id=data["owner_id"],
            project_id=data["id"]
        )

        project._task_ids = [
            int(task_id)
            for task_id in data.get("task_ids", [])
        ]

        return project

    def __str__(self):
        """Return a readable representation of the project."""
        return (
            f"Project #{self.id}: {self.title} "
            f"(Due: {self.due_date})"
        )
