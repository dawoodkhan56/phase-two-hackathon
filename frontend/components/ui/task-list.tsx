import React, { useState } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Task } from '@/lib/types';
import { TaskCard } from '@/components/ui/task-card';
import { TaskForm } from '@/components/ui/task-form';
import { useTaskActions } from '@/hooks/use-task-actions';
import { MotionWrapper } from '@/components/animations/motion-wrapper';

export const TaskList: React.FC = () => {
  const {
    tasks,
    loading,
    error,
    filters,
    setFilters,
    createTask,
    updateTask,
    deleteTask,
    toggleTaskCompletion
  } = useTaskActions();

  const [showForm, setShowForm] = useState(false);
  const [editingTask, setEditingTask] = useState<Task | null>(null);

  const handleCreateTask = async (taskData: Partial<Task>) => {
    await createTask(taskData);
    setShowForm(false);
  };

  const handleUpdateTask = async (taskData: Partial<Task>) => {
    if (editingTask) {
      await updateTask(editingTask.id, taskData);
      setEditingTask(null);
    }
  };

  const handleEdit = (task: Task) => {
    setEditingTask(task);
    setShowForm(true);
  };

  const handleFilterChange = (filterType: 'status' | 'sortBy' | 'sortOrder', value: string) => {
    setFilters({
      ...filters,
      [filterType]: value
    });
  };

  if (loading) {
    return (
      <div className="flex justify-center items-center h-64">
        <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-neon-blue"></div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="p-4 bg-red-500/20 text-red-300 rounded-lg border border-red-500/50">
        Error: {error}
      </div>
    );
  }

  return (
    <div>
      <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4 mb-6">
        <h2 className="text-2xl font-bold text-primary">Your Tasks</h2>

        <div className="flex flex-wrap gap-3 w-full sm:w-auto">
          <select
            value={filters.status}
            onChange={(e) => handleFilterChange('status', e.target.value)}
            className="px-3 py-2 rounded-lg bg-surface border border-secondary/30 text-primary focus:border-neon-blue focus:outline-none focus:ring-2 focus:ring-neon-blue/50"
          >
            <option value="all">All Tasks</option>
            <option value="completed">Completed</option>
            <option value="pending">Pending</option>
          </select>

          <select
            value={filters.sortBy}
            onChange={(e) => handleFilterChange('sortBy', e.target.value)}
            className="px-3 py-2 rounded-lg bg-surface border border-secondary/30 text-primary focus:border-neon-blue focus:outline-none focus:ring-2 focus:ring-neon-blue/50"
          >
            <option value="createdAt">Sort by Date</option>
            <option value="title">Sort by Title</option>
            <option value="dueDate">Sort by Due Date</option>
          </select>

          <select
            value={filters.sortOrder}
            onChange={(e) => handleFilterChange('sortOrder', e.target.value)}
            className="px-3 py-2 rounded-lg bg-surface border border-secondary/30 text-primary focus:border-neon-blue focus:outline-none focus:ring-2 focus:ring-neon-blue/50"
          >
            <option value="asc">Ascending</option>
            <option value="desc">Descending</option>
          </select>

          <motion.button
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            onClick={() => {
              setEditingTask(null);
              setShowForm(true);
            }}
            className="px-4 py-2 bg-gradient-to-r from-neon-blue to-neon-purple text-white rounded-lg shadow-neon-blue hover:shadow-lg transition-all duration-300 whitespace-nowrap"
          >
            + Add Task
          </motion.button>
        </div>
      </div>

      {showForm && (
        <MotionWrapper variant="slideIn" className="mb-6">
          <TaskForm
            task={editingTask || undefined}
            onSubmit={editingTask ? handleUpdateTask : handleCreateTask}
            onCancel={() => {
              setShowForm(false);
              setEditingTask(null);
            }}
          />
        </MotionWrapper>
      )}

      <AnimatePresence>
        {tasks.length === 0 ? (
          <div className="text-center py-12 text-secondary">
            <p className="text-xl">No tasks yet</p>
            <p className="mt-2">Add your first task to get started!</p>
          </div>
        ) : (
          <motion.div
            layout
            className="space-y-4"
          >
            <AnimatePresence>
              {tasks.map((task) => (
                <TaskCard
                  key={task.id}
                  task={task}
                  onToggleComplete={toggleTaskCompletion}
                  onDelete={deleteTask}
                  onEdit={handleEdit}
                />
              ))}
            </AnimatePresence>
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  );
};