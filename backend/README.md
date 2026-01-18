# Todo Backend API

A secure, scalable backend for the Todo Application using FastAPI, PostgreSQL, and JWT-based authentication.

## Features

- RESTful API endpoints for task management
- JWT-based authentication and authorization
- User isolation - users can only access their own tasks
- Comprehensive error handling
- Input validation
- Database migrations with Alembic
- CORS support for frontend integration
- Structured logging

## Tech Stack

- Python 3.11+
- FastAPI
- PostgreSQL (Neon)
- SQLAlchemy / SQLModel
- Alembic (database migrations)
- Better Auth (JWT-based authentication)
- Uvicorn (ASGI server)
- Pydantic (request/response validation)

## Setup

### Prerequisites

- Python 3.11+
- PostgreSQL database (or Neon serverless)

### Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd backend
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file based on `.env.template`:
   ```bash
   cp .env.template .env
   # Edit .env with your actual configuration
   ```

### Configuration

The application uses the following environment variables:

- `NEON_DB_URL`: PostgreSQL database connection string
- `BETTER_AUTH_SECRET`: Secret key for JWT verification
- `BETTER_AUTH_URL`: Better Auth service URL
- `ENVIRONMENT`: Environment (development/production)
- `DEBUG`: Enable debug mode (true/false)

## Database Setup

1. Initialize the database with migrations:
   ```bash
   python -m alembic upgrade head
   ```

2. Or create the initial migration if needed:
   ```bash
   python -m alembic revision --autogenerate -m "Initial migration"
   python -m alembic upgrade head
   ```

## Running the Application

### Development

```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at:
- `http://localhost:8000` - Main endpoint
- `http://localhost:8000/docs` - Interactive API documentation (Swagger UI)
- `http://localhost:8000/redoc` - Alternative API documentation (ReDoc)

### Production

```bash
gunicorn src.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

Or using the Docker image (see below).

## API Endpoints

### Authentication

All endpoints require JWT authentication in the Authorization header:
```
Authorization: Bearer <jwt-token>
```

### Task Management

- `GET /api/{user_id}/tasks` - Get all tasks for a user
- `POST /api/{user_id}/tasks` - Create a new task
- `PUT /api/{user_id}/tasks/{task_id}` - Update a task
- `DELETE /api/{user_id}/tasks/{task_id}` - Delete a task
- `PATCH /api/{user_id}/tasks/{task_id}/complete` - Toggle task completion status

### Health Check

- `GET /` - Root endpoint
- `GET /health` - Health check endpoint

## Docker Deployment

Build the Docker image:
```bash
docker build -t todo-backend .
```

Run the container:
```bash
docker run -p 8000:8000 \
  -e NEON_DB_URL=your_db_url \
  -e BETTER_AUTH_SECRET=your_auth_secret \
  -e BETTER_AUTH_URL=your_auth_url \
  todo-backend
```

## Testing

Run the test suite:
```bash
pytest
```

To run specific tests:
```bash
pytest tests/unit/          # Unit tests
pytest tests/integration/   # Integration tests
```

## Security

- All API endpoints require JWT authentication
- Users can only access their own tasks
- Input validation using Pydantic models
- SQL injection protection via SQLAlchemy ORM
- Secure handling of secrets via environment variables

## Error Handling

The API returns structured error responses:

```json
{
  "error": "ERROR_CODE",
  "message": "Error message",
  "details": {}
}
```

Standard HTTP status codes are used:
- 200: Success
- 201: Created
- 204: No Content
- 400: Bad Request (validation errors)
- 401: Unauthorized (invalid or missing JWT)
- 403: Forbidden (access violation)
- 404: Not Found
- 500: Internal Server Error

## Contributing

1. Create a feature branch
2. Make changes with proper tests
3. Ensure all tests pass
4. Submit a pull request

## License

[Specify license here]