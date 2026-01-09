import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { Task } from '@/lib/types';
import { MotionWrapper } from '@/components/animations/motion-wrapper';

interface TaskFormProps {
  task?: Task;
  onSubmit: (taskData: Partial<Task>) => void;
  onCancel: () => void;
}

export const TaskForm: React.FC<TaskFormProps> = ({ task, onSubmit, onCancel }) => {
  const [title, setTitle] = useState(task?.title || '');
  const [description, setDescription] = useState(task?.description || '');
  const [dueDate, setDueDate] = useState(task?.dueDate || '');

  useEffect(() => {
    if (task) {
      setTitle(task.title);
      setDescription(task.description || '');
      setDueDate(task.dueDate || '');
    } else {
      setTitle('');
      setDescription('');
      setDueDate('');
    }
  }, [task]);

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();

    const taskData: Partial<Task> = {
      title,
      description: description || undefined,
      dueDate: dueDate || undefined,
    };

    if (task) {
      // If editing, include the ID
      taskData.id = task.id;
    }

    onSubmit(taskData);
  };

  return (
    <MotionWrapper variant="slideIn" className="bg-surface rounded-xl p-6 border border-secondary/30">
      <h3 className="text-xl font-semibold mb-4 text-primary">
        {task ? 'Edit Task' : 'Create New Task'}
      </h3>

      <form onSubmit={handleSubmit} className="space-y-4">
        <div>
          <label htmlFor="title" className="block text-sm font-medium mb-2">
            Title *
          </label>
          <input
            id="title"
            type="text"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
            className="w-full px-4 py-3 rounded-lg bg-surface border border-secondary/30 focus:border-neon-blue focus:outline-none focus:ring-2 focus:ring-neon-blue/50 text-primary transition-colors"
            placeholder="Task title"
            required
          />
        </div>

        <div>
          <label htmlFor="description" className="block text-sm font-medium mb-2">
            Description
          </label>
          <textarea
            id="description"
            value={description}
            onChange={(e) => setDescription(e.target.value)}
            className="w-full px-4 py-3 rounded-lg bg-dark-surface dark:bg-surface border border-secondary/30 focus:border-neon-blue focus:outline-none focus:ring-2 focus:ring-neon-blue/50 text-primary transition-colors min-h-[100px]"
            placeholder="Task description (optional)"
          />
        </div>

        <div>
          <label htmlFor="dueDate" className="block text-sm font-medium mb-2">
            Due Date
          </label>
          <input
            id="dueDate"
            type="date"
            value={dueDate}
            onChange={(e) => setDueDate(e.target.value)}
            className="w-full px-4 py-3 rounded-lg bg-surface border border-secondary/30 focus:border-neon-blue focus:outline-none focus:ring-2 focus:ring-neon-blue/50 text-primary transition-colors"
          />
        </div>

        <div className="flex justify-end gap-3 pt-4">
          <button
            type="button"
            onClick={onCancel}
            className="px-4 py-2 rounded-lg border border-secondary/50 text-primary hover:bg-secondary/20 transition-colors"
          >
            Cancel
          </button>
          <motion.button
            type="submit"
            className="px-4 py-2 bg-gradient-to-r from-neon-blue to-neon-purple text-white rounded-lg shadow-neon-blue hover:shadow-lg transition-all duration-300"
            whileHover={{ scale: 1.02 }}
            whileTap={{ scale: 0.98 }}
          >
            {task ? 'Update Task' : 'Create Task'}
          </motion.button>
        </div>
      </form>
    </MotionWrapper>
  );
};