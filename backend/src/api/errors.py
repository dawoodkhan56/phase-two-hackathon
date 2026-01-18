from fastapi import HTTPException, Request, status
from fastapi.responses import JSONResponse
from typing import Union, Dict, Any
from pydantic import ValidationError
from sqlmodel import SQLModel
from typing import Optional


class CustomHTTPException(Exception):
    """
    Custom application exception class that can be raised in business logic.

    This allows services to raise exceptions that will be converted to appropriate
    HTTP responses without tight coupling to FastAPI's HTTPException.
    """
    def __init__(self, status_code: int, detail: str, error_code: str = "GENERIC_ERROR"):
        self.status_code = status_code
        self.detail = detail
        self.error_code = error_code
        super().__init__(detail)


class ErrorResponse(SQLModel):
    """
    Schema for error responses following the API specification.

    All error responses should follow this structure for consistency.
    """
    error: str
    message: str
    details: Optional[Dict[str, Any]] = None


async def custom_http_exception_handler(request: Request, exc: CustomHTTPException) -> JSONResponse:
    """
    Handler for custom application exceptions.

    Args:
        request: The incoming request
        exc: The custom exception raised

    Returns:
        JSONResponse with structured error format
    """
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": exc.error_code,
            "message": exc.detail
        }
    )


async def validation_exception_handler(request: Request, exc: ValidationError) -> JSONResponse:
    """
    Handler for validation exceptions.

    Args:
        request: The incoming request
        exc: The validation error

    Returns:
        JSONResponse with structured error format
    """
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={
            "error": "VALIDATION_ERROR",
            "message": "Invalid input data",
            "details": {
                "errors": [
                    {
                        "field": err.get('loc', []),
                        "message": err.get('msg', ''),
                        "type": err.get('type', '')
                    }
                    for err in exc.errors()
                ]
            }
        }
    )


async def http_exception_handler(request: Request, exc: HTTPException) -> JSONResponse:
    """
    Handler for HTTP exceptions with enhanced 401 error handling for Better Auth.

    Args:
        request: The incoming request
        exc: The HTTP exception

    Returns:
        JSONResponse with structured error format
    """
    from datetime import datetime

    # For 401 errors, provide enhanced error details for Better Auth
    if exc.status_code == 401:
        error_detail = exc.detail

        # If the detail is already a dictionary (as we use in Better Auth), keep it
        if isinstance(error_detail, dict):
            content = error_detail
        else:
            # Otherwise, format it as a proper error response
            content = {
                "error": "UNAUTHORIZED",
                "message": exc.detail if isinstance(exc.detail, str) else str(exc.detail),
                "timestamp": datetime.utcnow().isoformat() + "Z",
                "path": str(request.url.path)
            }

        return JSONResponse(
            status_code=exc.status_code,
            content=content,
            headers=exc.headers
        )

    # For other HTTP exceptions, return standard response
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": f"HTTP_{exc.status_code}",
            "message": exc.detail if isinstance(exc.detail, str) else str(exc.detail),
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "path": str(request.url.path)
        },
        headers=getattr(exc, 'headers', {})
    )


async def general_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """
    Handler for general exceptions.

    Args:
        request: The incoming request
        exc: The general exception

    Returns:
        JSONResponse with structured error format
    """
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "error": "INTERNAL_ERROR",
            "message": "An internal server error occurred"
        }
    )


# Dictionary mapping exception types to handler functions
exception_handlers = {
    CustomHTTPException: custom_http_exception_handler,
    ValidationError: validation_exception_handler,
    HTTPException: http_exception_handler,
}