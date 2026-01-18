import time
import logging
from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.requests import Request
from starlette.responses import Response
from starlette.types import ASGIApp
import uuid


# Configure logger for request logging
request_logger = logging.getLogger("requests")
request_logger.setLevel(logging.INFO)

# Create formatter for request logs
formatter = logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

# Create console handler and set level to info
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)
console_handler.setFormatter(formatter)

# Add handler to logger if not already added
if not request_logger.handlers:
    request_logger.addHandler(console_handler)
    request_logger.propagate = False


class RequestLoggingMiddleware(BaseHTTPMiddleware):
    """
    Middleware to log incoming requests and their response times.

    This middleware logs details about each incoming request including:
    - Request ID for tracing
    - HTTP method and path
    - Response status code
    - Processing time
    - Client IP address
    """

    def __init__(self, app: ASGIApp):
        super().__init__(app)

    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        """
        Process the request and log details.

        Args:
            request: Incoming request
            call_next: Next middleware or endpoint in the chain

        Returns:
            Response: Response from the next handler
        """
        # Generate a unique request ID
        request_id = str(uuid.uuid4())

        # Get start time
        start_time = time.time()

        # Get client IP address
        client_host = request.client.host if request.client else "unknown"
        client_port = request.client.port if request.client else "unknown"

        # Log request received
        request_logger.info(
            f"REQUEST_START - ID:{request_id} - "
            f"{request.method} {request.url.path} - "
            f"Client:{client_host}:{client_port}"
        )

        try:
            # Process the request
            response = await call_next(request)

            # Calculate processing time
            processing_time = time.time() - start_time

            # Log request completed
            request_logger.info(
                f"REQUEST_END - ID:{request_id} - "
                f"Status:{response.status_code} - "
                f"Time:{processing_time:.3f}s - "
                f"Method:{request.method} - "
                f"Path:{request.url.path}"
            )

            return response

        except Exception as e:
            # Calculate processing time even if there's an error
            processing_time = time.time() - start_time

            # Log request error
            request_logger.error(
                f"REQUEST_ERROR - ID:{request_id} - "
                f"Error:{str(e)} - "
                f"Time:{processing_time:.3f}s - "
                f"Method:{request.method} - "
                f"Path:{request.url.path}"
            )

            # Re-raise the exception to be handled by other middleware
            raise


def add_logging_middleware(app):
    """
    Add request logging middleware to the FastAPI application.

    Args:
        app: FastAPI application instance
    """
    app.add_middleware(RequestLoggingMiddleware)