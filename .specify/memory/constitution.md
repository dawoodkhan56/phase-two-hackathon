<!-- SYNC IMPACT REPORT:
Version change: N/A (initial creation) → 1.0.0
Modified principles: None (new project)
Added sections: All sections (initial constitution)
Removed sections: None
Templates requiring updates: ✅ Updated - N/A (first version)
Follow-up TODOs: None
-->
# Todo Full-Stack Web Application (Phase II) Constitution

## Core Principles

### I. Spec-Driven Development (NON-NEGOTIABLE)
All development follows strict spec-driven methodology: Specifications written and approved → Tasks derived → Implementation follows specs exactly; No feature implemented without prior spec approval; Changes to implementation require spec updates first.

### II. Secure Authentication & Authorization
All API endpoints require JWT authentication; User data must be isolated - each user only accesses their own tasks; Stateless JWT-based authentication for all API calls; No unauthenticated API access allowed.

### III. Modular Architecture with Agents
Implementation uses agents, sub-agents, and skills for modular operations; Clear separation between frontend and backend code; Frontend components organized in `/components`, pages and layouts in `/app`; Backend routes under `/api/` with centralized error handling.

### IV. Frontend-Backend Separation
Frontend built with Next.js 16+ (App Router) using TypeScript and Tailwind CSS; Backend built with FastAPI returning JSON responses using Pydantic models; API communication follows RESTful conventions with standardized endpoints; Centralized API client handles JWT attachment.

### V. Test-First Approach (NON-NEGOTIABLE)
TDD mandatory: Tests written → User approved → Tests fail → Then implement; All features must pass integration tests before deployment; Red-Green-Refactor cycle strictly enforced; Comprehensive coverage for both frontend and backend.

### VI. Performance and User Experience
Responsive UI with Tailwind CSS and Framer Motion for animations; Optimized database queries and efficient API responses; Minimal latency for user interactions; Smooth, interactive user experience with proper loading states.

## Technology Stack Requirements

### Frontend Technology
- Next.js 16+ (App Router) with TypeScript
- Tailwind CSS for styling
- Framer Motion for animations
- Better Auth for authentication
- Responsive design principles applied throughout

### Backend Technology
- FastAPI framework with Pydantic models
- Neon Serverless PostgreSQL for database
- SQLModel for database operations
- JWT middleware for authentication validation
- RESTful API design with consistent error handling

### Security Requirements
- No hardcoded secrets in code - use environment variables
- JWT-based authentication for all API calls
- User data isolation with proper access controls
- Input validation and sanitization
- Secure API endpoint design

## Development Workflow

### Implementation Process
1. Read and understand feature specifications at `specs/features/[feature].md`
2. Implement backend services following `backend/CLAUDE.md` guidelines
3. Implement frontend components following `frontend/CLAUDE.md` guidelines
4. Assign tasks to appropriate agents and sub-agents
5. Use modular skills for CRUD operations, authentication, API clients, etc.
6. Test and iterate until all acceptance criteria met

### API Design Standards
- Base path: `/api`
- RESTful conventions for all endpoints
- Standardized endpoint patterns:
  - GET `/api/{user_id}/tasks` - retrieve user's tasks
  - POST `/api/{user_id}/tasks` - create new task
  - GET `/api/{user_id}/tasks/{id}` - retrieve specific task
  - PUT `/api/{user_id}/tasks/{id}` - update task
  - DELETE `/api/{user_id}/tasks/{id}` - delete task
  - PATCH `/api/{user_id}/tasks/{id}/complete` - toggle task completion
- Consistent error responses using HTTPException
- Proper status codes for all operations

## Governance

All development must comply with this constitution; Deviations require explicit approval and constitution amendment; Code reviews must verify constitutional compliance; Changes to core principles require stakeholder approval and migration planning.

**Version**: 1.0.0 | **Ratified**: 2026-01-09 | **Last Amended**: 2026-01-09