
from models.person import Person


class User(Person):
    """Represent a DevTrack user who manages projects."""

    _next_id = 1

    def __init__(self, name, email, user_id=None):
        """Initialize a user with a unique ID and personal details."""
        super().__init__(name, email)

        if user_id is None:
            self.id = User._next_id
            User._next_id += 1
        else:
            self.id = int(user_id)
            User._next_id = max(User._next_id, self.id + 1)

        self._projects = []

    @property
    def projects(self):
        """Return the projects belonging to this user."""
        return self._projects.copy()

    def add_project(self, project):
        """Add a project to this user's project collection."""
        if project in self._projects:
            raise ValueError("This project is already assigned to the user.")

        self._projects.append(project)

    def to_dict(self):
        """Convert the user into a dictionary for JSON storage."""
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "project_ids": [
                project.id for project in self._projects
            ]
        }

    @classmethod
    def from_dict(cls, data):
        """Create a User object from a dictionary."""
        return cls(
            name=data["name"],
            email=data["email"],
            user_id=data["id"]
        )

    def __str__(self):
        """Return a readable representation of the user."""
        return f"User #{self.id}: {self.name} ({self.email})"
