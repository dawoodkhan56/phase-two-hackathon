from typing import Optional
from sqlmodel import Session, select, func
from uuid import UUID

from src.models.user import User, UserCreate, UserUpdate, UserResponse


class UserService:
    """
    Service class for user-related operations.

    This class handles all business logic related to users,
    including creation, retrieval, updating, and deletion.
    """

    @staticmethod
    def get_user_by_id(session: Session, user_id: UUID) -> Optional[User]:
        """
        Retrieve a user by their ID.

        Args:
            session: Database session
            user_id: ID of the user to retrieve

        Returns:
            User object if found, None otherwise
        """
        statement = select(User).where(User.id == user_id)
        user = session.execute(statement).first()
        return user

    @staticmethod
    def get_user_by_email(session: Session, email: str) -> Optional[User]:
        """
        Retrieve a user by their email.

        Args:
            session: Database session
            email: Email of the user to retrieve

        Returns:
            User object if found, None otherwise
        """
        statement = select(User).where(User.email == email)
        user = session.execute(statement).first()
        return user

    @staticmethod
    def create_user(session: Session, user_create: UserCreate) -> User:
        """
        Create a new user.

        Args:
            session: Database session
            user_create: User creation data

        Returns:
            Created User object
        """
        if not user_create.validate():
            raise ValueError("Invalid user data")

        user = User(
            email=user_create.email
        )
        session.add(user)
        session.commit()
        session.refresh(user)
        return user

    @staticmethod
    def update_user(session: Session, user_id: UUID, user_update: UserUpdate) -> Optional[User]:
        """
        Update an existing user.

        Args:
            session: Database session
            user_id: ID of the user to update
            user_update: User update data

        Returns:
            Updated User object if successful, None if user not found
        """
        if user_update and not user_update.validate():
            raise ValueError("Invalid user update data")

        user = UserService.get_user_by_id(session, user_id)
        if not user:
            return None

        # Update fields if provided
        if user_update.email is not None:
            user.email = user_update.email

        from datetime import datetime
        user.updated_at = datetime.utcnow()
        session.add(user)
        session.commit()
        session.refresh(user)
        return user

    @staticmethod
    def delete_user(session: Session, user_id: UUID) -> bool:
        """
        Delete a user.

        Args:
            session: Database session
            user_id: ID of the user to delete

        Returns:
            True if user was deleted, False if user not found
        """
        user = UserService.get_user_by_id(session, user_id)
        if not user:
            return False

        session.delete(user)
        session.commit()
        return True

    @staticmethod
    def user_exists(session: Session, user_id: UUID) -> bool:
        """
        Check if a user exists.

        Args:
            session: Database session
            user_id: ID of the user to check

        Returns:
            True if user exists, False otherwise
        """
        return UserService.get_user_by_id(session, user_id) is not None