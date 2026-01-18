from datetime import datetime, timedelta
from typing import Optional, Dict, Any
from jose import JWTError, jwt
from passlib.context import CryptContext

from src.config.settings import settings


# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify a plain password against a hashed password.

    Args:
        plain_password: Plain text password
        hashed_password: Hashed password to compare against

    Returns:
        bool: True if password matches, False otherwise
    """
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """
    Generate a hash for the given password.

    Args:
        password: Plain text password

    Returns:
        str: Hashed password
    """
    return pwd_context.hash(password)


def create_access_token(data: Dict[str, Any], expires_delta: Optional[timedelta] = None) -> str:
    """
    Create an access token with the given data.

    Args:
        data: Data to encode in the token
        expires_delta: Optional expiration time delta

    Returns:
        str: Encoded JWT token
    """
    to_encode = data.copy()

    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(seconds=settings.JWT_EXPIRES_DELTA)

    to_encode.update({"exp": expire})

    encoded_jwt = jwt.encode(
        to_encode,
        settings.BETTER_AUTH_SECRET,
        algorithm=settings.JWT_ALGORITHM
    )

    return encoded_jwt


def verify_token(token: str) -> Optional[Dict[str, Any]]:
    """
    Verify and decode a JWT token.

    Args:
        token: JWT token to verify

    Returns:
        Optional[Dict[str, Any]]: Decoded token data if valid, None otherwise
    """
    try:
        payload = jwt.decode(
            token,
            settings.BETTER_AUTH_SECRET,
            algorithms=[settings.JWT_ALGORITHM]
        )

        # Check if token is expired (exp claim)
        exp = payload.get("exp")
        if exp and datetime.fromtimestamp(exp) < datetime.utcnow():
            return None

        return payload

    except JWTError:
        return None


def get_current_user_id(token: str) -> Optional[str]:
    """
    Extract user ID from JWT token.

    Args:
        token: JWT token to extract user ID from

    Returns:
        Optional[str]: User ID if found and valid, None otherwise
    """
    payload = verify_token(token)
    if payload:
        user_id = payload.get("user_id") or payload.get("sub")
        if user_id:
            return str(user_id)

    return None


def extract_user_claims(token: str) -> Optional[Dict[str, Any]]:
    """
    Extract all user claims from JWT token.

    Args:
        token: JWT token to extract claims from

    Returns:
        Optional[Dict[str, Any]]: User claims if token is valid, None otherwise
    """
    payload = verify_token(token)
    if payload:
        # Remove standard JWT claims to return only user-specific claims
        user_claims = {k: v for k, v in payload.items()
                      if k not in ['exp', 'iat', 'nbf', 'jti']}
        return user_claims

    return None


def get_user_from_token(token: str) -> Optional[Dict[str, Any]]:
    """
    Get user information from JWT token.

    Args:
        token: JWT token to extract user info from

    Returns:
        Optional[Dict[str, Any]]: User information if token is valid, None otherwise
    """
    payload = verify_token(token)
    if payload:
        user_info = {
            'id': str(payload.get('user_id') or payload.get('sub')),
            'email': payload.get('email'),
            'name': payload.get('name'),
            'role': payload.get('role', 'user')
        }
        return user_info

    return None