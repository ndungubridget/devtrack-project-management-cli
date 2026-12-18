
import argparse

from rich.console import Console
from rich.table import Table

from services.user_service import UserService
from services.project_service import ProjectService
from services.task_service import TaskService


console = Console()


def display_users():
    """Display all registered users."""
    users = UserService.get_all_users()

    if not users:
        console.print("[yellow]No users found.[/yellow]")
        return

    table = Table(title="DevTrack Users")
    table.add_column("ID", style="cyan")
    table.add_column("Name", style="green")
    table.add_column("Email")

    for user in users:
        table.add_row(str(user.id), user.name, user.email)

    console.print(table)


def display_projects(user_id=None):
    """Display all projects or projects belonging to one user."""
    if user_id is None:
        projects = ProjectService.get_all_projects()
    else:
        projects = ProjectService.get_user_projects(user_id)

    if not projects:
        console.print("[yellow]No projects found.[/yellow]")
        return

    table = Table(title="DevTrack Projects")
    table.add_column("ID", style="cyan")
    table.add_column("Title", style="green")
    table.add_column("Description")
    table.add_column("Due Date")
    table.add_column("Owner ID")

    for project in projects:
        table.add_row(
            str(project.id),
            project.title,
            project.description,
            project.due_date,
            str(project.owner_id)
        )

    console.print(table)


def display_tasks(project_id=None):
    """Display all tasks or tasks belonging to one project."""
    if project_id is None:
        tasks = TaskService.get_all_tasks()
    else:
        tasks = TaskService.get_project_tasks(project_id)

    if not tasks:
        console.print("[yellow]No tasks found.[/yellow]")
        return

    table = Table(title="DevTrack Tasks")
    table.add_column("ID", style="cyan")
    table.add_column("Title", style="green")
    table.add_column("Project ID")
    table.add_column("Contributors")
    table.add_column("Status")
    table.add_column("Priority")

    for task in tasks:
        table.add_row(
            str(task.id),
            task.title,
            str(task.project_id),
            ", ".join(map(str, task.assigned_to)),
            task.status,
            task.priority
        )

    console.print(table)


def display_dashboard():
    """Display an overview of DevTrack project activity."""
    users = UserService.get_all_users()
    projects = ProjectService.get_all_projects()
    tasks = TaskService.get_all_tasks()

    pending_tasks = sum(
        1 for task in tasks if task.status == "Pending"
    )

    in_progress_tasks = sum(
        1 for task in tasks if task.status == "In Progress"
    )

    completed_tasks = sum(
        1 for task in tasks if task.status == "Completed"
    )

    table = Table(title="DevTrack Dashboard")
    table.add_column("Metric", style="cyan")
    table.add_column("Total", style="green", justify="right")

    table.add_row("Registered Users", str(len(users)))
    table.add_row("Projects", str(len(projects)))
    table.add_row("Total Tasks", str(len(tasks)))
    table.add_row("Pending Tasks", str(pending_tasks))
    table.add_row("In Progress Tasks", str(in_progress_tasks))
    table.add_row("Completed Tasks", str(completed_tasks))

    console.print(table)


def create_parser():
    """Create the command-line argument parser."""
    parser = argparse.ArgumentParser(
        description="DevTrack Project Management CLI"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    add_user = subparsers.add_parser(
        "add-user",
        help="Register a new user"
    )
    add_user.add_argument("--name", required=True)
    add_user.add_argument("--email", required=True)

    subparsers.add_parser(
        "list-users",
        help="Display registered users"
    )

    add_project = subparsers.add_parser(
        "add-project",
        help="Create a project for a user"
    )
    add_project.add_argument("--user", type=int, required=True)
    add_project.add_argument("--title", required=True)
    add_project.add_argument("--description", required=True)
    add_project.add_argument("--due-date", required=True)

    list_projects = subparsers.add_parser(
        "list-projects",
        help="Display projects"
    )
    list_projects.add_argument("--user", type=int)

    update_project = subparsers.add_parser(
        "update-project",
        help="Edit an existing project"
    )
    update_project.add_argument("--project", type=int, required=True)
    update_project.add_argument("--title")
    update_project.add_argument("--description")
    update_project.add_argument("--due-date")

    add_task = subparsers.add_parser(
        "add-task",
        help="Create a task for a project"
    )
    add_task.add_argument("--project", type=int, required=True)
    add_task.add_argument("--title", required=True)
    add_task.add_argument(
        "--contributors",
        type=int,
        nargs="*",
        default=[]
    )
    add_task.add_argument(
        "--priority",
        choices=["Low", "Medium", "High"],
        default="Medium"
    )

    list_tasks = subparsers.add_parser(
        "list-tasks",
        help="Display tasks"
    )
    list_tasks.add_argument("--project", type=int)

    update_task = subparsers.add_parser(
        "update-task",
        help="Edit an existing task"
    )
    update_task.add_argument("--task", type=int, required=True)
    update_task.add_argument("--title")
    update_task.add_argument(
        "--status",
        choices=["Pending", "In Progress", "Completed"]
    )
    update_task.add_argument(
        "--priority",
        choices=["Low", "Medium", "High"]
    )
    update_task.add_argument(
        "--contributors",
        type=int,
        nargs="*"
    )

    complete_task = subparsers.add_parser(
        "complete-task",
        help="Mark a task as completed"
    )
    complete_task.add_argument("--task", type=int, required=True)

    subparsers.add_parser(
        "dashboard",
        help="Display project activity summary"
    )

    return parser


def run_command(args):
    """Execute the selected CLI command."""
    if args.command == "add-user":
        user = UserService.add_user(args.name, args.email)
        console.print(f"[green]User created successfully: {user}[/green]")

    elif args.command == "list-users":
        display_users()

    elif args.command == "add-project":
        project = ProjectService.add_project(
            args.user,
            args.title,
            args.description,
            args.due_date
        )
        console.print(
            f"[green]Project created successfully: {project}[/green]"
        )

    elif args.command == "list-projects":
        display_projects(args.user)

    elif args.command == "update-project":
        project = ProjectService.update_project(
            args.project,
            args.title,
            args.description,
            args.due_date
        )
        console.print(
            f"[green]Project updated successfully: {project}[/green]"
        )

    elif args.command == "add-task":
        task = TaskService.add_task(
            args.project,
            args.title,
            args.contributors,
            args.priority
        )
        console.print(
            f"[green]Task created successfully: {task}[/green]"
        )

    elif args.command == "list-tasks":
        display_tasks(args.project)

    elif args.command == "update-task":
        task = TaskService.update_task(
            args.task,
            args.title,
            args.status,
            args.priority,
            args.contributors
        )
        console.print(
            f"[green]Task updated successfully: {task}[/green]"
        )

    elif args.command == "complete-task":
        task = TaskService.complete_task(args.task)
        console.print(
            f"[green]Task completed successfully: {task}[/green]"
        )

    elif args.command == "dashboard":
        display_dashboard()


def main():
    """Run the DevTrack command-line application."""
    parser = create_parser()
    args = parser.parse_args()

    try:
        run_command(args)
    except (ValueError, KeyError, TypeError) as error:
        console.print(f"[red]Error: {error}[/red]")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
