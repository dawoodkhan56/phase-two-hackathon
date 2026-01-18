from fastapi import Depends, HTTPException, status
from typing import Dict, Any
from uuid import UUID

from src.auth.middleware import jwt_auth_scheme
from src.auth.better_auth import better_auth_scheme, get_current_user_id_from_better_auth
from src.auth.utils import get_current_user_id
from src.config.database import get_session
from sqlmodel import Session


async def get_current_user_id_from_token(
    token_data: Dict[str, Any] = Depends(better_auth_scheme)
) -> str:
    """
    Extract the current user ID from the Better Auth JWT token.

    Args:
        token_data: JWT token data containing user information from Better Auth

    Returns:
        str: Current user ID

    Raises:
        HTTPException: If unable to extract user ID from token
    """
    user_id = get_current_user_id(token_data.get("sub", ""))

    from datetime import datetime

    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={
                "error": "INVALID_CREDENTIALS",
                "message": "Could not validate credentials",
                "timestamp": datetime.utcnow().isoformat() + "Z"
            },
            headers={"WWW-Authenticate": "Bearer"},
        )

    return user_id


async def get_current_user_id_from_better_auth_token(
    token_data: Dict[str, Any] = Depends(better_auth_scheme)
) -> str:
    """
    Extract the current user ID from the Better Auth JWT token with enhanced error handling.

    Args:
        token_data: JWT token data containing user information from Better Auth

    Returns:
        str: Current user ID

    Raises:
        HTTPException: If unable to extract user ID from token with detailed error info
    """
    from datetime import datetime

    user_id = token_data.get("user_id") or token_data.get("sub")

    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={
                "error": "INVALID_TOKEN",
                "message": "Could not extract user ID from Better Auth token",
                "timestamp": datetime.utcnow().isoformat() + "Z"
            },
            headers={"WWW-Authenticate": "Bearer"},
        )

    return str(user_id)


async def require_same_user_or_admin(
    user_id: UUID,
    current_user_id: str = Depends(get_current_user_id_from_token)
) -> None:
    """
    Verify that the requested user ID matches the current user ID or user is admin.

    This dependency ensures that users can only access their own resources.

    Args:
        user_id: The user ID being requested
        current_user_id: The ID of the currently authenticated user

    Raises:
        HTTPException: If the current user is not authorized to access the requested resource
    """
    if str(user_id) != current_user_id:
        # Check if user has admin role (if roles are implemented)
        # For now, we'll just deny access
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this resource"
        )


async def verify_user_owns_resource(
    resource_user_id: UUID,
    current_user_id: str = Depends(get_current_user_id_from_token)
) -> None:
    """
    Verify that the current user owns the resource they're trying to access.

    Args:
        resource_user_id: The user ID associated with the resource
        current_user_id: The ID of the currently authenticated user

    Raises:
        HTTPException: If the current user does not own the resource
    """
    if str(resource_user_id) != current_user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Resource does not belong to the current user"
        )


def get_user_role(token_data: Dict[str, Any] = Depends(jwt_auth_scheme)) -> str:
    """
    Extract the user role from the JWT token.

    Args:
        token_data: JWT token data containing user information

    Returns:
        str: User role, defaults to 'user' if not specified
    """
    return token_data.get("role", "user")


def require_role(required_role: str):
    """
    Create a dependency that requires a specific user role.

    Args:
        required_role: The role required to access the resource

    Returns:
        Callable: A dependency function that checks the user role
    """
    def role_checker(current_role: str = Depends(get_user_role)) -> None:
        if current_role != required_role and current_role != "admin":
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Role '{required_role}' or 'admin' required to access this resource"
            )

    return role_checker