from typing import Optional, List
from sqlmodel import Field, SQLModel, Relationship
from uuid import UUID, uuid4
from datetime import datetime
import re

from src.models.base import BaseSQLModel


class User(BaseSQLModel, table=True):
    """
    User model representing an authenticated user in the system.

    This model stores user information extracted from Better Auth JWT claims.
    """
    __tablename__ = "users"

    email: str = Field(sa_column_kwargs={"unique": True, "nullable": False, "index": True})

    @classmethod
    def validate_email(cls, email: str) -> bool:
        """
        Validate email format using regex.

        Args:
            email: Email address to validate

        Returns:
            bool: True if email format is valid, False otherwise
        """
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None

    def __repr__(self) -> str:
        return f"<User(id={self.id}, email='{self.email}')>"

    def __str__(self) -> str:
        return f"User: {self.email}"

    # Relationship to tasks
    tasks: List["Task"] = Relationship(back_populates="user")


class UserCreate(SQLModel):
    """
    Schema for creating new users.

    This is used for validation when creating user objects.
    """
    email: str

    def validate(self) -> bool:
        """
        Validate the user data before creation.

        Returns:
            bool: True if data is valid, False otherwise
        """
        return User.validate_email(self.email)


class UserUpdate(SQLModel):
    """
    Schema for updating existing users.

    This is used for validation when updating user objects.
    """
    email: Optional[str] = None

    def validate(self) -> bool:
        """
        Validate the user data before update.

        Returns:
            bool: True if data is valid, False otherwise
        """
        if self.email:
            return User.validate_email(self.email)
        return True


class UserResponse(SQLModel):
    """
    Schema for user responses to the API.

    This excludes sensitive information and provides a clean API response.
    """
    id: UUID
    email: str
    created_at: datetime
    updated_at: Optional[datetime] = None

    @classmethod
    def from_user(cls, user: User):
        """
        Create a UserResponse from a User model instance.

        Args:
            user: User model instance

        Returns:
            UserResponse: Response schema instance
        """
        return cls(
            id=user.id,
            email=user.email,
            created_at=user.created_at,
            updated_at=user.updated_at
        )