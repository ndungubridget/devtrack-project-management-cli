
import pytest

import utils.storage as storage
from services.user_service import UserService
from services.project_service import ProjectService
from services.task_service import TaskService


@pytest.fixture
def temporary_data(tmp_path, monkeypatch):
    """Use temporary JSON files for service tests."""
    monkeypatch.setattr(storage, "DATA_DIR", str(tmp_path))


def test_add_user_and_persist(temporary_data):
    """Test creating a user and saving the record."""
    user = UserService.add_user("Bridget", "bridget@example.com")

    assert user.name == "Bridget"
    assert user.email == "bridget@example.com"

    users = UserService.get_all_users()
    assert len(users) == 1
    assert users[0].name == "Bridget"


def test_reject_duplicate_email(temporary_data):
    """Test that duplicate email addresses are rejected."""
    UserService.add_user("Bridget", "bridget@example.com")

    with pytest.raises(ValueError):
        UserService.add_user("Alex", "bridget@example.com")


def test_add_project_to_user(temporary_data):
    """Test creating a project for an existing user."""
    user = UserService.add_user("Bridget", "bridget@example.com")

    project = ProjectService.add_project(
        user.id,
        "DevTrack",
        "Project management system",
        "2027-01-30"
    )

    assert project.title == "DevTrack"
    assert project.owner_id == user.id

    projects = ProjectService.get_user_projects(user.id)
    assert len(projects) == 1
    assert projects[0].title == "DevTrack"


def test_add_project_updates_user_relationship(temporary_data):
    """Test that project creation saves the user's project ID."""
    user = UserService.add_user("Bridget", "bridget@example.com")

    project = ProjectService.add_project(
        user.id,
        "DevTrack",
        "Project management system",
        "2027-01-30"
    )

    saved_user = UserService.find_user(user.id)

    assert project.id in saved_user.project_ids


def test_reject_project_for_missing_user(temporary_data):
    """Test that projects require an existing owner."""
    with pytest.raises(ValueError):
        ProjectService.add_project(
            99,
            "DevTrack",
            "Project management system",
            "2027-01-30"
        )


def test_update_project_and_persist(temporary_data):
    """Test updating project details and saving the changes."""
    user = UserService.add_user("Bridget", "bridget@example.com")

    project = ProjectService.add_project(
        user.id,
        "DevTrack",
        "Project management system",
        "2027-01-30"
    )

    updated = ProjectService.update_project(
        project.id,
        title="DevTrack Management System",
        description="Developer project tracking system"
    )

    assert updated.title == "DevTrack Management System"
    assert updated.description == "Developer project tracking system"

    saved_project = ProjectService.find_project(project.id)

    assert saved_project.title == "DevTrack Management System"
    assert saved_project.description == "Developer project tracking system"


def test_add_task_with_contributors(temporary_data):
    """Test creating a task with valid contributors."""
    user = UserService.add_user("Bridget", "bridget@example.com")

    project = ProjectService.add_project(
        user.id,
        "DevTrack",
        "Project management system",
        "2027-01-30"
    )

    task = TaskService.add_task(
        project.id,
        "Build homepage",
        [user.id],
        "High"
    )

    assert task.title == "Build homepage"
    assert task.assigned_to == [user.id]
    assert task.priority == "High"

    tasks = TaskService.get_project_tasks(project.id)
    assert len(tasks) == 1

def test_add_task_updates_project_relationship(temporary_data):
    """Test that task creation saves the project's task ID."""
    user = UserService.add_user("Bridget", "bridget@example.com")

    project = ProjectService.add_project(
        user.id,
        "DevTrack",
        "Project management system",
        "2027-01-30"
    )

    task = TaskService.add_task(
        project.id,
        "Build homepage"
    )

    saved_project = ProjectService.find_project(project.id)

    assert task.id in saved_project.task_ids


def test_reject_task_for_missing_project(temporary_data):
    """Test that tasks require an existing project."""
    with pytest.raises(ValueError):
        TaskService.add_task(99, "Build homepage")


def test_reject_missing_contributor(temporary_data):
    """Test that task contributors must be registered users."""
    user = UserService.add_user("Bridget", "bridget@example.com")

    project = ProjectService.add_project(
        user.id,
        "DevTrack",
        "Project management system",
        "2027-01-30"
    )

    with pytest.raises(ValueError):
        TaskService.add_task(project.id, "Build homepage", [99])


def test_complete_task_and_persist(temporary_data):
    """Test completing a task and saving its new status."""
    user = UserService.add_user("Bridget", "bridget@example.com")

    project = ProjectService.add_project(
        user.id,
        "DevTrack",
        "Project management system",
        "2027-01-30"
    )

    task = TaskService.add_task(project.id, "Build homepage")

    completed = TaskService.complete_task(task.id)

    assert completed.status == "Completed"

    saved_task = TaskService.find_task(task.id)
    assert saved_task.status == "Completed"


def test_update_task_and_persist(temporary_data):
    """Test updating task details and saving the changes."""
    user = UserService.add_user("Bridget", "bridget@example.com")

    project = ProjectService.add_project(
        user.id,
        "DevTrack",
        "Project management system",
        "2027-01-30"
    )

    task = TaskService.add_task(
        project.id,
        "Build homepage",
        [user.id],
        "Medium"
    )

    updated = TaskService.update_task(
        task.id,
        title="Build authentication system",
        status="In Progress",
        priority="High"
    )

    assert updated.title == "Build authentication system"
    assert updated.status == "In Progress"
    assert updated.priority == "High"

    saved_task = TaskService.find_task(task.id)

    assert saved_task.title == "Build authentication system"
    assert saved_task.status == "In Progress"
    assert saved_task.priority == "High"
