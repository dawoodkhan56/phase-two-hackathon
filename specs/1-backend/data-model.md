# Data Model: Phase II Backend

## Overview
This document defines the data models for the Phase II Backend, including database schema, relationships, and validation rules based on the feature specification.

## Entity Definitions

### User Entity
**Table**: `users`

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | UUID | Primary Key, Not Null | Unique identifier for the user |
| email | String(255) | Unique, Not Null | User's email address from JWT claims |
| created_at | DateTime | Not Null | Timestamp when user record was created |
| updated_at | DateTime | Not Null | Timestamp when user record was last updated |

**Notes**:
- User data originates from Better Auth JWT claims
- No password field stored as authentication is handled externally
- Email is trusted from JWT and used for identification

### Task Entity
**Table**: `tasks`

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | UUID | Primary Key, Not Null | Unique identifier for the task |
| user_id | UUID | Foreign Key → users.id, Not Null | Reference to the owner user |
| title | String(255) | Not Null | Task title/description |
| description | Text | Nullable | Detailed description of the task |
| due_date | DateTime | Nullable | Deadline for the task |
| is_completed | Boolean | Not Null, Default: False | Completion status |
| created_at | DateTime | Not Null | Timestamp when task was created |
| updated_at | DateTime | Not Null | Timestamp when task was last updated |

**Notes**:
- Tasks are linked to users via foreign key relationship
- User can only access tasks where user_id matches their own ID
- is_completed defaults to False when creating new tasks

## Relationships

### User to Tasks (One-to-Many)
- One user can own many tasks
- Implemented via foreign key `tasks.user_id` → `users.id`
- Cascade delete: When a user is deleted, their tasks are also deleted

## Validation Rules

### User Validation
- Email must be a valid email format
- Email must be unique across all users

### Task Validation
- Title must be provided (not empty)
- Title length must be between 1 and 255 characters
- Due date (if provided) must be a valid future or past date
- User_id must reference an existing user
- Only the task owner can modify the task

## State Transitions

### Task Completion
- `is_completed: false` → `is_completed: true` (when marking complete)
- `is_completed: true` → `is_completed: false` (when marking incomplete)

## Indexes
- `users.email`: Unique index for fast email lookups
- `tasks.user_id`: Index for efficient user-based queries
- `tasks.created_at`: Index for chronological sorting
- `tasks.is_completed`: Index for filtering completed/incomplete tasks

## Database Constraints
- Foreign key constraint on `tasks.user_id` to ensure referential integrity
- UUID primary keys for globally unique identifiers
- Not-null constraints on required fields
- Unique constraint on user emails