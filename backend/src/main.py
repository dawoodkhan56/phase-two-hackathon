from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from src.config.settings import settings
from src.config.cors import add_cors_middleware
from src.middleware.logging import add_logging_middleware
from src.api.tasks import router as tasks_router
from src.api.auth import router as auth_router
from src.api.better_auth_api import router as better_auth_router
from src.api.errors import exception_handlers
from src.auth.better_auth import better_auth_scheme


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan event handler for startup and shutdown events.

    This function is called when the application starts up and shuts down,
    allowing for initialization and cleanup tasks.
    """
    # Startup events
    print("Starting up the Todo Backend API...")

    # Add any startup logic here

    yield  # Application runs during this period

    # Shutdown events
    print("Shutting down the Todo Backend API...")

    # Add any shutdown logic here


def create_app() -> FastAPI:
    """
    Create and configure the FastAPI application.

    Returns:
        FastAPI: Configured FastAPI application instance
    """
    # Create FastAPI app with lifespan and metadata
    app = FastAPI(
        title=settings.APP_NAME,
        description="RESTful API for the Phase II Todo Application backend",
        version="1.0.0",
        docs_url="/docs" if settings.DEBUG else None,
        redoc_url="/redoc" if settings.DEBUG else None,
        lifespan=lifespan
    )

    # Add CORS middleware
    add_cors_middleware(app)

    # Add request logging middleware
    add_logging_middleware(app)

    # Register exception handlers
    for exc_type, handler in exception_handlers.items():
        app.add_exception_handler(exc_type, handler)

    # Include API routers
    app.include_router(tasks_router)
    app.include_router(auth_router, prefix="/api/v1")
    app.include_router(better_auth_router)

    # Health check endpoint
    @app.get("/")
    async def root():
        return {"message": "Todo Backend API", "version": "1.0.0"}

    @app.get("/health")
    async def health_check():
        return {"status": "healthy", "service": "Todo Backend API"}

    return app


# Create the main application instance
app = create_app()

# Export the application for uvicorn
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "src.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG
    )