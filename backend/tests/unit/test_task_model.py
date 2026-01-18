import pytest
from datetime import datetime, timedelta
from uuid import UUID

from src.models.task import Task, TaskCreate, TaskUpdate


def test_task_creation():
    """Test creating a Task instance."""
    from uuid import uuid4
    user_id = uuid4()

    task_data = {
        "user_id": user_id,
        "title": "Test Task",
        "description": "Test Description",
        "due_date": datetime.utcnow() + timedelta(days=1),
        "is_completed": False
    }

    task = Task(**task_data)

    assert task.title == "Test Task"
    assert task.user_id == user_id
    assert task.description == "Test Description"
    assert task.is_completed is False
    assert task.id is not None  # UUID should be auto-generated
    assert isinstance(task.id, UUID)
    assert task.created_at is not None
    assert isinstance(task.created_at, datetime)


def test_task_mark_complete():
    """Test marking a task as complete."""
    from uuid import uuid4
    user_id = uuid4()

    task = Task(
        user_id=user_id,
        title="Test Task",
        is_completed=False
    )

    task.mark_complete()

    assert task.is_completed is True
    assert task.updated_at is not None


def test_task_mark_incomplete():
    """Test marking a task as incomplete."""
    from uuid import uuid4
    user_id = uuid4()

    task = Task(
        user_id=user_id,
        title="Test Task",
        is_completed=True
    )

    task.mark_incomplete()

    assert task.is_completed is False
    assert task.updated_at is not None


def test_task_toggle_completion():
    """Test toggling task completion status."""
    from uuid import uuid4
    user_id = uuid4()

    # Start with completed task
    task = Task(
        user_id=user_id,
        title="Test Task",
        is_completed=True
    )

    new_status = task.toggle_completion()
    assert new_status is False
    assert task.is_completed is False

    # Toggle again to completed
    new_status = task.toggle_completion()
    assert new_status is True
    assert task.is_completed is True


def test_task_create_validation_valid():
    """Test TaskCreate validation with valid data."""
    task_create = TaskCreate(title="Valid Task Title")
    assert task_create.validate() is True


def test_task_create_validation_empty_title():
    """Test TaskCreate validation with empty title."""
    task_create = TaskCreate(title="")
    assert task_create.validate() is False


def test_task_create_validation_long_title():
    """Test TaskCreate validation with overly long title."""
    long_title = "t" * 256  # 256 characters, exceeding 255 limit
    task_create = TaskCreate(title=long_title)
    assert task_create.validate() is False


def test_task_update_validation_valid():
    """Test TaskUpdate validation with valid data."""
    task_update = TaskUpdate(title="Updated Title")
    assert task_update.validate() is True


def test_task_update_validation_long_title():
    """Test TaskUpdate validation with overly long title."""
    long_title = "t" * 256  # 256 characters, exceeding 255 limit
    task_update = TaskUpdate(title=long_title)
    assert task_update.validate() is False


def test_task_update_validation_none_title():
    """Test TaskUpdate validation with None title (should be valid since it's optional)."""
    task_update = TaskUpdate(title=None)
    # This should be valid as title is optional in update
    # We only validate if a value is provided
    # The validation method only checks if title is provided and if it's too long
    # If title is None, the validation should pass
    assert task_update.validate() is True