from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from uuid import UUID

from sqlmodel import Session

from src.config.database import get_session
from src.auth.middleware import jwt_auth_scheme
from src.auth.utils import get_current_user_id
from src.models.schemas import TaskCreate, TaskUpdate, TaskResponse, TaskToggleComplete, ErrorResponse
from src.models.task import Task
from src.services.task_service import TaskService
from src.services.user_service import UserService

router = APIRouter(prefix="/api/{user_id}", tags=["tasks"])


@router.get("/tasks", response_model=List[TaskResponse])
async def get_user_tasks(
    user_id: UUID,
    token_data: dict = Depends(jwt_auth_scheme),
    session: Session = Depends(get_session)
):
    """
    Retrieve all tasks for a specific user.

    Args:
        user_id: The ID of the user whose tasks to retrieve
        token_data: JWT token data containing user information
        session: Database session

    Returns:
        List of TaskResponse objects representing the user's tasks

    Raises:
        HTTPException: If user is not authenticated or not authorized to access these tasks
    """
    # Verify that the user in the token matches the requested user_id
    current_user_id = token_data.get("user_id")
    if current_user_id != str(user_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access these tasks"
        )

    # Verify that the user exists
    user = UserService.get_user_by_id(session, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    # Get tasks for the user
    tasks = TaskService.get_tasks_by_user_id(session, user_id)
    return [TaskResponse.from_task(task) for task in tasks]


@router.post("/tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
async def create_task(
    user_id: UUID,
    task_create: TaskCreate,
    token_data: dict = Depends(jwt_auth_scheme),
    session: Session = Depends(get_session)
):
    """
    Create a new task for a specific user.

    Args:
        user_id: The ID of the user to create the task for
        task_create: Task creation data
        token_data: JWT token data containing user information
        session: Database session

    Returns:
        TaskResponse object representing the created task

    Raises:
        HTTPException: If user is not authenticated, not authorized, or user doesn't exist
    """
    # Verify that the user in the token matches the requested user_id
    current_user_id = token_data.get("user_id")
    if current_user_id != str(user_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to create tasks for this user"
        )

    # Verify that the user exists
    user = UserService.get_user_by_id(session, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    # Create the task
    task = TaskService.create_task_for_user(session, user_id, task_create)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Failed to create task"
        )

    return task


@router.put("/tasks/{task_id}", response_model=TaskResponse)
async def update_task(
    user_id: UUID,
    task_id: UUID,
    task_update: TaskUpdate,
    token_data: dict = Depends(jwt_auth_scheme),
    session: Session = Depends(get_session)
):
    """
    Update an existing task for a specific user.

    Args:
        user_id: The ID of the user who owns the task
        task_id: The ID of the task to update
        task_update: Task update data
        token_data: JWT token data containing user information
        session: Database session

    Returns:
        TaskResponse object representing the updated task

    Raises:
        HTTPException: If user is not authenticated, not authorized, or task doesn't exist
    """
    # Verify that the user in the token matches the requested user_id
    current_user_id = token_data.get("user_id")
    if current_user_id != str(user_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this task"
        )

    # Verify that the user exists
    user = UserService.get_user_by_id(session, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    # Update the task
    task = TaskService.update_task_for_user(session, task_id, user_id, task_update)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found or does not belong to user"
        )

    return task


@router.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    user_id: UUID,
    task_id: UUID,
    token_data: dict = Depends(jwt_auth_scheme),
    session: Session = Depends(get_session)
):
    """
    Delete an existing task for a specific user.

    Args:
        user_id: The ID of the user who owns the task
        task_id: The ID of the task to delete
        token_data: JWT token data containing user information
        session: Database session

    Raises:
        HTTPException: If user is not authenticated, not authorized, or task doesn't exist
    """
    # Verify that the user in the token matches the requested user_id
    current_user_id = token_data.get("user_id")
    if current_user_id != str(user_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this task"
        )

    # Verify that the user exists
    user = UserService.get_user_by_id(session, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    # Delete the task
    success = TaskService.delete_task_for_user(session, task_id, user_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found or does not belong to user"
        )

    # Return 204 No Content on successful deletion
    return


@router.patch("/tasks/{task_id}/complete", response_model=TaskResponse)
async def toggle_task_completion(
    user_id: UUID,
    task_id: UUID,
    task_toggle: TaskToggleComplete,
    token_data: dict = Depends(jwt_auth_scheme),
    session: Session = Depends(get_session)
):
    """
    Toggle the completion status of a task for a specific user.

    Args:
        user_id: The ID of the user who owns the task
        task_id: The ID of the task to toggle completion for
        task_toggle: Task completion toggle data
        token_data: JWT token data containing user information
        session: Database session

    Returns:
        TaskResponse object representing the updated task

    Raises:
        HTTPException: If user is not authenticated, not authorized, or task doesn't exist
    """
    # Verify that the user in the token matches the requested user_id
    current_user_id = token_data.get("user_id")
    if current_user_id != str(user_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to toggle completion for this task"
        )

    # Verify that the user exists
    user = UserService.get_user_by_id(session, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    # Toggle task completion
    task = TaskService.toggle_task_completion_for_user(session, task_id, user_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found or does not belong to user"
        )

    return task