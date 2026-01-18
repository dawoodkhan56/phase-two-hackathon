from typing import Optional, List
from pydantic import BaseModel
from datetime import datetime
from uuid import UUID


# User-related schemas
class UserBase(BaseModel):
    email: str


class UserCreate(UserBase):
    email: str

    def validate(self) -> bool:
        """
        Validate the user data before creation.

        Returns:
            bool: True if data is valid, False otherwise
        """
        import re
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, self.email) is not None


class UserUpdate(BaseModel):
    email: Optional[str] = None

    def validate(self) -> bool:
        """
        Validate the user data before update.

        Returns:
            bool: True if data is valid, False otherwise
        """
        if self.email:
            import re
            pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
            return re.match(pattern, self.email) is not None
        return True


class UserResponse(UserBase):
    id: UUID
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# Task-related schemas
class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    due_date: Optional[datetime] = None


class TaskCreate(TaskBase):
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


class TaskUpdate(BaseModel):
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


class TaskResponse(TaskBase):
    id: UUID
    user_id: UUID
    is_completed: bool
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class TaskToggleComplete(BaseModel):
    is_completed: Optional[bool] = None


# Error response schema
class ErrorResponse(BaseModel):
    error: str
    message: str
    details: Optional[dict] = None

    class Config:
        from_attributes = True


# Authentication-related schemas
class TokenResponse(BaseModel):
    access_token: str
    token_type: str

    class Config:
        from_attributes = True


# Generic response schema
class SuccessResponse(BaseModel):
    success: bool
    message: str
    data: Optional[dict] = None