"""
Better Auth Integration for the Todo Backend API

This module implements Better Auth integration for the backend API,
providing enhanced authentication with proper error handling.
"""

from fastapi import Depends, HTTPException, status, Request
from fastapi.security.http import HTTPBearer
from typing import Optional, Dict, Any
from jose import JWTError
from datetime import datetime, timezone
import time

from src.auth.utils import verify_token
from src.config.settings import settings
from src.config.better_auth_config import better_auth_config


class BetterAuthMiddleware:
    """
    Enhanced JWT authentication middleware compatible with Better Auth.

    This class handles the extraction and validation of JWT tokens from the Authorization header
    with improved error handling for 401 responses.
    """

    def __init__(self, auto_error: bool = True):
        """
        Initialize the Better Auth authentication middleware.

        Args:
            auto_error: Whether to raise HTTPException automatically on auth failure
        """
        self.auto_error = auto_error
        self.security = HTTPBearer(auto_error=False)  # Use auto_error=False to handle manually

    async def __call__(self, request: Request) -> Optional[Dict[str, Any]]:
        """
        Call method that validates the JWT token with Better Auth compatibility.

        Args:
            request: The incoming request object

        Returns:
            dict: Decoded token payload if valid, None if not authenticated and auto_error=False

        Raises:
            HTTPException: If token is invalid or missing and auto_error=True
        """
        # Extract authorization header
        authorization = request.headers.get("authorization")

        if not authorization:
            if self.auto_error:
                raise self._create_unauthorized_response(
                    detail="No authorization header provided",
                    request=request,
                    error_code="NO_AUTH_HEADER"
                )
            else:
                return None

        # Parse the authorization header
        if not authorization.startswith("Bearer "):
            if self.auto_error:
                raise self._create_unauthorized_response(
                    detail="Invalid authorization header format. Expected 'Bearer <token>'",
                    request=request,
                    error_code="INVALID_AUTH_FORMAT"
                )
            else:
                return None

        token = authorization[len("Bearer "):].strip()

        # Validate the token
        payload = verify_token(token)

        if payload is None:
            if self.auto_error:
                raise self._create_unauthorized_response(
                    detail="Invalid or expired token",
                    request=request,
                    error_code="INVALID_TOKEN"
                )
            else:
                return None

        # Additional validation: Check if token has required fields
        required_fields = ["user_id", "sub", "exp"]
        missing_fields = [field for field in required_fields if field not in payload]

        if missing_fields:
            if self.auto_error:
                raise self._create_unauthorized_response(
                    detail=f"Token is missing required fields: {', '.join(missing_fields)}",
                    request=request,
                    error_code="TOKEN_MISSING_FIELDS"
                )
            else:
                return None

        # Check if token is expired (additional check beyond verify_token)
        exp = payload.get("exp")
        if exp and isinstance(exp, (int, float)):
            current_time = int(time.time())
            if exp < current_time:
                if self.auto_error:
                    raise self._create_unauthorized_response(
                        detail="Token has expired",
                        request=request,
                        error_code="TOKEN_EXPIRED"
                    )
                else:
                    return None

        return payload

    def _create_unauthorized_response(self, detail: str, request: Request, error_code: str) -> HTTPException:
        """
        Create a standardized 401 Unauthorized response with detailed information.

        Args:
            detail: Detail message for the error
            request: The incoming request object
            error_code: Specific error code for the authentication issue

        Returns:
            HTTPException: Properly formatted 401 response
        """
        return HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={
                "error": error_code,
                "message": detail,
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "path": str(request.url.path),
                "method": request.method,
                "documentation_url": f"{better_auth_config.BETTER_AUTH_URL}/docs/authentication"
            },
            headers={"WWW-Authenticate": "Bearer"},
        )


class BetterAuthDependency:
    """
    Dependency class for Better Auth integration with enhanced error handling.
    """

    def __init__(self, auto_error: bool = True):
        self.middleware = BetterAuthMiddleware(auto_error=auto_error)

    async def __call__(self, request: Request) -> Dict[str, Any]:
        """
        Process the authentication request and return token payload.

        Args:
            request: The incoming request object

        Returns:
            dict: Decoded token payload

        Raises:
            HTTPException: With detailed error information for 401 responses
        """
        return await self.middleware(request)


class UserAuthValidator:
    """
    Utility class for validating user authentication and authorization.
    """

    @staticmethod
    def validate_user_id(payload: Dict[str, Any]) -> str:
        """
        Validate and extract user ID from token payload.

        Args:
            payload: JWT token payload

        Returns:
            str: Validated user ID

        Raises:
            HTTPException: If user ID is invalid or missing
        """
        user_id = payload.get("user_id") or payload.get("sub")

        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail={
                    "error": "MISSING_USER_ID",
                    "message": "Token does not contain a valid user ID",
                    "timestamp": datetime.now(timezone.utc).isoformat()
                },
                headers={"WWW-Authenticate": "Bearer"},
            )

        # Validate that user_id is a proper string/UUID
        if not isinstance(user_id, str) or len(user_id.strip()) == 0:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail={
                    "error": "INVALID_USER_ID",
                    "message": "User ID in token is invalid",
                    "timestamp": datetime.now(timezone.utc).isoformat()
                },
                headers={"WWW-Authenticate": "Bearer"},
            )

        return str(user_id)

    @staticmethod
    def validate_user_permissions(payload: Dict[str, Any], required_permission: str = None) -> bool:
        """
        Validate user permissions from token payload.

        Args:
            payload: JWT token payload
            required_permission: Required permission to validate

        Returns:
            bool: True if user has required permissions
        """
        # Extract user roles/permissions from token
        user_roles = payload.get("roles", [])
        user_permissions = payload.get("permissions", [])

        # Check if user has required permission
        if required_permission:
            return required_permission in user_permissions or "admin" in user_roles

        return True  # User is authenticated


# Initialize the Better Auth instances
better_auth_scheme = BetterAuthDependency(auto_error=True)
better_auth_optional = BetterAuthDependency(auto_error=False)


def get_current_user_id_from_better_auth(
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
    return UserAuthValidator.validate_user_id(token_data)


def get_current_user_id_from_better_auth_optional(
    token_data: Optional[Dict[str, Any]] = Depends(better_auth_optional)
) -> Optional[str]:
    """
    Extract the current user ID from the Better Auth JWT token (optional authentication).

    Args:
        token_data: JWT token data containing user information from Better Auth (can be None)

    Returns:
        str: Current user ID if authenticated, None otherwise
    """
    if not token_data:
        return None

    return UserAuthValidator.validate_user_id(token_data)


def require_authenticated_user(
    token_data: Dict[str, Any] = Depends(better_auth_scheme)
) -> Dict[str, Any]:
    """
    Require an authenticated user and return the token data.

    Args:
        token_data: JWT token data containing user information

    Returns:
        dict: Token data with user information

    Raises:
        HTTPException: If user is not authenticated
    """
    # Verify that essential user information exists in the token
    user_id = token_data.get("user_id") or token_data.get("sub")

    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={
                "error": "MISSING_USER_INFO",
                "message": "Token does not contain valid user information",
                "timestamp": datetime.now(timezone.utc).isoformat()
            },
            headers={"WWW-Authenticate": "Bearer"},
        )

    return token_data


def require_user_permission(permission: str):
    """
    Create a dependency that requires a specific user permission.

    Args:
        permission: The permission required to access the resource

    Returns:
        Callable: A dependency function that checks the user permission
    """
    def permission_checker(token_data: Dict[str, Any] = Depends(better_auth_scheme)) -> Dict[str, Any]:
        has_permission = UserAuthValidator.validate_user_permissions(token_data, permission)

        if not has_permission:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail={
                    "error": "INSUFFICIENT_PERMISSIONS",
                    "message": f"Required permission '{permission}' not granted",
                    "timestamp": datetime.now(timezone.utc).isoformat()
                }
            )

        return token_data

    return permission_checker


def handle_auth_errors():
    """
    Decorator or utility function to wrap routes with proper Better Auth error handling.

    This function can be used to ensure consistent error responses for authentication issues.
    """
    pass  # This is a placeholder for future middleware enhancements