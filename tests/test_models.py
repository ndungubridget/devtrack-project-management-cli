
import pytest

from models.person import Person
from models.user import User
from models.project import Project
from models.task import Task


def test_person_creation():
    """Test that a person is created with valid details."""
    person = Person("Bridget", "bridget@example.com")

    assert person.name == "Bridget"
    assert person.email == "bridget@example.com"


def test_person_rejects_empty_name():
    """Test that an empty name raises an error."""
    with pytest.raises(ValueError):
        Person("", "bridget@example.com")


def test_user_creation():
    """Test user creation and dictionary conversion."""
    user = User("Alex", "alex@example.com")

    assert user.name == "Alex"
    assert user.email == "alex@example.com"
    assert user.id > 0

    record = user.to_dict()

    assert record["name"] == "Alex"
    assert record["email"] == "alex@example.com"


def test_user_from_dict():
    """Test creating a user from saved data."""
    data = {
        "id": 100,
        "name": "Sam",
        "email": "sam@example.com",
        "project_ids": []
    }

    user = User.from_dict(data)

    assert user.id == 100
    assert user.name == "Sam"


def test_project_creation():
    """Test project creation and dictionary conversion."""
    project = Project(
        "DevTrack",
        "Project management system",
        "2027-01-30",
        1
    )

    assert project.title == "DevTrack"
    assert project.owner_id == 1
    assert project.due_date == "2027-01-30"

    record = project.to_dict()

    assert record["title"] == "DevTrack"
    assert record["owner_id"] == 1


def test_project_rejects_invalid_date():
    """Test that invalid project dates are rejected."""
    with pytest.raises(ValueError):
        Project(
            "DevTrack",
            "Project management system",
            "30-01-2027",
            1
        )


def test_task_creation():
    """Test task creation with multiple contributors."""
    task = Task(
        "Build homepage",
        1,
        [1, 2],
        priority="High"
    )

    assert task.title == "Build homepage"
    assert task.project_id == 1
    assert task.assigned_to == [1, 2]
    assert task.priority == "High"
    assert task.status == "Pending"


def test_task_completion():
    """Test marking a task as completed."""
    task = Task("Build login", 1)

    task.complete()

    assert task.status == "Completed"


def test_task_rejects_invalid_status():
    """Test that invalid task statuses are rejected."""
    with pytest.raises(ValueError):
        Task(
            "Build homepage",
            1,
            status="Started"
        )


def test_task_from_dict():
    """Test creating a task from saved data."""
    data = {
        "id": 100,
        "title": "Write tests",
        "project_id": 1,
        "assigned_to": [1, 2],
        "status": "Pending",
        "priority": "Medium"
    }

    task = Task.from_dict(data)

    assert task.id == 100
    assert task.title == "Write tests"
    assert task.assigned_to == [1, 2]
