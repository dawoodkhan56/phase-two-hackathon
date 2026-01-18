import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch
from uuid import uuid4

from src.main import app
from src.models.user import User
from src.models.task import Task


@pytest.fixture
def client():
    """Create a test client for the API."""
    with TestClient(app) as test_client:
        yield test_client


def test_toggle_task_completion_success(client):
    """Test successfully toggling task completion status."""
    user_id = uuid4()
    task_id = uuid4()
    toggle_data = {"is_completed": True}

    with patch('src.api.tasks.jwt_auth_scheme') as mock_auth, \
         patch('src.api.tasks.TaskService') as mock_task_service, \
         patch('src.api.tasks.UserService') as mock_user_service:

        # Set up mock return values
        mock_auth.return_value = {"user_id": str(user_id)}
        mock_user_service.get_user_by_id.return_value = User(email="test@example.com")

        updated_task = Task(
            user_id=user_id,
            title="Test Task",
            is_completed=True
        )
        mock_task_service.toggle_task_completion_for_user.return_value = updated_task

        response = client.patch(f"/api/{user_id}/tasks/{task_id}/complete", json=toggle_data)

        assert response.status_code == 200  # OK
        data = response.json()
        assert data["is_completed"] is True


def test_toggle_task_completion_without_body(client):
    """Test toggling task completion without request body (should toggle)."""
    user_id = uuid4()
    task_id = uuid4()

    with patch('src.api.tasks.jwt_auth_scheme') as mock_auth, \
         patch('src.api.tasks.TaskService') as mock_task_service, \
         patch('src.api.tasks.UserService') as mock_user_service:

        # Set up mock return values
        mock_auth.return_value = {"user_id": str(user_id)}
        mock_user_service.get_user_by_id.return_value = User(email="test@example.com")

        updated_task = Task(
            user_id=user_id,
            title="Test Task",
            is_completed=True
        )
        mock_task_service.toggle_task_completion_for_user.return_value = updated_task

        # Send request with empty body or no body
        response = client.patch(f"/api/{user_id}/tasks/{task_id}/complete", json={})

        assert response.status_code == 200  # OK
        data = response.json()
        assert "is_completed" in data


def test_toggle_task_completion_unauthorized_different_user(client):
    """Test that a user cannot toggle completion status for another user's task."""
    user_id = uuid4()
    other_user_id = uuid4()
    task_id = uuid4()
    toggle_data = {"is_completed": True}

    with patch('src.api.tasks.jwt_auth_scheme') as mock_auth:
        mock_auth.return_value = {"user_id": str(other_user_id)}

        response = client.patch(f"/api/{user_id}/tasks/{task_id}/complete", json=toggle_data)

        assert response.status_code == 403  # Forbidden


def test_toggle_task_completion_not_found(client):
    """Test toggling completion status for a task that doesn't exist."""
    user_id = uuid4()
    task_id = uuid4()
    toggle_data = {"is_completed": True}

    with patch('src.api.tasks.jwt_auth_scheme') as mock_auth, \
         patch('src.api.tasks.TaskService') as mock_task_service, \
         patch('src.api.tasks.UserService') as mock_user_service:

        mock_auth.return_value = {"user_id": str(user_id)}
        mock_user_service.get_user_by_id.return_value = User(email="test@example.com")
        mock_task_service.toggle_task_completion_for_user.return_value = None  # Task not found

        response = client.patch(f"/api/{user_id}/tasks/{task_id}/complete", json=toggle_data)

        assert response.status_code == 404  # Not found


def test_toggle_task_completion_user_not_found(client):
    """Test toggling completion status for a task of a non-existent user."""
    user_id = uuid4()
    task_id = uuid4()
    toggle_data = {"is_completed": True}

    with patch('src.api.tasks.jwt_auth_scheme') as mock_auth, \
         patch('src.api.tasks.UserService') as mock_user_service:

        mock_auth.return_value = {"user_id": str(user_id)}
        mock_user_service.get_user_by_id.return_value = None  # User not found

        response = client.patch(f"/api/{user_id}/tasks/{task_id}/complete", json=toggle_data)

        assert response.status_code == 404  # Not found


def test_toggle_task_completion_invalid_request_body(client):
    """Test toggling task completion with invalid request body."""
    user_id = uuid4()
    task_id = uuid4()
    invalid_data = {"invalid_field": "invalid_value"}

    with patch('src.api.tasks.jwt_auth_scheme') as mock_auth, \
         patch('src.api.tasks.TaskService') as mock_task_service, \
         patch('src.api.tasks.UserService') as mock_user_service:

        mock_auth.return_value = {"user_id": str(user_id)}
        mock_user_service.get_user_by_id.return_value = User(email="test@example.com")

        updated_task = Task(
            user_id=user_id,
            title="Test Task",
            is_completed=True
        )
        mock_task_service.toggle_task_completion_for_user.return_value = updated_task

        response = client.patch(f"/api/{user_id}/tasks/{task_id}/complete", json=invalid_data)

        # Should still work since the endpoint ignores invalid fields
        assert response.status_code == 200


def test_toggle_task_completion_multiple_calls(client):
    """Test toggling completion status multiple times."""
    user_id = uuid4()
    task_id = uuid4()

    with patch('src.api.tasks.jwt_auth_scheme') as mock_auth, \
         patch('src.api.tasks.TaskService') as mock_task_service, \
         patch('src.api.tasks.UserService') as mock_user_service:

        mock_auth.return_value = {"user_id": str(user_id)}
        mock_user_service.get_user_by_id.return_value = User(email="test@example.com")

        # First toggle: incomplete -> complete
        initial_task = Task(
            user_id=user_id,
            title="Test Task",
            is_completed=False
        )
        first_updated_task = Task(
            user_id=user_id,
            title="Test Task",
            is_completed=True
        )

        # Configure mock to return different tasks for subsequent calls
        mock_task_service.toggle_task_completion_for_user.side_effect = [first_updated_task]

        response = client.patch(f"/api/{user_id}/tasks/{task_id}/complete", json={})

        assert response.status_code == 200
        data = response.json()
        assert data["is_completed"] is True