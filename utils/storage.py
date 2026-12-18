
import json
import os


DATA_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "data")
)


def load_data(filename):
    """Load records from a JSON file."""
    file_path = os.path.join(DATA_DIR, filename)

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read().strip()

        if not content:
            return []

        data = json.loads(content)

        if not isinstance(data, list):
            raise ValueError(
                f"{filename} must contain a JSON list."
            )

        return data

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print(f"Warning: {filename} contains invalid JSON.")
        return []


def save_data(filename, data):
    """Save records to a JSON file safely."""
    os.makedirs(DATA_DIR, exist_ok=True)

    file_path = os.path.join(DATA_DIR, filename)
    temporary_path = file_path + ".tmp"

    try:
        with open(temporary_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

        os.replace(temporary_path, file_path)

    finally:
        if os.path.exists(temporary_path):
            os.remove(temporary_path)
