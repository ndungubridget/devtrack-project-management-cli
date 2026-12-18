
from models.project import Project
from models.user import User
from utils.storage import load_data, save_data
from utils.logger import logger


class ProjectService:
    """Manage project creation, retrieval, editing, and storage."""

    FILE_NAME = "projects.json"
    USER_FILE = "users.json"

    @classmethod
    def get_all_projects(cls):
        """Retrieve all projects from JSON storage."""
        records = load_data(cls.FILE_NAME)
        return [Project.from_dict(record) for record in records]

    @classmethod
    def add_project(cls, user_id, title, description, due_date):
        """Create a project and associate it with an existing user."""
        user_records = load_data(cls.USER_FILE)
        users = [
            User.from_dict(record)
            for record in user_records
        ]

        projects = cls.get_all_projects()

        user = next(
            (item for item in users if item.id == int(user_id)),
            None
        )

        if user is None:
            logger.warning(
                "Project creation failed. User ID %s not found",
                user_id
            )
            raise ValueError(f"User with ID {user_id} was not found.")

        if any(
            project.title.lower() == title.strip().lower()
            and project.owner_id == int(user_id)
            for project in projects
        ):
            raise ValueError(
                "This user already has a project with this title."
            )

        new_project = Project(
            title=title,
            description=description,
            due_date=due_date,
            owner_id=user.id
        )

        user.add_project(new_project)
        projects.append(new_project)

        save_data(
            cls.FILE_NAME,
            [project.to_dict() for project in projects]
        )

        save_data(
            cls.USER_FILE,
            [item.to_dict() for item in users]
        )

        logger.info(
            "Created project ID %s for user ID %s",
            new_project.id,
            user_id
        )

        return new_project

    @classmethod
    def get_user_projects(cls, user_id):
        """Retrieve projects belonging to a specific user."""
        projects = cls.get_all_projects()

        return [
            project for project in projects
            if project.owner_id == int(user_id)
        ]

    @classmethod
    def find_project(cls, project_id):
        """Find a project using its unique ID."""
        projects = cls.get_all_projects()

        for project in projects:
            if project.id == int(project_id):
                return project

        logger.warning("Project ID %s was not found", project_id)

        raise ValueError(
            f"Project with ID {project_id} was not found."
        )

    @classmethod
    def update_project(
        cls,
        project_id,
        title=None,
        description=None,
        due_date=None
    ):
        """Update project details and save the changes."""
        projects = cls.get_all_projects()

        project = next(
            (item for item in projects if item.id == int(project_id)),
            None
        )

        if project is None:
            logger.warning("Project ID %s was not found", project_id)
            raise ValueError(
                f"Project with ID {project_id} was not found."
            )

        if title is not None:
            project.title = title

        if description is not None:
            project.description = description

        if due_date is not None:
            project.due_date = due_date

        save_data(
            cls.FILE_NAME,
            [item.to_dict() for item in projects]
        )

        logger.info("Updated project ID %s", project_id)

        return project
