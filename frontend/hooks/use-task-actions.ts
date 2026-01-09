import { useState, useEffect } from 'react';
import { Task, TaskFilter, TaskSortOrder, TaskSortField, TaskFilters } from '@/lib/types';
import { apiClient } from '@/lib/api';
import AuthUtils from '@/lib/auth';

interface UseTaskActionsReturn {
  tasks: Task[];
  loading: boolean;
  error: string | null;
  filters: TaskFilters;
  setFilters: (filters: TaskFilters) => void;
  fetchTasks: () => Promise<void>;
  createTask: (taskData: Partial<Task>) => Promise<void>;
  updateTask: (taskId: string, taskData: Partial<Task>) => Promise<void>;
  deleteTask: (taskId: string) => Promise<void>;
  toggleTaskCompletion: (taskId: string) => Promise<void>;
}

export function useTaskActions(): UseTaskActionsReturn {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);
  const [filters, setFilters] = useState<TaskFilters>({
    status: 'all',
    sortOrder: 'asc',
    sortBy: 'createdAt',
  });

  const userId = AuthUtils.getUserId();

  if (!userId) {
    throw new Error('User not authenticated');
  }

  const fetchTasks = async (): Promise<void> => {
    if (!userId) return;

    setLoading(true);
    setError(null);

    try {
      const response = await apiClient.getTasks(userId);
      if (response.success && response.data) {
        setTasks(response.data);
      } else {
        setError(response.message || 'Failed to fetch tasks');
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Unknown error occurred');
    } finally {
      setLoading(false);
    }
  };

  const createTask = async (taskData: Partial<Task>): Promise<void> => {
    if (!userId) return;

    setLoading(true);
    setError(null);

    try {
      const response = await apiClient.createTask(userId, taskData);
      if (response.success && response.data) {
        setTasks(prev => [...prev, response.data]);
      } else {
        setError(response.message || 'Failed to create task');
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Unknown error occurred');
    } finally {
      setLoading(false);
    }
  };

  const updateTask = async (taskId: string, taskData: Partial<Task>): Promise<void> => {
    if (!userId) return;

    setLoading(true);
    setError(null);

    try {
      const response = await apiClient.updateTask(userId, taskId, taskData);
      if (response.success && response.data) {
        setTasks(prev => prev.map(task => task.id === taskId ? response.data! : task));
      } else {
        setError(response.message || 'Failed to update task');
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Unknown error occurred');
    } finally {
      setLoading(false);
    }
  };

  const deleteTask = async (taskId: string): Promise<void> => {
    if (!userId) return;

    setLoading(true);
    setError(null);

    try {
      const response = await apiClient.deleteTask(userId, taskId);
      if (response.success) {
        setTasks(prev => prev.filter(task => task.id !== taskId));
      } else {
        setError(response.message || 'Failed to delete task');
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Unknown error occurred');
    } finally {
      setLoading(false);
    }
  };

  const toggleTaskCompletion = async (taskId: string): Promise<void> => {
    if (!userId) return;

    setLoading(true);
    setError(null);

    try {
      const response = await apiClient.toggleTaskCompletion(userId, taskId);
      if (response.success && response.data) {
        setTasks(prev => prev.map(task =>
          task.id === taskId ? response.data! : task
        ));
      } else {
        setError(response.message || 'Failed to toggle task completion');
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Unknown error occurred');
    } finally {
      setLoading(false);
    }
  };

  // Apply filters when tasks or filters change
  useEffect(() => {
    let filteredTasks = [...tasks];

    // Apply status filter
    if (filters.status !== 'all') {
      filteredTasks = filteredTasks.filter(task => {
        if (filters.status === 'completed') return task.completed;
        if (filters.status === 'pending') return !task.completed;
        return true;
      });
    }

    // Apply sorting
    filteredTasks.sort((a, b) => {
      let aValue: string | boolean | Date = '';
      let bValue: string | boolean | Date = '';

      switch (filters.sortBy) {
        case 'title':
          aValue = a.title.toLowerCase();
          bValue = b.title.toLowerCase();
          break;
        case 'dueDate':
          aValue = a.dueDate || '';
          bValue = b.dueDate || '';
          break;
        case 'createdAt':
        default:
          aValue = a.createdAt;
          bValue = b.createdAt;
          break;
      }

      // Convert to comparable values
      if (typeof aValue === 'string' && typeof bValue === 'string') {
        if (filters.sortOrder === 'asc') {
          return aValue < bValue ? -1 : aValue > bValue ? 1 : 0;
        } else {
          return aValue > bValue ? -1 : aValue < bValue ? 1 : 0;
        }
      } else {
        return 0;
      }
    });

    setTasks(filteredTasks);
  }, [filters, tasks]);

  return {
    tasks,
    loading,
    error,
    filters,
    setFilters,
    fetchTasks,
    createTask,
    updateTask,
    deleteTask,
    toggleTaskCompletion,
  };
}