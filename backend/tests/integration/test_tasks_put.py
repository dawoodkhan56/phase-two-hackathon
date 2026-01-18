import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch
from uuid import uuid4

from src.main import app
from src.models.user import User
from src.models.task import Task, TaskUpdate


@pytest.fixture
def client():
    """Create a test client for the API."""
    with TestClient(app) as test_client:
        yield test_client


def test_update_task_success(client):
    """Test successfully updating a task for a user."""
    user_id = uuid4()
    task_id = uuid4()
    update_data = {
        "title": "Updated Task",
        "description": "Updated description"
    }

    with patch('src.api.tasks.jwt_auth_scheme') as mock_auth, \
         patch('src.api.tasks.TaskService') as mock_task_service, \
         patch('src.api.tasks.UserService') as mock_user_service:

        # Set up mock return values
        mock_auth.return_value = {"user_id": str(user_id)}
        mock_user_service.get_user_by_id.return_value = User(email="test@example.com")

        updated_task = Task(
            user_id=user_id,
            title="Updated Task",
            description="Updated description"
        )
        mock_task_service.update_task_for_user.return_value = updated_task

        response = client.put(f"/api/{user_id}/tasks/{task_id}", json=update_data)

        assert response.status_code == 200  # OK
        data = response.json()
        assert data["title"] == "Updated Task"
        assert data["description"] == "Updated description"


def test_update_task_unauthorized_different_user(client):
    """Test that a user cannot update another user's task."""
    user_id = uuid4()
    other_user_id = uuid4()
    task_id = uuid4()
    update_data = {"title": "Updated Task"}

    with patch('src.api.tasks.jwt_auth_scheme') as mock_auth:
        mock_auth.return_value = {"user_id": str(other_user_id)}

        response = client.put(f"/api/{user_id}/tasks/{task_id}", json=update_data)

        assert response.status_code == 403  # Forbidden


def test_update_task_not_found(client):
    """Test updating a task that doesn't exist."""
    user_id = uuid4()
    task_id = uuid4()
    update_data = {"title": "Updated Task"}

    with patch('src.api.tasks.jwt_auth_scheme') as mock_auth, \
         patch('src.api.tasks.TaskService') as mock_task_service, \
         patch('src.api.tasks.UserService') as mock_user_service:

        mock_auth.return_value = {"user_id": str(user_id)}
        mock_user_service.get_user_by_id.return_value = User(email="test@example.com")
        mock_task_service.update_task_for_user.return_value = None  # Task not found

        response = client.put(f"/api/{user_id}/tasks/{task_id}", json=update_data)

        assert response.status_code == 404  # Not found


def test_update_task_user_not_found(client):
    """Test updating a task for a non-existent user."""
    user_id = uuid4()
    task_id = uuid4()
    update_data = {"title": "Updated Task"}

    with patch('src.api.tasks.jwt_auth_scheme') as mock_auth, \
         patch('src.api.tasks.UserService') as mock_user_service:

        mock_auth.return_value = {"user_id": str(user_id)}
        mock_user_service.get_user_by_id.return_value = None  # User not found

        response = client.put(f"/api/{user_id}/tasks/{task_id}", json=update_data)

        assert response.status_code == 404  # Not found


def test_update_task_invalid_data(client):
    """Test updating a task with invalid data."""
    user_id = uuid4()
    task_id = uuid4()
    update_data = {"title": ""}  # Invalid: empty title

    with patch('src.api.tasks.jwt_auth_scheme') as mock_auth, \
         patch('src.api.tasks.UserService') as mock_user_service:

        mock_auth.return_value = {"user_id": str(user_id)}
        mock_user_service.get_user_by_id.return_value = User(email="test@example.com")

        response = client.put(f"/api/{user_id}/tasks/{task_id}", json=update_data)

        # Should return 422 Unprocessable Entity due to validation error
        assert response.status_code == 422


def test_update_task_partial_update(client):
    """Test updating only some fields of a task."""
    user_id = uuid4()
    task_id = uuid4()
    update_data = {
        "description": "Updated description only"
    }

    with patch('src.api.tasks.jwt_auth_scheme') as mock_auth, \
         patch('src.api.tasks.TaskService') as mock_task_service, \
         patch('src.api.tasks.UserService') as mock_user_service:

        mock_auth.return_value = {"user_id": str(user_id)}
        mock_user_service.get_user_by_id.return_value = User(email="test@example.com")

        updated_task = Task(
            user_id=user_id,
            title="Original Title",  # Title unchanged
            description="Updated description only"  # Description updated
        )
        mock_task_service.update_task_for_user.return_value = updated_task

        response = client.put(f"/api/{user_id}/tasks/{task_id}", json=update_data)

        assert response.status_code == 200  # OK
        data = response.json()
        assert data["title"] == "Original Title"
        assert data["description"] == "Updated description only"