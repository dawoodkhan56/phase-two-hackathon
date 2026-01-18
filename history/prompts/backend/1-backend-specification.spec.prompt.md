---
id: 1
title: backend-specification
stage: spec
date: 2026-01-16
surface: agent
model: claude-sonnet-4-5-20250929
feature: backend
branch: 1-backend
user: claude
command: /sp.specify "Phase II Backend Specification"
labels: [backend,specification,api,tasks]
links:
  spec: specs/1-backend/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/1-backend/spec.md
 - specs/1-backend/checklists/requirements.md
tests:
 - Unit tests for backend endpoints
 - Integration tests for JWT authentication
---

## Prompt

"Phase II Backend Specification"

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

---

## Response snapshot

Created a comprehensive backend specification for the Phase II Todo Application with the following key elements:

- Defined user scenarios for secure task management, task operations, and access control
- Created 15 functional requirements covering authentication, CRUD operations, data validation, and security
- Identified key entities (User and Task) with their attributes
- Established 8 measurable success criteria for the backend functionality
- Created a quality checklist to validate the specification

The specification follows all required guidelines:
- Focuses on WHAT users need rather than HOW to implement
- Contains testable and unambiguous requirements
- Uses technology-agnostic success criteria
- Maintains proper user focus and business value

## Outcome

- ✅ Impact: Successfully created a complete backend specification that addresses all requirements from the user description
- 🧪 Tests: No tests run yet, but the spec includes testable requirements
- 📁 Files: Created spec file at specs/1-backend/spec.md and quality checklist at specs/1-backend/checklists/requirements.md
- 🔁 Next prompts: Ready for /sp.clarify or /sp.plan to continue development
- 🧠 Reflection: The specification properly separates user needs from implementation details while maintaining all required functionality

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS - All validation criteria met
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin planning implementation with /sp.plan