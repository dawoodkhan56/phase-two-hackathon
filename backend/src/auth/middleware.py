from fastapi import HTTPException, status
from fastapi.security.http import HTTPBearer, HTTPAuthorizationCredentials
from typing import Optional
from jose import JWTError
import re

from src.auth.utils import verify_token


class JWTAuth(HTTPBearer):
    """
    Custom JWT authentication middleware that extends HTTPBearer.

    This class handles the extraction and validation of JWT tokens from the Authorization header.
    """

    def __init__(self, auto_error: bool = True):
        """
        Initialize the JWT authentication middleware.

        Args:
            auto_error: Whether to raise HTTPException automatically on auth failure
        """
        super().__init__(auto_error=auto_error)

    async def __call__(self, authorization: HTTPAuthorizationCredentials = None):
        """
        Call method that validates the JWT token.

        Args:
            authorization: Authorization credentials from the request header

        Returns:
            dict: Decoded token payload if valid

        Raises:
            HTTPException: If token is invalid or missing
        """
        if authorization is None:
            if self.auto_error:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Not authenticated",
                    headers={"WWW-Authenticate": "Bearer"},
                )
            else:
                return None

        # Extract token from credentials
        token = authorization.credentials

        # Validate the token
        payload = verify_token(token)

        if payload is None:
            if self.auto_error:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Could not validate credentials",
                    headers={"WWW-Authenticate": "Bearer"},
                )
            else:
                return None

        return payload


# Initialize the JWT auth instance
jwt_auth_scheme = JWTAuth()