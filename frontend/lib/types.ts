// Task Entity - Represents a user's task with properties that map to the backend model
export interface Task {
  id: string;                    // Unique identifier for the task
  title: string;                 // Title of the task (required)
  description?: string;          // Optional detailed description
  dueDate?: string;              // ISO date string for due date (optional)
  completed: boolean;            // Status indicator (true = completed)
  userId: string;                // Foreign key linking to user who owns the task
  createdAt: string;             // ISO timestamp when task was created
  updatedAt: string;             // ISO timestamp when task was last updated
}

// User Entity (Authentication) - Represents authenticated user data available on the frontend
export interface User {
  id: string;                    // User's unique identifier
  email: string;                 // User's email address
  name?: string;                 // Optional display name
  createdAt: string;             // Account creation timestamp
  jwtToken: string;              // Current session JWT token
}

// API Response Types - Standardized response types for API communication
export interface ApiResponse<T> {
  data?: T;
  success: boolean;
  message?: string;
}

export interface TaskApiResponse extends ApiResponse<Task> {}
export interface TasksApiResponse extends ApiResponse<Task[]> {}
export interface AuthResponse extends ApiResponse<{ user: User; token: string }> {}

// Theme Configuration - Type definition for theme management
export type Theme = 'light' | 'dark';

export interface ThemeConfig {
  mode: Theme;
  updateTheme: (theme: Theme) => void;
  toggleTheme: () => void;
}

// Form State Types - Types for managing form states in the UI
export interface TaskFormData {
  title: string;
  description?: string;
  dueDate?: string;
}

export interface FormState {
  loading: boolean;
  error?: string;
  success?: boolean;
}

// Animation Configuration - Type definitions for animation properties
export interface AnimationProps {
  duration?: number;
  delay?: number;
  stiffness?: number;
  damping?: number;
}

// Filter and Sort Options - Types for task filtering and sorting functionality
export type TaskFilter = 'all' | 'completed' | 'pending';

export type TaskSortOrder = 'asc' | 'desc';
export type TaskSortField = 'createdAt' | 'dueDate' | 'title';

export interface TaskFilters {
  status: TaskFilter;
  sortOrder: TaskSortOrder;
  sortBy: TaskSortField;
}