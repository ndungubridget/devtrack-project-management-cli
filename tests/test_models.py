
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
        "project_ids": [10, 20]
    }

    user = User.from_dict(data)

    assert user.id == 100
    assert user.name == "Sam"
    assert user.project_ids == [10, 20]


def test_user_add_project():
    """Test assigning a project to a user."""
    user = User("Bridget", "bridget@example.com")

    project = Project(
        "DevTrack",
        "Project management system",
        "2027-01-30",
        user.id
    )

    user.add_project(project)

    assert user.projects == [project]
    assert user.project_ids == [project.id]


def test_user_rejects_duplicate_project():
    """Test that a project cannot be assigned twice."""
    user = User("Bridget", "bridget@example.com")

    project = Project(
        "DevTrack",
        "Project management system",
        "2027-01-30",
        user.id
    )

    user.add_project(project)

    with pytest.raises(ValueError):
        user.add_project(project)


def test_user_projects_returns_copy():
    """Test that changing the returned list does not affect the user."""
    user = User("Bridget", "bridget@example.com")

    project = Project(
        "DevTrack",
        "Project management system",
        "2027-01-30",
        user.id
    )

    user.add_project(project)

    projects = user.projects
    projects.clear()

    assert user.projects == [project]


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


def test_project_from_dict():
    """Test restoring task IDs from saved project data."""
    data = {
        "id": 50,
        "title": "DevTrack",
        "description": "Project management system",
        "due_date": "2027-01-30",
        "owner_id": 1,
        "task_ids": [10, 20]
    }

    project = Project.from_dict(data)

    assert project.id == 50
    assert project.task_ids == [10, 20]


def test_project_add_task():
    """Test assigning a task to a project."""
    project = Project(
        "DevTrack",
        "Project management system",
        "2027-01-30",
        1
    )

    task = Task("Build homepage", project.id)

    project.add_task(task)

    assert project.tasks == [task]
    assert project.task_ids == [task.id]


def test_project_rejects_duplicate_task():
    """Test that a task cannot be added twice."""
    project = Project(
        "DevTrack",
        "Project management system",
        "2027-01-30",
        1
    )

    task = Task("Build homepage", project.id)

    project.add_task(task)

    with pytest.raises(ValueError):
        project.add_task(task)


def test_project_tasks_returns_copy():
    """Test that changing the returned list does not affect the project."""
    project = Project(
        "DevTrack",
        "Project management system",
        "2027-01-30",
        1
    )

    task = Task("Build homepage", project.id)

    project.add_task(task)

    tasks = project.tasks
    tasks.clear()

    assert project.tasks == [task]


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


def test_task_assign_contributor():
    """Test assigning an additional contributor."""
    task = Task("Build homepage", 1, [1])

    task.assign_contributor(2)

    assert task.assigned_to == [1, 2]


def test_task_rejects_duplicate_contributor():
    """Test that a contributor cannot be assigned twice."""
    task = Task("Build homepage", 1, [1])

    with pytest.raises(ValueError):
        task.assign_contributor(1)


def test_task_remove_contributor():
    """Test removing a contributor from a task."""
    task = Task("Build homepage", 1, [1, 2])

    task.remove_contributor(1)

    assert task.assigned_to == [2]


def test_task_rejects_removing_unassigned_contributor():
    """Test that removing an unassigned contributor raises an error."""
    task = Task("Build homepage", 1, [1])

    with pytest.raises(ValueError):
        task.remove_contributor(2)


def test_task_assigned_to_returns_copy():
    """Test that changing the returned list does not affect the task."""
    task = Task("Build homepage", 1, [1, 2])

    contributors = task.assigned_to
    contributors.clear()

    assert task.assigned_to == [1, 2]
