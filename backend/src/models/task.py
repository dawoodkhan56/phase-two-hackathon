from typing import Optional
from sqlmodel import Field, SQLModel, Relationship
from uuid import UUID, uuid4
from datetime import datetime
from enum import Enum

from src.models.base import BaseSQLModel
from src.models.user import User


class TaskStatus(str, Enum):
    """
    Enum for task statuses.
    """
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"


class Task(BaseSQLModel, table=True):
    """
    Task model representing a user's todo item in the system.

    This model stores task information linked to a specific user.
    """
    __tablename__ = "tasks"

    user_id: UUID = Field(foreign_key="users.id", nullable=False, sa_column_kwargs={"index": True})
    title: str = Field(sa_column_kwargs={"nullable": False, "max_length": 255})
    description: Optional[str] = Field(default=None)
    due_date: Optional[datetime] = Field(default=None, sa_column_kwargs={"index": True})
    is_completed: bool = Field(default=False, sa_column_kwargs={"server_default": "false", "index": True})

    # Relationship to user
    user: User = Relationship(back_populates="tasks")

    def __repr__(self) -> str:
        return f"<Task(id={self.id}, title='{self.title}', user_id={self.user_id})>"

    def __str__(self) -> str:
        return f"Task: {self.title}"

    def mark_complete(self) -> None:
        """
        Mark the task as completed.
        """
        self.is_completed = True
        self.updated_at = datetime.utcnow()

    def mark_incomplete(self) -> None:
        """
        Mark the task as incomplete.
        """
        self.is_completed = False
        self.updated_at = datetime.utcnow()

    def toggle_completion(self) -> bool:
        """
        Toggle the completion status of the task.

        Returns:
            bool: New completion status
        """
        self.is_completed = not self.is_completed
        self.updated_at = datetime.utcnow()
        return self.is_completed


class TaskBase(SQLModel):
    """
    Base schema for task models.
    """
    title: str
    description: Optional[str] = None
    due_date: Optional[datetime] = None


class TaskCreate(TaskBase):
    """
    Schema for creating new tasks.

    This is used for validation when creating task objects.
    """
    title: str
    is_completed: bool = False

    def validate(self) -> bool:
        """
        Validate the task data before creation.

        Returns:
            bool: True if data is valid, False otherwise
        """
        if not self.title or len(self.title.strip()) == 0:
            return False
        if len(self.title) > 255:
            return False
        return True


class TaskUpdate(SQLModel):
    """
    Schema for updating existing tasks.

    This is used for validation when updating task objects.
    """
    title: Optional[str] = None
    description: Optional[str] = None
    due_date: Optional[datetime] = None
    is_completed: Optional[bool] = None

    def validate(self) -> bool:
        """
        Validate the task data before update.

        Returns:
            bool: True if data is valid, False otherwise
        """
        if self.title is not None:
            if len(self.title) > 255:
                return False
        return True


class TaskResponse(SQLModel):
    """
    Schema for task responses to the API.

    This provides a clean API response format for tasks.
    """
    id: UUID
    user_id: UUID
    title: str
    description: Optional[str] = None
    due_date: Optional[datetime] = None
    is_completed: bool
    created_at: datetime
    updated_at: Optional[datetime] = None

    @classmethod
    def from_task(cls, task: Task):
        """
        Create a TaskResponse from a Task model instance.

        Args:
            task: Task model instance

        Returns:
            TaskResponse: Response schema instance
        """
        return cls(
            id=task.id,
            user_id=task.user_id,
            title=task.title,
            description=task.description,
            due_date=task.due_date,
            is_completed=task.is_completed,
            created_at=task.created_at,
            updated_at=task.updated_at
        )


    @classmethod
    def from_task(cls, task: Task):
        """
        Create a TaskResponse from a Task model instance.

        Args:
            task: Task model instance

        Returns:
            TaskResponse: Response schema instance
        """
        return cls(
            id=task.id,
            user_id=task.user_id,
            title=task.title,
            description=task.description,
            due_date=task.due_date,
            is_completed=task.is_completed,
            created_at=task.created_at,
            updated_at=task.updated_at
        )