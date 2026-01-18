import pytest
from unittest.mock import Mock, MagicMock
from uuid import UUID, uuid4
from datetime import datetime

from src.models.task import Task, TaskCreate, TaskUpdate
from src.services.task_service import TaskService
from src.services.user_service import UserService


def test_get_tasks_by_user_id():
    """Test getting tasks by user ID."""
    mock_session = Mock()
    user_id = uuid4()

    expected_tasks = [
        Task(user_id=user_id, title="Task 1"),
        Task(user_id=user_id, title="Task 2")
    ]

    mock_statement = Mock()
    mock_exec_result = Mock()
    mock_exec_result.all.return_value = expected_tasks

    import src.services.task_service as task_service_module
    original_select = task_service_module.select
    mock_select_func = Mock(return_value=mock_statement)

    task_service_module.select = mock_select_func
    mock_session.exec.return_value = mock_exec_result

    result = TaskService.get_tasks_by_user_id(mock_session, user_id)

    assert result == expected_tasks
    mock_select_func.assert_called_once()
    mock_session.exec.assert_called_once()

    task_service_module.select = original_select


def test_get_task_by_id_and_user_found():
    """Test getting a task by ID and user when it exists."""
    mock_session = Mock()
    user_id = uuid4()
    task_id = uuid4()

    expected_task = Task(user_id=user_id, title="Test Task")

    mock_statement = Mock()
    mock_exec_result = Mock()
    mock_exec_result.first.return_value = expected_task

    import src.services.task_service as task_service_module
    original_select = task_service_module.select
    mock_select_func = Mock(return_value=mock_statement)

    task_service_module.select = mock_select_func
    mock_session.exec.return_value = mock_exec_result

    result = TaskService.get_task_by_id_and_user(mock_session, task_id, user_id)

    assert result == expected_task

    task_service_module.select = original_select


def test_get_task_by_id_and_user_not_found():
    """Test getting a task by ID and user when it doesn't exist."""
    mock_session = Mock()
    user_id = uuid4()
    task_id = uuid4()

    mock_statement = Mock()
    mock_exec_result = Mock()
    mock_exec_result.first.return_value = None

    import src.services.task_service as task_service_module
    original_select = task_service_module.select
    mock_select_func = Mock(return_value=mock_statement)

    task_service_module.select = mock_select_func
    mock_session.exec.return_value = mock_exec_result

    result = TaskService.get_task_by_id_and_user(mock_session, task_id, user_id)

    assert result is None

    task_service_module.select = original_select


def test_create_task_for_user_success():
    """Test creating a task for a user successfully."""
    mock_session = Mock()
    user_id = uuid4()
    task_create = TaskCreate(title="New Task")

    # Mock UserService to return a user
    original_get_user = UserService.get_user_by_id
    UserService.get_user_by_id = Mock(return_value=Mock())

    result = TaskService.create_task_for_user(mock_session, user_id, task_create)

    # Verify the task was created with the right data
    assert result.title == "New Task"
    assert result.user_id == user_id
    assert result.id is not None

    # Verify session methods were called
    mock_session.add.assert_called()
    mock_session.commit.assert_called()
    mock_session.refresh.assert_called()

    # Restore original method
    UserService.get_user_by_id = original_get_user


def test_create_task_for_user_invalid_data():
    """Test creating a task with invalid data raises an exception."""
    mock_session = Mock()
    user_id = uuid4()
    task_create = TaskCreate(title="")  # Invalid empty title

    with pytest.raises(ValueError, match="Invalid task data"):
        TaskService.create_task_for_user(mock_session, user_id, task_create)


def test_create_task_for_user_user_not_found():
    """Test creating a task when the user doesn't exist."""
    mock_session = Mock()
    user_id = uuid4()
    task_create = TaskCreate(title="New Task")

    # Mock UserService to return None (user not found)
    original_get_user = UserService.get_user_by_id
    UserService.get_user_by_id = Mock(return_value=None)

    result = TaskService.create_task_for_user(mock_session, user_id, task_create)

    # Should return None when user doesn't exist
    assert result is None

    # Restore original method
    UserService.get_user_by_id = original_get_user


def test_update_task_for_user_success():
    """Test updating a task for a user successfully."""
    mock_session = Mock()
    user_id = uuid4()
    task_id = uuid4()
    task_update = TaskUpdate(title="Updated Title")

    # Create a mock task that will be returned by get_task_by_id_and_user
    existing_task = Task(user_id=user_id, title="Old Title")

    # Mock the get_task_by_id_and_user method
    original_get_task = TaskService.get_task_by_id_and_user
    TaskService.get_task_by_id_and_user = Mock(return_value=existing_task)

    result = TaskService.update_task_for_user(mock_session, task_id, user_id, task_update)

    # Verify the task was updated
    assert result.title == "Updated Title"
    assert result.user_id == user_id

    # Verify session methods were called
    mock_session.add.assert_called()
    mock_session.commit.assert_called()
    mock_session.refresh.assert_called()

    # Restore original method
    TaskService.get_task_by_id_and_user = original_get_task


def test_update_task_for_user_not_found():
    """Test updating a task that doesn't exist."""
    mock_session = Mock()
    user_id = uuid4()
    task_id = uuid4()
    task_update = TaskUpdate(title="Updated Title")

    # Mock the get_task_by_id_and_user method to return None
    original_get_task = TaskService.get_task_by_id_and_user
    TaskService.get_task_by_id_and_user = Mock(return_value=None)

    result = TaskService.update_task_for_user(mock_session, task_id, user_id, task_update)

    # Should return None when task doesn't exist
    assert result is None

    # Restore original method
    TaskService.get_task_by_id_and_user = original_get_task


def test_delete_task_for_user_success():
    """Test deleting a task for a user successfully."""
    mock_session = Mock()
    user_id = uuid4()
    task_id = uuid4()

    # Create a mock task that will be returned by get_task_by_id_and_user
    existing_task = Task(user_id=user_id, title="Task to Delete")

    # Mock the get_task_by_id_and_user method
    original_get_task = TaskService.get_task_by_id_and_user
    TaskService.get_task_by_id_and_user = Mock(return_value=existing_task)

    result = TaskService.delete_task_for_user(mock_session, task_id, user_id)

    # Should return True on successful deletion
    assert result is True

    # Verify session methods were called
    mock_session.delete.assert_called()
    mock_session.commit.assert_called()

    # Restore original method
    TaskService.get_task_by_id_and_user = original_get_task


def test_delete_task_for_user_not_found():
    """Test deleting a task that doesn't exist."""
    mock_session = Mock()
    user_id = uuid4()
    task_id = uuid4()

    # Mock the get_task_by_id_and_user method to return None
    original_get_task = TaskService.get_task_by_id_and_user
    TaskService.get_task_by_id_and_user = Mock(return_value=None)

    result = TaskService.delete_task_for_user(mock_session, task_id, user_id)

    # Should return False when task doesn't exist
    assert result is False

    # Restore original method
    TaskService.get_task_by_id_and_user = original_get_task


def test_task_belongs_to_user_true():
    """Test that task_belongs_to_user returns True when task exists for user."""
    mock_session = Mock()
    user_id = uuid4()
    task_id = uuid4()

    # Mock the get_task_by_id_and_user method to return a task
    original_get_task = TaskService.get_task_by_id_and_user
    TaskService.get_task_by_id_and_user = Mock(return_value=Mock())

    result = TaskService.task_belongs_to_user(mock_session, task_id, user_id)

    assert result is True

    # Restore original method
    TaskService.get_task_by_id_and_user = original_get_task


def test_task_belongs_to_user_false():
    """Test that task_belongs_to_user returns False when task doesn't exist for user."""
    mock_session = Mock()
    user_id = uuid4()
    task_id = uuid4()

    # Mock the get_task_by_id_and_user method to return None
    original_get_task = TaskService.get_task_by_id_and_user
    TaskService.get_task_by_id_and_user = Mock(return_value=None)

    result = TaskService.task_belongs_to_user(mock_session, task_id, user_id)

    assert result is False

    # Restore original method
    TaskService.get_task_by_id_and_user = original_get_task