from fastapi.middleware.cors import CORSMiddleware
from typing import List

from src.config.settings import settings


def add_cors_middleware(app):
    """
    Add CORS middleware to the FastAPI application.

    This function configures CORS to allow requests from the frontend origin,
    which is essential for frontend-backend integration.

    Args:
        app: FastAPI application instance
    """
    # Determine allowed origins based on environment
    if settings.ENVIRONMENT == "development":
        allowed_origins = [
            "http://localhost:3000",  # Next.js default port
            "http://localhost:3001",  # Alternative Next.js port
            "http://127.0.0.1:3000",
            "http://127.0.0.1:3001",
            "http://localhost:8000",  # Backend development server
            "http://127.0.0.1:8000",
        ]
    else:
        # In production, set specific allowed origins
        allowed_origins = [
            settings.BETTER_AUTH_URL,  # Better Auth URL
            # Add production frontend URL here when available
        ]

    app.add_middleware(
        CORSMiddleware,
        allow_origins=allowed_origins,
        allow_credentials=True,
        allow_methods=["*"],  # Allow all HTTP methods
        allow_headers=["*"],  # Allow all headers
        # Expose headers that frontend might need
        expose_headers=["Access-Control-Allow-Origin"],
    )