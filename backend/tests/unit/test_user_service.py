import pytest
from unittest.mock import Mock, MagicMock
from uuid import UUID, uuid4

from src.models.user import User, UserCreate, UserUpdate
from src.services.user_service import UserService


def test_get_user_by_id_found():
    """Test getting a user by ID when the user exists."""
    mock_session = Mock()
    expected_user = User(email="test@example.com")

    mock_statement = Mock()
    mock_exec_result = Mock()
    mock_exec_result.first.return_value = expected_user

    # Mock the select function to return our mock statement
    import src.services.user_service as user_service_module
    original_select = user_service_module.select
    mock_select_func = Mock(return_value=mock_statement)

    # Patch select temporarily
    user_service_module.select = mock_select_func
    mock_session.exec.return_value = mock_exec_result

    result = UserService.get_user_by_id(mock_session, uuid4())

    assert result == expected_user
    mock_select_func.assert_called_once()
    mock_session.exec.assert_called_once()

    # Restore original select
    user_service_module.select = original_select


def test_get_user_by_id_not_found():
    """Test getting a user by ID when the user does not exist."""
    mock_session = Mock()

    mock_statement = Mock()
    mock_exec_result = Mock()
    mock_exec_result.first.return_value = None

    import src.services.user_service as user_service_module
    original_select = user_service_module.select
    mock_select_func = Mock(return_value=mock_statement)

    user_service_module.select = mock_select_func
    mock_session.exec.return_value = mock_exec_result

    result = UserService.get_user_by_id(mock_session, uuid4())

    assert result is None

    user_service_module.select = original_select


def test_get_user_by_email_found():
    """Test getting a user by email when the user exists."""
    mock_session = Mock()
    expected_user = User(email="test@example.com")

    mock_statement = Mock()
    mock_exec_result = Mock()
    mock_exec_result.first.return_value = expected_user

    import src.services.user_service as user_service_module
    original_select = user_service_module.select
    mock_select_func = Mock(return_value=mock_statement)

    user_service_module.select = mock_select_func
    mock_session.exec.return_value = mock_exec_result

    result = UserService.get_user_by_email(mock_session, "test@example.com")

    assert result == expected_user

    user_service_module.select = original_select


def test_create_user_success():
    """Test creating a user successfully."""
    mock_session = Mock()
    user_create = UserCreate(email="test@example.com")

    result = UserService.create_user(mock_session, user_create)

    # Verify the user was created with the right data
    assert result.email == "test@example.com"
    assert result.id is not None
    assert isinstance(result, User)

    # Verify session methods were called
    mock_session.add.assert_called()
    mock_session.commit.assert_called()
    mock_session.refresh.assert_called()


def test_create_user_invalid_data():
    """Test creating a user with invalid data raises an exception."""
    mock_session = Mock()
    user_create = UserCreate(email="invalid-email")  # Invalid email

    with pytest.raises(ValueError, match="Invalid user data"):
        UserService.create_user(mock_session, user_create)


def test_user_exists_true():
    """Test that user_exists returns True when user exists."""
    mock_session = Mock()
    user_id = uuid4()

    # Mock the get_user_by_id method to return a user
    original_get_user = UserService.get_user_by_id
    UserService.get_user_by_id = Mock(return_value=User(email="test@example.com"))

    result = UserService.user_exists(mock_session, user_id)

    assert result is True

    # Restore original method
    UserService.get_user_by_id = original_get_user


def test_user_exists_false():
    """Test that user_exists returns False when user does not exist."""
    mock_session = Mock()
    user_id = uuid4()

    # Mock the get_user_by_id method to return None
    original_get_user = UserService.get_user_by_id
    UserService.get_user_by_id = Mock(return_value=None)

    result = UserService.user_exists(mock_session, user_id)

    assert result is False

    # Restore original method
    UserService.get_user_by_id = original_get_user