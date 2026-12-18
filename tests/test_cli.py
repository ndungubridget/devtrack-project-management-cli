
from types import SimpleNamespace
from unittest.mock import Mock

import main


def test_parser_accepts_add_user():
    """Test parsing the add-user command."""
    parser = main.create_parser()

    args = parser.parse_args([
        "add-user",
        "--name", "Bridget",
        "--email", "bridget@example.com"
    ])

    assert args.command == "add-user"
    assert args.name == "Bridget"
    assert args.email == "bridget@example.com"


def test_parser_accepts_add_project():
    """Test parsing the add-project command."""
    parser = main.create_parser()

    args = parser.parse_args([
        "add-project",
        "--user", "1",
        "--title", "DevTrack",
        "--description", "Project management system",
        "--due-date", "2027-01-30"
    ])

    assert args.command == "add-project"
    assert args.user == 1
    assert args.title == "DevTrack"


def test_parser_accepts_add_task():
    """Test parsing the add-task command."""
    parser = main.create_parser()

    args = parser.parse_args([
        "add-task",
        "--project", "1",
        "--title", "Build homepage",
        "--contributors", "1", "2",
        "--priority", "High"
    ])

    assert args.command == "add-task"
    assert args.project == 1
    assert args.contributors == [1, 2]
    assert args.priority == "High"


def test_parser_accepts_complete_task():
    """Test parsing the complete-task command."""
    parser = main.create_parser()

    args = parser.parse_args([
        "complete-task",
        "--task", "1"
    ])

    assert args.command == "complete-task"
    assert args.task == 1


def test_parser_accepts_update_project():
    """Test parsing the update-project command."""
    parser = main.create_parser()

    args = parser.parse_args([
        "update-project",
        "--project", "1",
        "--title", "Updated DevTrack",
        "--description", "Updated project description",
        "--due-date", "2027-02-15"
    ])

    assert args.command == "update-project"
    assert args.project == 1
    assert args.title == "Updated DevTrack"
    assert args.description == "Updated project description"
    assert args.due_date == "2027-02-15"


def test_parser_accepts_update_task():
    """Test parsing the update-task command."""
    parser = main.create_parser()

    args = parser.parse_args([
        "update-task",
        "--task", "1",
        "--title", "Updated homepage",
        "--status", "In Progress",
        "--priority", "High",
        "--contributors", "1", "2"
    ])

    assert args.command == "update-task"
    assert args.task == 1
    assert args.title == "Updated homepage"
    assert args.status == "In Progress"
    assert args.priority == "High"
    assert args.contributors == [1, 2]


def test_parser_accepts_dashboard():
    """Test parsing the dashboard command."""
    parser = main.create_parser()

    args = parser.parse_args(["dashboard"])

    assert args.command == "dashboard"


def test_run_command_add_user(monkeypatch):
    """Test executing the add-user command."""
    mock_user = Mock()
    mock_user.__str__ = Mock(
        return_value="Bridget (bridget@example.com)"
    )

    mock_add_user = Mock(return_value=mock_user)

    monkeypatch.setattr(
        main.UserService,
        "add_user",
        mock_add_user
    )

    args = SimpleNamespace(
        command="add-user",
        name="Bridget",
        email="bridget@example.com"
    )

    main.run_command(args)

    mock_add_user.assert_called_once_with(
        "Bridget",
        "bridget@example.com"
    )
