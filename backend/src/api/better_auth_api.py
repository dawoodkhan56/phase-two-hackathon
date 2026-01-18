"""
Better Auth API Endpoints for the Todo Backend API

This module provides API endpoints for Better Auth integration,
including enhanced error handling for 401 responses.
"""

from fastapi import APIRouter, Depends, HTTPException, status, Request
from typing import Dict, Any, Optional
from datetime import datetime, timezone
from uuid import UUID
import time

from sqlmodel import Session

from src.config.database import get_session
from src.auth.better_auth import (
    better_auth_scheme,
    get_current_user_id_from_better_auth,
    require_authenticated_user,
    require_user_permission
)
from src.models.user import UserResponse
from src.services.user_service import UserService
from src.models.schemas import TokenResponse
from src.auth.utils import create_access_token, verify_token
from src.config.better_auth_config import better_auth_config


router = APIRouter(prefix="/api/v1/better-auth", tags=["better-auth"])


@router.post("/token/validate", response_model=Dict[str, Any])
async def validate_token(
    request: Request,
    token_data: Dict[str, Any] = Depends(require_authenticated_user),
    session: Session = Depends(get_session)
):
    """
    Validate a Better Auth token and return user information.

    Args:
        request: The incoming request object
        token_data: JWT token data containing user information
        session: Database session

    Returns:
        Dictionary containing token validation result and user info
    """
    try:
        user_id = token_data.get("user_id") or token_data.get("sub")

        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail={
                    "error": "INVALID_TOKEN",
                    "message": "Token does not contain valid user information",
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                    "path": str(request.url.path),
                    "method": request.method
                },
                headers={"WWW-Authenticate": "Bearer"},
            )

        # Verify that the user exists in the database
        user = UserService.get_user_by_id(session, UUID(str(user_id)))
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail={
                    "error": "USER_NOT_FOUND",
                    "message": "User associated with token does not exist",
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                    "path": str(request.url.path),
                    "method": request.method
                },
                headers={"WWW-Authenticate": "Bearer"},
            )

        return {
            "valid": True,
            "user_id": str(user.id),
            "email": user.email,
            "expires_at": token_data.get("exp"),
            "issued_at": token_data.get("iat"),
            "token_type": token_data.get("token_type", "Bearer"),
            "timestamp": datetime.now(timezone.utc).isoformat()
        }

    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={
                "error": "TOKEN_VALIDATION_ERROR",
                "message": f"Error validating token: {str(e)}",
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "path": str(request.url.path),
                "method": request.method
            },
            headers={"WWW-Authenticate": "Bearer"},
        )


@router.get("/session", response_model=Dict[str, Any])
async def get_session_info(
    token_data: Dict[str, Any] = Depends(require_authenticated_user),
    session: Session = Depends(get_session)
):
    """
    Get session information for the authenticated user.

    Args:
        token_data: JWT token data containing user information
        session: Database session

    Returns:
        Dictionary containing session information
    """
    try:
        user_id = token_data.get("user_id") or token_data.get("sub")

        user = UserService.get_user_by_id(session, UUID(str(user_id)))
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail={
                    "error": "USER_NOT_FOUND",
                    "message": "Session user does not exist",
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                    "path": str(request.url.path),
                    "method": request.method
                },
                headers={"WWW-Authenticate": "Bearer"},
            )

        return {
            "user_id": str(user.id),
            "email": user.email,
            "name": getattr(user, 'name', None),  # assuming user model has a name field
            "session_active": True,
            "token_issued_at": token_data.get("iat"),
            "token_expires_at": token_data.get("exp"),
            "timestamp": datetime.now(timezone.utc).isoformat()
        }

    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={
                "error": "SESSION_ERROR",
                "message": f"Error retrieving session info: {str(e)}",
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "path": str(request.url.path),
                "method": request.method
            },
            headers={"WWW-Authenticate": "Bearer"},
        )


@router.post("/refresh", response_model=TokenResponse)
async def refresh_token(
    request: Request,
    token_data: Dict[str, Any] = Depends(require_authenticated_user),
    session: Session = Depends(get_session)
):
    """
    Refresh the Better Auth token.

    Args:
        request: The incoming request object
        token_data: Current JWT token data
        session: Database session

    Returns:
        TokenResponse with new access token
    """
    try:
        user_id = token_data.get("user_id") or token_data.get("sub")

        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail={
                    "error": "INVALID_TOKEN",
                    "message": "Cannot refresh invalid token",
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                    "path": str(request.url.path),
                    "method": request.method
                },
                headers={"WWW-Authenticate": "Bearer"},
            )

        # Verify that the user exists in the database
        user = UserService.get_user_by_id(session, UUID(str(user_id)))
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail={
                    "error": "USER_NOT_FOUND",
                    "message": "User associated with token does not exist",
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                    "path": str(request.url.path),
                    "method": request.method
                },
                headers={"WWW-Authenticate": "Bearer"},
            )

        # Create a new access token
        new_token = create_access_token(
            data={"user_id": str(user.id), "email": user.email}
        )

        return TokenResponse(access_token=new_token, token_type="bearer")

    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={
                "error": "REFRESH_ERROR",
                "message": f"Error refreshing token: {str(e)}",
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "path": str(request.url.path),
                "method": request.method
            },
            headers={"WWW-Authenticate": "Bearer"},
        )


@router.get("/user/me", response_model=UserResponse)
async def get_current_user_better_auth(
    current_user_id: str = Depends(get_current_user_id_from_better_auth),
    session: Session = Depends(get_session)
):
    """
    Get current user information based on Better Auth token.

    Args:
        current_user_id: ID of the current user (extracted from Better Auth token)
        session: Database session

    Returns:
        UserResponse: Current user's information
    """
    try:
        user = UserService.get_user_by_id(session, UUID(current_user_id))
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail={
                    "error": "USER_NOT_FOUND",
                    "message": "Current user does not exist",
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                    "path": str(request.url.path),
                    "method": request.method
                },
                headers={"WWW-Authenticate": "Bearer"},
            )

        return UserResponse.from_user(user)

    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={
                "error": "USER_INFO_ERROR",
                "message": f"Error retrieving user information: {str(e)}",
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "path": str(request.url.path),
                "method": request.method
            },
            headers={"WWW-Authenticate": "Bearer"},
        )


@router.post("/logout")
async def logout(
    request: Request,
    current_user_id: str = Depends(get_current_user_id_from_better_auth)
):
    """
    Logout the current user (invalidate session).

    Args:
        request: The incoming request object
        current_user_id: ID of the current user

    Returns:
        Dictionary confirming logout
    """
    # In a real implementation, you might want to add the token to a blacklist
    # or invalidate it in some way, but for now we just confirm logout

    return {
        "logged_out": True,
        "user_id": current_user_id,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


@router.get("/permissions/check")
async def check_permissions(
    token_data: Dict[str, Any] = Depends(require_authenticated_user),
    session: Session = Depends(get_session)
):
    """
    Check the permissions of the authenticated user.

    Args:
        token_data: JWT token data containing user information
        session: Database session

    Returns:
        Dictionary containing user permissions
    """
    try:
        user_id = token_data.get("user_id") or token_data.get("sub")

        user = UserService.get_user_by_id(session, UUID(str(user_id)))
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail={
                    "error": "USER_NOT_FOUND",
                    "message": "Current user does not exist",
                    "timestamp": datetime.now(timezone.utc).isoformat(),
                    "path": str(request.url.path),
                    "method": request.method
                },
                headers={"WWW-Authenticate": "Bearer"},
            )

        # Extract permissions from token or database (token takes precedence)
        permissions = token_data.get("permissions", [])
        roles = token_data.get("roles", ["user"])  # Default to "user" role

        return {
            "user_id": str(user.id),
            "email": user.email,
            "roles": roles,
            "permissions": permissions,
            "has_basic_access": True,
            "timestamp": datetime.now(timezone.utc).isoformat()
        }

    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={
                "error": "PERMISSION_CHECK_ERROR",
                "message": f"Error checking permissions: {str(e)}",
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "path": str(request.url.path),
                "method": request.method
            },
            headers={"WWW-Authenticate": "Bearer"},
        )


# Error handler for 401 errors specific to Better Auth
@router.get("/test-401")
async def test_401_error():
    """
    Endpoint to test 401 error handling with detailed error response.

    Returns:
        HTTPException with detailed 401 response
    """
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail={
            "error": "TEST_AUTH_ERROR",
            "message": "This is a test 401 error response from Better Auth",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "path": "/api/v1/better-auth/test-401",
            "method": "GET",
            "documentation_url": f"{better_auth_config.BETTER_AUTH_URL}/docs/authentication"
        },
        headers={"WWW-Authenticate": "Bearer"},
    )