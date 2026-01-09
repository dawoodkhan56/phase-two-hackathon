# Data Model: Phase II Frontend

## Overview
This document defines the data structures and types used in the frontend application. These align with the backend API contracts and the entities identified in the feature specification.

## Task Entity
Represents a user's task with properties that map to the backend model:

```typescript
interface Task {
  id: string;                    // Unique identifier for the task
  title: string;                 // Title of the task (required)
  description?: string;          // Optional detailed description
  dueDate?: string;              // ISO date string for due date (optional)
  completed: boolean;            // Status indicator (true = completed)
  userId: string;                // Foreign key linking to user who owns the task
  createdAt: string;             // ISO timestamp when task was created
  updatedAt: string;             // ISO timestamp when task was last updated
}
```

**Validation rules from requirements**:
- Title must be provided (non-empty)
- Task belongs to a single authenticated user
- Completed status can be toggled via PATCH endpoint

## User Entity (Authentication)
Represents authenticated user data available on the frontend:

```typescript
interface User {
  id: string;                    // User's unique identifier
  email: string;                 // User's email address
  name?: string;                 // Optional display name
  createdAt: string;             // Account creation timestamp
  jwtToken: string;              // Current session JWT token
}
```

## API Response Types
Standardized response types for API communication:

```typescript
interface ApiResponse<T> {
  data: T;
  success: boolean;
  message?: string;
}

interface TaskApiResponse extends ApiResponse<Task> {}
interface TasksApiResponse extends ApiResponse<Task[]> {}
interface AuthResponse extends ApiResponse<{ user: User; token: string; }>
```

## Theme Configuration
Type definition for theme management:

```typescript
type Theme = 'light' | 'dark';

interface ThemeConfig {
  mode: Theme;
  updateTheme: (theme: Theme) => void;
  toggleTheme: () => void;
}
```

## Form State Types
Types for managing form states in the UI:

```typescript
interface TaskFormData {
  title: string;
  description?: string;
  dueDate?: string;
}

interface FormState {
  loading: boolean;
  error?: string;
  success?: boolean;
}
```

## Animation Configuration
Type definitions for animation properties:

```typescript
interface AnimationProps {
  duration?: number;
  delay?: number;
  stiffness?: number;
  damping?: number;
}
```

## Filter and Sort Options
Types for task filtering and sorting functionality:

```typescript
type TaskFilter = 'all' | 'completed' | 'pending';

type TaskSortOrder = 'asc' | 'desc';
type TaskSortField = 'createdAt' | 'dueDate' | 'title';

interface TaskFilters {
  status: TaskFilter;
  sortOrder: TaskSortOrder;
  sortBy: TaskSortField;
}
```