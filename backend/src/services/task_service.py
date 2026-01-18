from typing import List, Optional
from sqlmodel import Session, select
from uuid import UUID

from src.models.task import Task, TaskCreate, TaskUpdate, TaskResponse
from src.models.user import User
from src.services.user_service import UserService


class TaskService:
    """
    Service class for task-related operations with user isolation.

    This class handles all business logic related to tasks,
    ensuring that users can only access their own tasks.
    """

    @staticmethod
    def get_tasks_by_user_id(session: Session, user_id: UUID) -> List[Task]:
        """
        Retrieve all tasks for a specific user.

        Args:
            session: Database session
            user_id: ID of the user whose tasks to retrieve

        Returns:
            List of Task objects belonging to the user
        """
        statement = select(Task).where(Task.user_id == user_id)
        tasks = session.execute(statement).all()
        return tasks

    @staticmethod
    def get_task_by_id_and_user(session: Session, task_id: UUID, user_id: UUID) -> Optional[Task]:
        """
        Retrieve a specific task for a specific user.

        Args:
            session: Database session
            task_id: ID of the task to retrieve
            user_id: ID of the user who should own the task

        Returns:
            Task object if found and belongs to user, None otherwise
        """
        statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
        task = session.execute(statement).first()
        return task

    @staticmethod
    def create_task_for_user(session: Session, user_id: UUID, task_create: TaskCreate) -> Optional[Task]:
        """
        Create a new task for a specific user.

        Args:
            session: Database session
            user_id: ID of the user to create the task for
            task_create: Task creation data

        Returns:
            Created Task object if successful, None if user doesn't exist
        """
        if not task_create.validate():
            raise ValueError("Invalid task data")

        # Verify user exists
        user = UserService.get_user_by_id(session, user_id)
        if not user:
            return None

        task = Task(
            user_id=user_id,
            title=task_create.title,
            description=task_create.description,
            due_date=task_create.due_date,
            is_completed=task_create.is_completed
        )
        session.add(task)
        session.commit()
        session.refresh(task)
        return task

    @staticmethod
    def update_task_for_user(session: Session, task_id: UUID, user_id: UUID, task_update: TaskUpdate) -> Optional[Task]:
        """
        Update an existing task for a specific user.

        Args:
            session: Database session
            task_id: ID of the task to update
            user_id: ID of the user who owns the task
            task_update: Task update data

        Returns:
            Updated Task object if successful, None if task doesn't exist or doesn't belong to user
        """
        if task_update and not task_update.validate():
            raise ValueError("Invalid task update data")

        task = TaskService.get_task_by_id_and_user(session, task_id, user_id)
        if not task:
            return None

        # Update fields if provided
        if task_update.title is not None:
            task.title = task_update.title
        if task_update.description is not None:
            task.description = task_update.description
        if task_update.due_date is not None:
            task.due_date = task_update.due_date
        if task_update.is_completed is not None:
            task.is_completed = task_update.is_completed

        from datetime import datetime
        task.updated_at = datetime.utcnow()
        session.add(task)
        session.commit()
        session.refresh(task)
        return task

    @staticmethod
    def delete_task_for_user(session: Session, task_id: UUID, user_id: UUID) -> bool:
        """
        Delete a task for a specific user.

        Args:
            session: Database session
            task_id: ID of the task to delete
            user_id: ID of the user who owns the task

        Returns:
            True if task was deleted, False if task doesn't exist or doesn't belong to user
        """
        task = TaskService.get_task_by_id_and_user(session, task_id, user_id)
        if not task:
            return False

        session.delete(task)
        session.commit()
        return True

    @staticmethod
    def toggle_task_completion_for_user(session: Session, task_id: UUID, user_id: UUID) -> Optional[Task]:
        """
        Toggle the completion status of a task for a specific user.

        Args:
            session: Database session
            task_id: ID of the task to toggle
            user_id: ID of the user who owns the task

        Returns:
            Updated Task object if successful, None if task doesn't exist or doesn't belong to user
        """
        task = TaskService.get_task_by_id_and_user(session, task_id, user_id)
        if not task:
            return None

        task.is_completed = not task.is_completed
        from datetime import datetime
        task.updated_at = datetime.utcnow()
        session.add(task)
        session.commit()
        session.refresh(task)
        return task

    @staticmethod
    def task_belongs_to_user(session: Session, task_id: UUID, user_id: UUID) -> bool:
        """
        Check if a task belongs to a user.

        Args:
            session: Database session
            task_id: ID of the task to check
            user_id: ID of the user to check ownership

        Returns:
            True if task belongs to user, False otherwise
        """
        task = TaskService.get_task_by_id_and_user(session, task_id, user_id)
        return task is not None