"""
Custom exceptions for the Todo Backend API.

This module defines all custom exception classes used throughout the application.
"""


class BaseTodoException(Exception):
    """Base exception class for all Todo application exceptions."""

    def __init__(self, message: str, error_code: str = "GENERIC_ERROR"):
        self.message = message
        self.error_code = error_code
        super().__init__(self.message)


class AuthenticationError(BaseTodoException):
    """Raised when authentication fails."""

    def __init__(self, message: str = "Authentication failed"):
        super().__init__(message, "AUTHENTICATION_ERROR")


class AuthorizationError(BaseTodoException):
    """Raised when authorization fails."""

    def __init__(self, message: str = "Not authorized"):
        super().__init__(message, "AUTHORIZATION_ERROR")


class UserNotFoundError(BaseTodoException):
    """Raised when a user is not found."""

    def __init__(self, message: str = "User not found"):
        super().__init__(message, "USER_NOT_FOUND")


class TaskNotFoundError(BaseTodoException):
    """Raised when a task is not found."""

    def __init__(self, message: str = "Task not found"):
        super().__init__(message, "TASK_NOT_FOUND")


class TaskOwnershipError(BaseTodoException):
    """Raised when a user tries to access a task that doesn't belong to them."""

    def __init__(self, message: str = "Task does not belong to user"):
        super().__init__(message, "TASK_OWNERSHIP_ERROR")


class ValidationError(BaseTodoException):
    """Raised when data validation fails."""

    def __init__(self, message: str = "Validation failed"):
        super().__init__(message, "VALIDATION_ERROR")


class DatabaseError(BaseTodoException):
    """Raised when a database operation fails."""

    def __init__(self, message: str = "Database operation failed"):
        super().__init__(message, "DATABASE_ERROR")


class DuplicateResourceError(BaseTodoException):
    """Raised when trying to create a resource that already exists."""

    def __init__(self, message: str = "Resource already exists"):
        super().__init__(message, "DUPLICATE_RESOURCE_ERROR")


class InvalidTokenError(BaseTodoException):
    """Raised when a JWT token is invalid or expired."""

    def __init__(self, message: str = "Invalid or expired token"):
        super().__init__(message, "INVALID_TOKEN_ERROR")