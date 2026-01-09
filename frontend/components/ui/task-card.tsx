import React from 'react';
import { motion } from 'framer-motion';
import { Task } from '@/lib/types';
import { NeonWrapper } from '@/components/animations/neon-wrapper';

interface TaskCardProps {
  task: Task;
  onToggleComplete: (id: string) => void;
  onDelete: (id: string) => void;
  onEdit: (task: Task) => void;
}

export const TaskCard: React.FC<TaskCardProps> = ({ task, onToggleComplete, onDelete, onEdit }) => {
  const formatDate = (dateString?: string) => {
    if (!dateString) return '';
    return new Date(dateString).toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'short',
      day: 'numeric'
    });
  };

  const isOverdue = task.dueDate ? new Date(task.dueDate) < new Date() && !task.completed : false;

  return (
    <motion.div
      layout
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      exit={{ opacity: 0, y: -20 }}
      className={`relative p-6 rounded-xl bg-surface border transition-all duration-300 ${
        task.completed
          ? 'border-green-500/30 bg-green-500/10'
          : isOverdue
          ? 'border-red-500/30 bg-red-500/10'
          : 'border-secondary/30 hover:border-accent/50'
      }`}
    >
      <div className="flex items-start gap-4">
        <button
          onClick={() => onToggleComplete(task.id)}
          className={`flex-shrink-0 w-6 h-6 rounded-full border-2 flex items-center justify-center mt-1 ${
            task.completed
              ? 'bg-green-500 border-green-500'
              : 'border-secondary hover:border-neon-blue'
          }`}
          aria-label={task.completed ? 'Mark as incomplete' : 'Mark as complete'}
        >
          {task.completed && (
            <span className="text-white text-sm">✓</span>
          )}
        </button>

        <div className="flex-1 min-w-0">
          <h3
            className={`text-lg font-semibold truncate ${
              task.completed ? 'line-through text-secondary' : 'text-primary'
            }`}
          >
            {task.title}
          </h3>

          {task.description && (
            <p className="text-secondary mt-2 text-sm">{task.description}</p>
          )}

          <div className="flex items-center gap-4 mt-4 text-sm">
            {task.dueDate && (
              <div className={`flex items-center ${isOverdue && !task.completed ? 'text-red-400' : 'text-secondary'}`}>
                <span>📅</span>
                <span className="ml-1">{formatDate(task.dueDate)}</span>
                {isOverdue && !task.completed && (
                  <span className="ml-2 px-2 py-1 bg-red-500/20 rounded-full text-xs animate-pulse">
                    Overdue
                  </span>
                )}
              </div>
            )}

            <div className="text-secondary">
              <span>⏱️</span>
              <span className="ml-1">{formatDate(task.createdAt)}</span>
            </div>
          </div>
        </div>

        <div className="flex gap-2">
          <button
            onClick={() => onEdit(task)}
            className="p-2 rounded-lg hover:bg-secondary/20 transition-colors"
            aria-label="Edit task"
          >
            ✏️
          </button>
          <button
            onClick={() => onDelete(task.id)}
            className="p-2 rounded-lg hover:bg-red-500/20 transition-colors"
            aria-label="Delete task"
          >
            🗑️
          </button>
        </div>
      </div>

      {/* Neon glow effect for active tasks */}
      {!task.completed && !isOverdue && (
        <div className="absolute inset-0 rounded-xl pointer-events-none border border-transparent"
             style={{
               boxShadow: '0 0 10px rgba(0, 240, 255, 0.2)',
             }} />
      )}
    </motion.div>
  );
};