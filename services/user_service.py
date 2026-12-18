
from models.user import User
from utils.storage import load_data, save_data
from utils.validation import validate_unique_email
from utils.logger import logger


class UserService:
    """Manage user creation, retrieval, and storage."""

    FILE_NAME = "users.json"

    @classmethod
    def get_all_users(cls):
        """Retrieve all users from JSON storage."""
        records = load_data(cls.FILE_NAME)
        return [User.from_dict(record) for record in records]

    @classmethod
    def add_user(cls, name, email):
        """Create, validate, log, and save a new user."""
        users = cls.get_all_users()
        records = load_data(cls.FILE_NAME)

        validate_unique_email(email, records)

        new_user = User(name, email)
        users.append(new_user)

        save_data(
            cls.FILE_NAME,
            [user.to_dict() for user in users]
        )

        logger.info(
            "Created user ID %s with email %s",
            new_user.id,
            new_user.email
        )

        return new_user

    @classmethod
    def find_user(cls, user_id):
        """Find a user using their unique ID."""
        users = cls.get_all_users()

        for user in users:
            if user.id == int(user_id):
                return user

        logger.warning("User ID %s was not found", user_id)

        raise ValueError(
            f"User with ID {user_id} was not found."
        )
