# Quickstart Guide: Phase II Backend

## Prerequisites

- Python 3.11+
- PostgreSQL (Neon) database instance
- Better Auth service configured
- Environment variables set up

## Environment Setup

Create a `.env` file in the backend root directory:

```bash
NEON_DB_URL=postgresql://username:password@ep-xxxxxx.us-east-1.aws.neon.tech/dbname
BETTER_AUTH_SECRET=your_better_auth_secret_key
BETTER_AUTH_URL=http://localhost:3000
```

## Installation

1. Clone the repository:
   ```bash
   git clone <repo-url>
   cd backend
   ```

2. Create and activate virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Database Setup

1. Initialize Alembic:
   ```bash
   alembic init alembic
   ```

2. Generate initial migration:
   ```bash
   alembic revision --autogenerate -m "Initial migration"
   ```

3. Apply migrations:
   ```bash
   alembic upgrade head
   ```

## Running the Application

### Development
```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

### Production
```bash
uvicorn src.main:app --host 0.0.0.0 --port 8000
```

## API Endpoints

### Authentication
All endpoints require JWT authentication in the Authorization header:
```
Authorization: Bearer <jwt-token>
```

### Available Endpoints
- `GET /api/{user_id}/tasks` - Get all user's tasks
- `POST /api/{user_id}/tasks` - Create new task
- `PUT /api/{user_id}/tasks/{task_id}` - Update task
- `DELETE /api/{user_id}/tasks/{task_id}` - Delete task
- `PATCH /api/{user_id}/tasks/{task_id}/complete` - Toggle completion status

## Testing

Run unit tests:
```bash
pytest tests/unit/
```

Run integration tests:
```bash
pytest tests/integration/
```

Run all tests:
```bash
pytest
```

## Project Structure
```
backend/
├── src/
│   ├── models/          # Database models
│   ├── services/        # Business logic
│   ├── api/            # API routes
│   ├── auth/           # Authentication utilities
│   ├── config/         # Configuration
│   └── utils/          # Utilities
├── tests/
│   ├── unit/
│   ├── integration/
│   └── conftest.py
├── alembic/
├── requirements.txt
├── .env
└── main.py
```

## Configuration

### Environment Variables
- `NEON_DB_URL`: Database connection string
- `BETTER_AUTH_SECRET`: Secret key for JWT verification
- `BETTER_AUTH_URL`: Better Auth service URL
- `ENVIRONMENT`: Development/Production mode (default: development)
- `DEBUG`: Enable debug mode (default: false)

## Development Guidelines

1. All database models use SQLModel with Pydantic validation
2. Business logic goes in services/ directory
3. API routes in api/ directory with proper validation
4. Authentication handled via JWT middleware
5. All responses follow the error format defined in the API spec
6. Tests cover both unit and integration scenarios

## Deployment

1. Set up production environment variables
2. Run database migrations
3. Start the application with a WSGI/ASGI server
4. Configure reverse proxy (nginx) if needed
5. Set up monitoring and logging