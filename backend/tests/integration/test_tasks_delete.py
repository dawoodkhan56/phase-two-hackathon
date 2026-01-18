import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch
from uuid import uuid4

from src.main import app
from src.models.user import User


@pytest.fixture
def client():
    """Create a test client for the API."""
    with TestClient(app) as test_client:
        yield test_client


def test_delete_task_success(client):
    """Test successfully deleting a task for a user."""
    user_id = uuid4()
    task_id = uuid4()

    with patch('src.api.tasks.jwt_auth_scheme') as mock_auth, \
         patch('src.api.tasks.TaskService') as mock_task_service, \
         patch('src.api.tasks.UserService') as mock_user_service:

        # Set up mock return values
        mock_auth.return_value = {"user_id": str(user_id)}
        mock_user_service.get_user_by_id.return_value = User(email="test@example.com")
        mock_task_service.delete_task_for_user.return_value = True  # Deletion successful

        response = client.delete(f"/api/{user_id}/tasks/{task_id}")

        assert response.status_code == 204  # No Content


def test_delete_task_unauthorized_different_user(client):
    """Test that a user cannot delete another user's task."""
    user_id = uuid4()
    other_user_id = uuid4()
    task_id = uuid4()

    with patch('src.api.tasks.jwt_auth_scheme') as mock_auth:
        mock_auth.return_value = {"user_id": str(other_user_id)}

        response = client.delete(f"/api/{user_id}/tasks/{task_id}")

        assert response.status_code == 403  # Forbidden


def test_delete_task_not_found(client):
    """Test deleting a task that doesn't exist."""
    user_id = uuid4()
    task_id = uuid4()

    with patch('src.api.tasks.jwt_auth_scheme') as mock_auth, \
         patch('src.api.tasks.TaskService') as mock_task_service, \
         patch('src.api.tasks.UserService') as mock_user_service:

        mock_auth.return_value = {"user_id": str(user_id)}
        mock_user_service.get_user_by_id.return_value = User(email="test@example.com")
        mock_task_service.delete_task_for_user.return_value = False  # Task not found

        response = client.delete(f"/api/{user_id}/tasks/{task_id}")

        assert response.status_code == 404  # Not found


def test_delete_task_user_not_found(client):
    """Test deleting a task for a non-existent user."""
    user_id = uuid4()
    task_id = uuid4()

    with patch('src.api.tasks.jwt_auth_scheme') as mock_auth, \
         patch('src.api.tasks.UserService') as mock_user_service:

        mock_auth.return_value = {"user_id": str(user_id)}
        mock_user_service.get_user_by_id.return_value = None  # User not found

        response = client.delete(f"/api/{user_id}/tasks/{task_id}")

        assert response.status_code == 404  # Not found


def test_delete_task_invalid_user_id_format(client):
    """Test deleting a task with invalid user ID format."""
    invalid_user_id = "invalid-uuid-format"
    task_id = uuid4()

    # This should fail at the path parameter validation level
    response = client.delete(f"/api/{invalid_user_id}/tasks/{task_id}")

    # Depending on FastAPI's validation, this could be 422 or 404
    # Usually FastAPI will return 422 for validation errors
    assert response.status_code in [422, 404]


def test_delete_task_invalid_task_id_format(client):
    """Test deleting a task with invalid task ID format."""
    user_id = uuid4()
    invalid_task_id = "invalid-uuid-format"

    # This should fail at the path parameter validation level
    response = client.delete(f"/api/{user_id}/tasks/{invalid_task_id}")

    # Depending on FastAPI's validation, this could be 422 or 404
    # Usually FastAPI will return 422 for validation errors
    assert response.status_code in [422, 404]