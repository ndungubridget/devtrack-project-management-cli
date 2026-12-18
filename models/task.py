
class Task:
    """Represent a task within a DevTrack project."""

    _next_id = 1
    VALID_STATUSES = ["Pending", "In Progress", "Completed"]
    VALID_PRIORITIES = ["Low", "Medium", "High"]

    def __init__(
        self,
        title,
        project_id,
        assigned_to=None,
        status="Pending",
        priority="Medium",
        task_id=None
    ):
        """Initialize a task with its project and contributors."""
        self.title = title
        self.project_id = int(project_id)
        self.assigned_to = assigned_to if assigned_to is not None else []
        self.status = status
        self.priority = priority

        if task_id is None:
            self.id = Task._next_id
            Task._next_id += 1
        else:
            self.id = int(task_id)
            Task._next_id = max(Task._next_id, self.id + 1)

    @property
    def title(self):
        """Return the task title."""
        return self._title

    @title.setter
    def title(self, value):
        """Validate and update the task title."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Task title cannot be empty.")

        self._title = value.strip()

    @property
    def status(self):
        """Return the task status."""
        return self._status

    @status.setter
    def status(self, value):
        """Validate and update the task status."""
        if not isinstance(value, str) or value not in self.VALID_STATUSES:
            raise ValueError("Invalid task status.")

        self._status = value

    @property
    def priority(self):
        """Return the task priority."""
        return self._priority

    @priority.setter
    def priority(self, value):
        """Validate and update the task priority."""
        if not isinstance(value, str) or value not in self.VALID_PRIORITIES:
            raise ValueError("Invalid task priority.")

        self._priority = value

    @property
    def assigned_to(self):
        """Return the contributor IDs assigned to this task."""
        return self._assigned_to.copy()

    @assigned_to.setter
    def assigned_to(self, user_ids):
        """Validate and update the task contributors."""
        if not isinstance(user_ids, list):
            raise ValueError("Contributors must be provided as a list.")

        try:
            user_ids = [int(user_id) for user_id in user_ids]
        except (TypeError, ValueError):
            raise ValueError("Contributor IDs must be numbers.")

        if len(user_ids) != len(set(user_ids)):
            raise ValueError("A contributor cannot be assigned twice.")

        self._assigned_to = user_ids

    def assign_contributor(self, user_id):
        """Assign a user to this task."""
        try:
            user_id = int(user_id)
        except (TypeError, ValueError):
            raise ValueError("Contributor ID must be a number.")

        if user_id in self._assigned_to:
            raise ValueError("This contributor is already assigned.")

        self._assigned_to.append(user_id)

    def remove_contributor(self, user_id):
        """Remove a contributor from this task."""
        try:
            user_id = int(user_id)
        except (TypeError, ValueError):
            raise ValueError("Contributor ID must be a number.")

        if user_id not in self._assigned_to:
            raise ValueError("This contributor is not assigned.")

        self._assigned_to.remove(user_id)

    def complete(self):
        """Mark the task as completed."""
        self.status = "Completed"

    def to_dict(self):
        """Convert the task into a dictionary for JSON storage."""
        return {
            "id": self.id,
            "title": self.title,
            "project_id": self.project_id,
            "assigned_to": self.assigned_to,
            "status": self.status,
            "priority": self.priority
        }

    @classmethod
    def from_dict(cls, data):
        """Create a Task object from a dictionary."""
        return cls(
            title=data["title"],
            project_id=data["project_id"],
            assigned_to=data.get("assigned_to", []),
            status=data.get("status", "Pending"),
            priority=data.get("priority", "Medium"),
            task_id=data["id"]
        )

    def __str__(self):
        """Return a readable representation of the task."""
        return (
            f"Task #{self.id}: {self.title} | "
            f"Status: {self.status} | Priority: {self.priority}"
        )
