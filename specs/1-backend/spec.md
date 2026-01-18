# Feature Specification: Phase II Backend

**Feature Branch**: `1-backend`
**Created**: 2026-01-16
**Status**: Draft
**Input**: User description: "Phase II Backend Specification

# Author
Dawood Khan

# Project Phase
Phase II – Full-Stack Todo Application (Backend)

# Objective
Design and specify a **secure, scalable, production-ready backend** for the Full-Stack Todo Application.
The backend must expose RESTful APIs consumed by the Phase II frontend, handle authentication via Better Auth (JWT), persist data using Neon PostgreSQL, and enforce strict task ownership and security rules.

This backend must integrate seamlessly with the already defined frontend sp.specify.

---

# Technology Stack
- Python 3.11+
- FastAPI
- PostgreSQL (Neon)
- SQLAlchemy / SQLModel
- Alembic (database migrations)
- Better Auth (JWT-based authentication)
- Uvicorn (ASGI server)
- Pydantic (request/response validation)
- Environment Variables (.env)

---

# Environment Variables
The backend must rely strictly on environment variables for configuration.

- NEON_DB_URL
- BETTER_AUTH_SECRET
- BETTER_AUTH_URL

Example:
NEON_DB_URL=postgresql://neondb_owner:***@neon.tech/neondb
BETTER_AUTH_SECRET=ASNgs5Ds7W6XBKSkrSXcRUosDsnGxOuM
BETTER_AUTH_URL=http://localhost:3000

---

# Architecture Principles
- Clean separation of concerns
- Modular and scalable folder structure
- Dependency injection using FastAPI
- Clear API versioning
- Secure-by-default design
- Stateless authentication using JWT
- Strict validation and error handling

---

# Backend Responsibilities
- Authenticate users using Better Auth JWT
- Validate and decode JWT on every protected request
- Manage user-specific tasks
- Enforce task ownership (users can only access their own tasks)
- Expose REST APIs consumed by Next.js frontend
- Handle database persistence and migrations
- Return consistent and predictable API responses

---

# Database Design
## Core Tables

### Users
- id (UUID, primary key)
- email (unique)
- created_at
- updated_at

> User data is trusted from Better Auth JWT claims.

### Tasks
- id (UUID, primary key)
- user_id (foreign key → users.id)
- title (string)
- description (text, optional)
- due_date (datetime, optional)
- is_completed (boolean)
- created_at
- updated_at

---

# Authentication & Authorization
- JWT-based authentication using Better Auth
- JWT extracted from Authorization header
- Token validation on every protected route
- User identity derived from JWT claims
- Unauthorized requests return HTTP 401
- Forbidden access to other users' tasks returns HTTP 403

---

# API Design
Base path: `/api`

## Task Endpoints
These endpoints are **mandatory** and must exactly match frontend expectations.

- GET `/api/{user_id}/tasks`
  - Fetch all tasks for authenticated user

- POST `/api/{user_id}/tasks`
  - Create a new task

- PUT `/api/{user_id}/tasks/{task_id}`
  - Update task title, description, or due date

- DELETE `/api/{user_id}/tasks/{task_id}`
  - Delete a task

- PATCH `/api/{user_id}/tasks/{task_id}/complete`
  - Toggle task completion status

---

# Request & Response Rules
- All inputs validated using Pydantic schemas
- Consistent JSON responses
- Proper HTTP status codes
- Clear error messages for frontend display
- No sensitive data leaked in responses

---

# Error Handling
- 400 – Validation errors
- 401 – Unauthorized (invalid or missing JWT)
- 403 – Forbidden (task ownership violation)
- 404 – Resource not found
- 500 – Internal server errors

All errors must return structured JSON responses.

---

# CORS & Frontend Integration
- CORS configured to allow frontend origin
- JWT token passed from frontend via Authorization header
- API responses optimized for frontend animations and UX
- Backend must not assume UI logic

---

# Performance & Security
- Connection pooling for PostgreSQL
- Secure handling of secrets
- SQL injection protection via ORM
- Rate-limiting awareness (optional)
- Logging for debugging and monitoring

---

# Future Readiness
- API structure must allow future expansion:
  - Agents
  - Sub-agents
  - Skills
- Versioning support (`/api/v1`)
- AI-related endpoints can be added later

---

# Acceptance Criteria
- Backend runs successfully with Neon PostgreSQL
- All task endpoints work end-to-end with frontend
- JWT authentication enforced correctly
- Users cannot access other users' tasks
- API responses match frontend expectations
- Environment-based configuration works correctly

---"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Secure Task Management (Priority: P1)

As an authenticated user, I want to securely manage my personal tasks through a RESTful API so that I can organize my work without compromising my data or accessing others' tasks.

**Why this priority**: This is the core functionality that enables the entire todo application to function securely with proper user isolation.

**Independent Test**: Can be fully tested by authenticating a user, creating tasks, and verifying that only that user's tasks are accessible through the API endpoints.

**Acceptance Scenarios**:

1. **Given** a user is authenticated with a valid JWT, **When** they request their tasks via GET `/api/{user_id}/tasks`, **Then** they receive only their own tasks in the response
2. **Given** a user is authenticated with a valid JWT, **When** they create a task via POST `/api/{user_id}/tasks`, **Then** the task is saved to the database with their user_id and returned in the response

---

### User Story 2 - Task Operations (Priority: P1)

As an authenticated user, I want to perform CRUD operations on my tasks so that I can manage their lifecycle effectively.

**Why this priority**: Essential functionality for the todo app - users need to create, update, delete, and mark tasks as complete.

**Independent Test**: Can be fully tested by authenticating a user and performing all CRUD operations on their tasks.

**Acceptance Scenarios**:

1. **Given** a user is authenticated with a valid JWT and has created a task, **When** they update the task via PUT `/api/{user_id}/tasks/{task_id}`, **Then** the task is updated in the database and returned in the response
2. **Given** a user is authenticated with a valid JWT and has a task, **When** they delete the task via DELETE `/api/{user_id}/tasks/{task_id}`, **Then** the task is removed from the database and a success response is returned
3. **Given** a user is authenticated with a valid JWT and has a task, **When** they toggle completion via PATCH `/api/{user_id}/tasks/{task_id}/complete`, **Then** the task's completion status is updated in the database

---

### User Story 3 - Secure Access Control (Priority: P1)

As an authenticated user, I want to be prevented from accessing other users' tasks so that privacy and data integrity are maintained.

**Why this priority**: Critical security requirement that protects user data and maintains trust in the system.

**Independent Test**: Can be fully tested by attempting to access another user's tasks and verifying that access is denied with appropriate error codes.

**Acceptance Scenarios**:

1. **Given** a user is authenticated with a valid JWT, **When** they attempt to access another user's tasks, **Then** they receive an HTTP 403 Forbidden response
2. **Given** a user has no authentication token, **When** they attempt to access any task endpoint, **Then** they receive an HTTP 401 Unauthorized response

---

### Edge Cases

- What happens when a JWT token is expired or invalid?
- How does system handle attempts to access non-existent tasks?
- What occurs when database connection fails during operations?
- How does the system respond to malformed request data?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST authenticate users via JWT tokens extracted from Authorization headers
- **FR-002**: System MUST validate JWT tokens using Better Auth secret and URL configuration
- **FR-003**: System MUST allow authenticated users to create tasks with title, description, due_date, and completion status
- **FR-004**: System MUST allow authenticated users to retrieve their own tasks via GET `/api/{user_id}/tasks`
- **FR-005**: System MUST allow authenticated users to update their own tasks via PUT `/api/{user_id}/tasks/{task_id}`
- **FR-006**: System MUST allow authenticated users to delete their own tasks via DELETE `/api/{user_id}/tasks/{task_id}`
- **FR-007**: System MUST allow authenticated users to toggle task completion status via PATCH `/api/{user_id}/tasks/{task_id}/complete`
- **FR-008**: System MUST prevent users from accessing other users' tasks (enforce task ownership)
- **FR-009**: System MUST return appropriate HTTP status codes for all operations (200, 201, 400, 401, 403, 404, 500)
- **FR-010**: System MUST validate all incoming request data using Pydantic schemas
- **FR-011**: System MUST persist user and task data to Neon PostgreSQL database
- **FR-012**: System MUST support CORS configuration to allow frontend origin access
- **FR-013**: System MUST use UUID primary keys for users and tasks
- **FR-014**: System MUST handle database migrations using Alembic
- **FR-015**: System MUST log authentication and authorization failures for monitoring

### Key Entities *(include if feature involves data)*

- **User**: Represents an authenticated user with unique identifier, email, and timestamps. User data is sourced from Better Auth JWT claims.
- **Task**: Represents a user's todo item with title, description, due date, completion status, associated user_id, and timestamps.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Backend successfully integrates with Neon PostgreSQL and persists user and task data reliably
- **SC-002**: All task endpoints (GET, POST, PUT, DELETE, PATCH) work end-to-end with the frontend application
- **SC-003**: JWT authentication is enforced correctly with unauthorized requests returning HTTP 401 and forbidden access returning HTTP 403
- **SC-004**: Users cannot access other users' tasks, maintaining complete data isolation between users
- **SC-005**: API responses match frontend expectations in terms of data structure and format
- **SC-006**: Environment-based configuration works correctly with NEON_DB_URL, BETTER_AUTH_SECRET, and BETTER_AUTH_URL variables
- **SC-007**: System handles at least 100 concurrent users without performance degradation
- **SC-008**: All error conditions return structured JSON responses with appropriate HTTP status codes