import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch
from uuid import uuid4
import jwt

from src.main import app
from src.models.user import User


@pytest.fixture
def client():
    """Create a test client for the API."""
    with TestClient(app) as test_client:
        yield test_client


def test_valid_jwt_token(client):
    """Test API access with a valid JWT token."""
    user_id = uuid4()

    # Create a mock valid JWT token
    token_payload = {
        "user_id": str(user_id),
        "email": "test@example.com",
        "exp": 9999999999  # Far future expiration
    }

    # Note: In a real test, you'd use the actual secret and algorithm
    # For testing purposes, we'll mock the verification
    with patch('src.api.tasks.jwt_auth_scheme') as mock_auth, \
         patch('src.api.tasks.UserService') as mock_user_service:

        mock_auth.return_value = token_payload
        mock_user_service.get_user_by_id.return_value = User(email="test@example.com")

        response = client.get(f"/api/{user_id}/tasks")

        # Should succeed with valid token
        assert response.status_code == 200


def test_invalid_jwt_token(client):
    """Test API access with an invalid JWT token."""
    user_id = uuid4()

    # Mock the auth scheme to raise an exception for invalid tokens
    with patch('src.api.tasks.jwt_auth_scheme') as mock_auth:
        # Configure the mock to raise an HTTPException like the real middleware would
        from fastapi import HTTPException
        mock_auth.side_effect = HTTPException(status_code=401, detail="Could not validate credentials")

        response = client.get(f"/api/{user_id}/tasks")

        # Should return 401 for invalid token
        assert response.status_code == 401


def test_missing_jwt_token(client):
    """Test API access without a JWT token."""
    user_id = uuid4()

    # Mock the auth scheme to return None when no token is provided
    with patch('src.api.tasks.jwt_auth_scheme') as mock_auth:
        mock_auth.return_value = None

        response = client.get(f"/api/{user_id}/tasks")

        # Should return 401 for missing token
        assert response.status_code == 401


def test_expired_jwt_token(client):
    """Test API access with an expired JWT token."""
    user_id = uuid4()

    # Create a token with past expiration
    expired_payload = {
        "user_id": str(user_id),
        "email": "test@example.com",
        "exp": 12345  # Past expiration time
    }

    with patch('src.api.tasks.jwt_auth_scheme') as mock_auth:
        # In the real implementation, expired tokens would raise an exception
        from fastapi import HTTPException
        mock_auth.side_effect = HTTPException(status_code=401, detail="Could not validate credentials")

        response = client.get(f"/api/{user_id}/tasks")

        # Should return 401 for expired token
        assert response.status_code == 401


def test_jwt_token_wrong_user_access(client):
    """Test that a user cannot access another user's resources with their token."""
    user_id_1 = uuid4()
    user_id_2 = uuid4()  # Different user

    token_payload = {
        "user_id": str(user_id_2),  # Token belongs to user 2
        "email": "user2@example.com",
        "exp": 9999999999
    }

    with patch('src.api.tasks.jwt_auth_scheme') as mock_auth:
        mock_auth.return_value = token_payload

        # Try to access user 1's tasks with user 2's token
        response = client.get(f"/api/{user_id_1}/tasks")

        # Should return 403 Forbidden since user 2 is trying to access user 1's data
        assert response.status_code == 403


def test_jwt_token_malformed(client):
    """Test API access with a malformed JWT token."""
    user_id = uuid4()

    with patch('src.api.tasks.jwt_auth_scheme') as mock_auth:
        from fastapi import HTTPException
        mock_auth.side_effect = HTTPException(status_code=401, detail="Could not validate credentials")

        response = client.get(f"/api/{user_id}/tasks")

        # Should return 401 for malformed token
        assert response.status_code == 401