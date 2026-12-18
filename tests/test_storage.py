
import json
import pytest

import utils.storage as storage


@pytest.fixture
def temporary_data(tmp_path, monkeypatch):
    """Use a temporary directory for storage tests."""
    monkeypatch.setattr(storage, "DATA_DIR", str(tmp_path))
    return tmp_path


def test_load_data_from_valid_json(temporary_data):
    """Test loading records from a valid JSON file."""
    file_path = temporary_data / "users.json"

    file_path.write_text(
        json.dumps([{"id": 1, "name": "Bridget"}]),
        encoding="utf-8"
    )

    result = storage.load_data("users.json")

    assert result == [{"id": 1, "name": "Bridget"}]


def test_load_data_missing_file(temporary_data):
    """Test loading a file that does not exist."""
    result = storage.load_data("missing.json")

    assert result == []


def test_load_data_empty_file(temporary_data):
    """Test loading an empty JSON file."""
    file_path = temporary_data / "empty.json"
    file_path.write_text("", encoding="utf-8")

    result = storage.load_data("empty.json")

    assert result == []


def test_load_data_invalid_json(temporary_data, capsys):
    """Test handling invalid JSON content."""
    file_path = temporary_data / "invalid.json"
    file_path.write_text("{invalid json}", encoding="utf-8")

    result = storage.load_data("invalid.json")

    captured = capsys.readouterr()

    assert result == []
    assert "invalid JSON" in captured.out


def test_load_data_rejects_non_list_json(temporary_data):
    """Test rejecting JSON data that is not a list."""
    file_path = temporary_data / "object.json"
    file_path.write_text(
        json.dumps({"id": 1, "name": "Bridget"}),
        encoding="utf-8"
    )

    with pytest.raises(ValueError):
        storage.load_data("object.json")


def test_save_data_creates_json_file(temporary_data):
    """Test saving records to a JSON file."""
    records = [{"id": 1, "name": "Bridget"}]

    storage.save_data("users.json", records)

    file_path = temporary_data / "users.json"

    assert file_path.exists()

    saved_data = json.loads(
        file_path.read_text(encoding="utf-8")
    )

    assert saved_data == records


def test_save_data_overwrites_existing_file(temporary_data):
    """Test updating existing JSON records."""
    storage.save_data(
        "users.json",
        [{"id": 1, "name": "Bridget"}]
    )

    storage.save_data(
        "users.json",
        [{"id": 2, "name": "Alex"}]
    )

    result = storage.load_data("users.json")

    assert result == [{"id": 2, "name": "Alex"}]


def test_save_data_removes_temporary_file(temporary_data):
    """Test that the temporary file is removed after saving."""
    storage.save_data("users.json", [{"id": 1}])

    temporary_path = temporary_data / "users.json.tmp"

    assert not temporary_path.exists()

def test_save_data_removes_temporary_file_after_failure(
    temporary_data, monkeypatch
):
    """Test temporary file cleanup when saving fails."""

    def raise_error(*args):
        raise OSError("Save failed")

    monkeypatch.setattr(storage.os, "replace", raise_error)

    with pytest.raises(OSError, match="Save failed"):
        storage.save_data("users.json", [{"id": 1}])

    temporary_path = temporary_data / "users.json.tmp"

    assert not temporary_path.exists()
    