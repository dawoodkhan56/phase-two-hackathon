---
id: 1
title: Create Todo App Constitution
stage: constitution
date: 2026-01-09
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: Claude Sonnet 4.5
command: /sp.constitution "Phase II – Todo Full-Stack Web Application Constitution"
labels: ["constitution", "spec", "todo-app"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

```
/sp.constitution "Phase II – Todo Full-Stack Web Application Constitution"

# Project Name
Todo Full-Stack Web Application (Phase II)

# Phase
Phase II

# Objective
Transform the Phase I console-based todo app into a modern, multi-user, full-stack web application using:
- Frontend: Next.js 16+ (App Router)
- Backend: FastAPI
- Database: Neon Serverless PostgreSQL
- Authentication: Better Auth with JWT
- Spec-Driven Development: Claude Code + Spec-Kit Plus
- Implement Agents, Sub-Agents, and Skills for modular architecture

# Core Principles
- Strict adherence to spec-driven development
- Secure, stateless JWT-based authentication for all API calls
- User isolation: each user only accesses their own tasks
- Modular architecture using agents, sub-agents, and skills
- Clear separation between frontend and backend code
- Responsive and interactive UI with animations (Framer Motion)

# Technology Stack
## Frontend
- Next.js 16+ (App Router)
- TypeScript
- Tailwind CSS
- Framer Motion  CRUD Skill
- Authentication Skill
- API Client Skill
- Database Schema Management Skill
- UI Animation Skill
- Testing & Validation Skill

# API Constitution
- Base Path: /api
- All endpoints require JWT
- RESTful conventions for tasks
- Endpoints:
  - GET /api/{user_id}/tasks
  - POST /api/{user_id}/tasks
  - GET /api/{user_id}/tasks/{id}
  - PUT /api/{user_id}/tasks/{id}
  - DELETE /api/{user_id}/tasks/{id}
  - PATCH /api/{user_id}/tasks/{id}/complete

# Frontend Constitution
- Server components by default, client components for interactivity
- Responsive UI with Tailwind + Framer Motion
- API calls go through centralized client that attaches JWT
- Components organized in `/components`
- Pages and layouts in `/app`

# Backend Constitution
- All routes under `/api/`
- Return JSON responses using Pydantic models
- Handle errors with HTTPException
- JWT middleware validates all requests
- Database operations via SQLModel

# Development Workflow
1. Read spec: @specs/features/[feature].md
2. Implement backend: @backend/CLAUDE.md
3. Implement frontend: @frontend/CLAUDE.md
4. Assign tasks to agents
5. Use skills for modular operations
6. Test and iterate

# Non-Negotiables
- No hardcoded secrets in code
- No unauthenticated API access
- User data must be isolated
- Specs must be updated before implementation
- All features must pass integration tests
```

## Response snapshot

Created the project constitution file at `.specify/memory/constitution.md` with the following key sections:

1. Core Principles:
   - Spec-Driven Development (NON-NEGOTIABLE)
   - Secure Authentication & Authorization
   - Modular Architecture with Agents
   - Frontend-Backend Separation
   - Test-First Approach (NON-NEGOTIABLE)
   - Performance and User Experience

2. Technology Stack Requirements:
   - Frontend: Next.js 16+, TypeScript, Tailwind CSS, Framer Motion
   - Backend: FastAPI, Neon Serverless PostgreSQL, SQLModel
   - Security: JWT-based authentication, user data isolation

3. Development Workflow:
   - Implementation process with spec-driven approach
   - API design standards with RESTful conventions

4. Governance:
   - Compliance requirements and amendment procedures

## Outcome

- ✅ Impact: Created initial constitution for Todo Full-Stack Web Application Phase II
- 🧪 Tests: none
- 📁 Files: Updated .specify/memory/constitution.md with comprehensive project constitution
- 🔁 Next prompts: Implementation of backend and frontend components based on this constitution
- 🧠 Reflection: Constitution provides clear guidance for development workflow and technology stack decisions

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A