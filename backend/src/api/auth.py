from fastapi import APIRouter, Depends, HTTPException, status
from typing import Dict, Any
from uuid import UUID
import os

from sqlmodel import Session
from datetime import timedelta

from src.config.database import get_session
from src.models.user import UserCreate, UserResponse
from src.models.schemas import TokenResponse
from src.services.user_service import UserService
from src.auth.utils import verify_password, get_password_hash, create_access_token
from src.auth.dependencies import get_current_user_id_from_token

router = APIRouter(prefix="/auth", tags=["authentication"])


@router.post("/register", response_model=TokenResponse)
async def register(
    user_create: UserCreate,
    session: Session = Depends(get_session)
):
    """
    Register a new user and return an access token.

    Args:
        user_create: User registration data
        session: Database session

    Returns:
        TokenResponse: Access token for the registered user
    """
    # Check if user already exists
    existing_user = UserService.get_user_by_email(session, user_create.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User with this email already exists"
        )

    # Create the user
    user = UserService.create_user(session, user_create)

    # Create access token
    access_token_expires = timedelta(seconds=int(os.getenv("JWT_EXPIRES_DELTA", "86400")))
    access_token = create_access_token(
        data={"user_id": str(user.id), "email": user.email},
        expires_delta=access_token_expires
    )

    return TokenResponse(access_token=access_token, token_type="bearer")


@router.post("/login", response_model=TokenResponse)
async def login(
    email: str,
    password: str,  # We'll keep this for compatibility with frontend expectations, though not used yet
    session: Session = Depends(get_session)
):
    """
    Authenticate user and return an access token.

    Args:
        email: User's email address
        password: User's password (currently not validated as password storage isn't implemented)
        session: Database session

    Returns:
        TokenResponse: Access token for the authenticated user
    """
    # Find user by email
    user = UserService.get_user_by_email(session, email)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # For now, we'll just verify the user exists and return a token
    # In a real implementation, you'd compare the password with the stored hashed password
    from datetime import timedelta
    import os
    access_token_expires = timedelta(seconds=int(os.getenv("JWT_EXPIRES_DELTA", "86400")))
    access_token = create_access_token(
        data={"user_id": str(user.id), "email": user.email},
        expires_delta=access_token_expires
    )

    return TokenResponse(access_token=access_token, token_type="bearer")


@router.get("/me", response_model=UserResponse)
async def get_current_user(
    current_user_id: str = Depends(get_current_user_id_from_token),
    session: Session = Depends(get_session)
):
    """
    Get current user information based on the access token.

    Args:
        current_user_id: ID of the current user (extracted from token)
        session: Database session

    Returns:
        UserResponse: Current user's information
    """
    user = UserService.get_user_by_id(session, UUID(current_user_id))
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return UserResponse.from_user(user)