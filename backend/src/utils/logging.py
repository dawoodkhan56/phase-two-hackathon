import logging
from typing import Optional
from datetime import datetime
from uuid import UUID


# Configure logger for audit trail
audit_logger = logging.getLogger("audit")
audit_logger.setLevel(logging.INFO)

# Create formatter for audit logs
formatter = logging.Formatter(
    '%(asctime)s - AUDIT - %(levelname)s - %(message)s'
)

# Create console handler and set level to info
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)
console_handler.setFormatter(formatter)

# Add ch to logger if not already added
if not audit_logger.handlers:
    audit_logger.addHandler(console_handler)
    audit_logger.propagate = False  # Prevent double logging


def log_access_attempt(
    user_id: UUID,
    resource: str,
    resource_id: Optional[UUID] = None,
    action: str = "access",
    success: bool = True,
    details: Optional[str] = None
):
    """
    Log an access attempt for audit purposes.

    Args:
        user_id: ID of the user making the access attempt
        resource: Type of resource being accessed (e.g., "task", "user")
        resource_id: ID of the specific resource (if applicable)
        action: Action being performed (e.g., "read", "write", "delete", "access")
        success: Whether the access attempt was successful
        details: Additional details about the access attempt
    """
    status = "SUCCESS" if success else "FAILED"
    resource_str = f"{resource}:{resource_id}" if resource_id else resource

    message = (
        f"User:{user_id} attempted to {action} {resource_str} - {status}"
    )

    if details:
        message += f" - Details: {details}"

    audit_logger.info(message)


def log_authorization_failure(
    user_id: UUID,
    resource: str,
    resource_id: Optional[UUID] = None,
    action: str = "access",
    reason: str = "unauthorized"
):
    """
    Log an authorization failure for security monitoring.

    Args:
        user_id: ID of the user whose authorization failed
        resource: Type of resource being accessed
        resource_id: ID of the specific resource (if applicable)
        action: Action that was attempted
        reason: Reason for the authorization failure
    """
    resource_str = f"{resource}:{resource_id}" if resource_id else resource

    message = (
        f"AUTHORIZATION FAILURE - User:{user_id} failed to {action} {resource_str} - Reason: {reason}"
    )

    audit_logger.warning(message)


def log_authentication_failure(user_id: Optional[UUID] = None, token: Optional[str] = None, reason: str = "invalid_token"):
    """
    Log an authentication failure for security monitoring.

    Args:
        user_id: ID of the user if available
        token: Token that failed authentication (should not log sensitive parts)
        reason: Reason for the authentication failure
    """
    user_info = f"User:{user_id}" if user_id else "Unknown User"
    message = f"AUTHENTICATION FAILURE - {user_info} - Token:{'present' if token else 'missing'} - Reason: {reason}"

    audit_logger.warning(message)


def log_security_event(event_type: str, details: str, severity: str = "medium"):
    """
    Log a general security event.

    Args:
        event_type: Type of security event
        details: Details about the security event
        severity: Severity level (low, medium, high, critical)
    """
    message = f"SECURITY EVENT - Type:{event_type} - Severity:{severity.upper()} - Details: {details}"

    if severity.lower() in ["high", "critical"]:
        audit_logger.error(message)
    else:
        audit_logger.warning(message)