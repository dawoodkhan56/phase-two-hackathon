import pytest
from datetime import datetime
from uuid import UUID

from src.models.user import User, UserCreate, UserUpdate


def test_user_creation():
    """Test creating a User instance."""
    user_data = {
        "email": "test@example.com"
    }

    user = User(**user_data)

    assert user.email == "test@example.com"
    assert user.id is not None  # UUID should be auto-generated
    assert isinstance(user.id, UUID)
    assert user.created_at is not None
    assert isinstance(user.created_at, datetime)


def test_user_validate_email_valid():
    """Test email validation with a valid email."""
    valid_email = "user@example.com"
    assert User.validate_email(valid_email) is True


def test_user_validate_email_invalid():
    """Test email validation with an invalid email."""
    invalid_email = "invalid-email"
    assert User.validate_email(invalid_email) is False


def test_user_create_validation_valid():
    """Test UserCreate validation with valid data."""
    user_create = UserCreate(email="test@example.com")
    assert user_create.validate() is True


def test_user_create_validation_invalid():
    """Test UserCreate validation with invalid data."""
    user_create = UserCreate(email="invalid-email")
    assert user_create.validate() is False


def test_user_update_validation_valid():
    """Test UserUpdate validation with valid data."""
    user_update = UserUpdate(email="test@example.com")
    assert user_update.validate() is True


def test_user_update_validation_invalid():
    """Test UserUpdate validation with invalid data."""
    user_update = UserUpdate(email="invalid-email")
    assert user_update.validate() is False


def test_user_update_validation_optional():
    """Test UserUpdate validation with no data (should be valid)."""
    user_update = UserUpdate()
    assert user_update.validate() is True