import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch
from uuid import uuid4
from datetime import datetime

from src.main import app
from src.models.user import User
from src.models.task import Task, TaskCreate


@pytest.fixture
def client():
    """Create a test client for the API."""
    with TestClient(app) as test_client:
        yield test_client


def test_create_task_success(client):
    """Test successfully creating a task for a user."""
    user_id = uuid4()
    task_data = {
        "title": "New Task",
        "description": "Task description",
        "due_date": datetime.utcnow().isoformat()
    }

    with patch('src.api.tasks.jwt_auth_scheme') as mock_auth, \
         patch('src.api.tasks.TaskService') as mock_task_service, \
         patch('src.api.tasks.UserService') as mock_user_service:

        # Set up mock return values
        mock_auth.return_value = {"user_id": str(user_id)}
        mock_user_service.get_user_by_id.return_value = User(email="test@example.com")

        created_task = Task(
            user_id=user_id,
            title="New Task",
            description="Task description"
        )
        mock_task_service.create_task_for_user.return_value = created_task

        response = client.post(f"/api/{user_id}/tasks", json=task_data)

        assert response.status_code == 201  # Created
        data = response.json()
        assert data["title"] == "New Task"
        assert data["user_id"] == str(user_id)


def test_create_task_unauthorized_different_user(client):
    """Test that a user cannot create tasks for another user."""
    user_id = uuid4()
    other_user_id = uuid4()
    task_data = {"title": "New Task"}

    with patch('src.api.tasks.jwt_auth_scheme') as mock_auth:
        mock_auth.return_value = {"user_id": str(other_user_id)}

        response = client.post(f"/api/{user_id}/tasks", json=task_data)

        assert response.status_code == 403  # Forbidden


def test_create_task_user_not_found(client):
    """Test creating a task for a non-existent user."""
    user_id = uuid4()
    task_data = {"title": "New Task"}

    with patch('src.api.tasks.jwt_auth_scheme') as mock_auth, \
         patch('src.api.tasks.UserService') as mock_user_service:

        mock_auth.return_value = {"user_id": str(user_id)}
        mock_user_service.get_user_by_id.return_value = None

        response = client.post(f"/api/{user_id}/tasks", json=task_data)

        assert response.status_code == 404  # Not found


def test_create_task_missing_title(client):
    """Test creating a task with missing title (validation failure)."""
    user_id = uuid4()
    task_data = {"description": "Task without title"}

    with patch('src.api.tasks.jwt_auth_scheme') as mock_auth, \
         patch('src.api.tasks.UserService') as mock_user_service:

        mock_auth.return_value = {"user_id": str(user_id)}
        mock_user_service.get_user_by_id.return_value = User(email="test@example.com")

        response = client.post(f"/api/{user_id}/tasks", json=task_data)

        # Should return 422 Unprocessable Entity due to validation error
        assert response.status_code == 422


def test_create_task_invalid_data(client):
    """Test creating a task with invalid data."""
    user_id = uuid4()
    task_data = {"title": ""}  # Empty title should fail validation

    with patch('src.api.tasks.jwt_auth_scheme') as mock_auth, \
         patch('src.api.tasks.UserService') as mock_user_service:

        mock_auth.return_value = {"user_id": str(user_id)}
        mock_user_service.get_user_by_id.return_value = User(email="test@example.com")

        response = client.post(f"/api/{user_id}/tasks", json=task_data)

        # Should return 400 Bad Request due to validation error
        assert response.status_code == 400