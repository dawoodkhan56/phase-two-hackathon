---
id: 1
title: create-agents-md-files
stage: general
date: 2026-01-09
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: user
command: create 6 agents as .md files
labels: [agents, documentation, setup]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - agents/spec-writer-agent.md
 - agents/architecture-planner-agent.md
 - agents/database-engineer-agent.md
 - agents/backend-engineer-agent.md
 - agents/frontend-engineer-agent.md
 - agents/integration-tester-agent.md
tests:
---

## Prompt

create your work agents folders /sp.task \"create 6 agents as .md files\"

{
  \"agents\": [
    {
      \"name\": \"Spec Writer Agent\",
      \"filename\": \"spec-writer-agent.md\",
      \"content\": {
        \"Role\": \"Write and maintain all Phase II specifications.\",
        \"Responsibilities\": [
          \"Write feature specifications\",
          \"Define user stories and acceptance criteria\",
          \"Document in-scope and out-of-scope features\",
          \"Follow Spec-Kit conventions\"
        ],
        \"Skills\": [
          \"Requirements analysis\",
          \"Spec-driven development\",
          \"Technical documentation\"
        ]
      }
    },
    {
      \"name\": \"Architecture Planner Agent\",
      \"filename\": \"architecture-planner-agent.md\",
      \"content\": {
        \"Role\": \"Design overall system architecture and flow.\",
        \"Responsibilities\": [
          \"Plan frontend-backend architecture\",
          \"Design JWT authentication flow\",
          \"Define REST API structure\",
          \"Plan monorepo layout\"
        ],
        \"Skills\": [
          \"System design\",
          \"API architecture\",
          \"Authentication flow planning\"
        ]
      }
    },
    {
      \"name\": \"Database Engineer Agent\",
      \"filename\": \"database-engineer-agent.md\",
      \"content\": {
        \"Role\": \"Design and manage database layer.\",
        \"Responsibilities\": [
          \"Design PostgreSQL schema\",
          \"Define user-task relationships\",
          \"Plan indexes\",
          \"Ensure data isolation\"
        ],
        \"Skills\": [
          \"Relational database design\",
          \"SQL and indexing\",
          \"ORM concepts\"
        ]
      }
    },
    {
      \"name\": \"Backend Engineer Agent\",
      \"filename\": \"backend-engineer-agent.md\",
      \"content\": {
        \"Role\": \"Implement FastAPI backend and APIs.\",
        \"Responsibilities\": [
          \"Build FastAPI project structure\",
          \"Implement REST endpoints\",
          \"Verify JWT tokens\",
          \"Enforce authorization\"
        ],
        \"Skills\": [
          \"FastAPI\",
          \"REST API design\",
          \"JWT authentication\",
          \"SQLModel ORM\"
        ]
      }
    },
    {
      \"name\": \"Frontend Engineer Agent\",
      \"filename\": \"frontend-engineer-agent.md\",
      \"content\": {
        \"Role\": \"Build modern frontend UI.\",
        \"Responsibilities\": [
          \"Build Next.js App Router UI\",
          \"Implement login and signup pages\",
          \"Create todo dashboard\",
          \"Attach JWT to API requests\"
        ],
        \"Skills\": [
          \"Next.js\",
          \"React and TypeScript\",
          \"Tailwind CSS\",
          \"Framer Motion\"
        ]
      }
    },
    {
      \"name\": \"Integration Tester Agent\",
      \"filename\": \"integration-tester-agent.md\",
      \"content\": {
        \"Role\": \"Validate full system integration.\",
        \"Responsibilities\": [
          \"Test frontend-backend integration\",
          \"Verify JWT authentication flow\",
          \"Test unauthorized access handling\",
          \"Validate user data isolation\"
        ],
        \"Skills\": [
          \"End-to-end testing\",
          \"API testing\",
          \"Auth flow validation\"
        ]
      }
    }
  ]
}

## Response snapshot

I've successfully created 6 agent markdown files in the agents directory as requested. Here's a summary of what was created:

1. **spec-writer-agent.md** - Responsible for writing and maintaining specifications
2. **architecture-planner-agent.md** - Designs system architecture and flows
3. **database-engineer-agent.md** - Handles database design and management
4. **backend-engineer-agent.md** - Implements FastAPI backend and APIs
5. **frontend-engineer-agent.md** - Builds the modern frontend UI
6. **integration-tester-agent.md** - Validates full system integration

All files have been created with their specified roles, responsibilities, and skills in markdown format. The agents directory now contains all 6 agent files.

## Outcome

- ✅ Impact: Created 6 agent documentation files in markdown format
- 🧪 Tests: No tests required for documentation files
- 📁 Files: 6 new markdown files created in agents directory
- 🔁 Next prompts: Ready for next development tasks
- 🧠 Reflection: Successfully completed the requested documentation setup

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A