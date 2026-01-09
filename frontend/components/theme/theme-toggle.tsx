import React from 'react';
import { motion } from 'framer-motion';
import { useTheme } from '@/hooks/use-theme';

interface ThemeToggleProps {
  className?: string;
}

export const ThemeToggle: React.FC<ThemeToggleProps> = ({ className = '' }) => {
  const { theme, toggleTheme } = useTheme();

  return (
    <motion.button
      onClick={toggleTheme}
      className={`relative rounded-full w-14 h-8 flex items-center justify-center p-1 ${className}`}
      whileHover={{ scale: 1.05 }}
      whileTap={{ scale: 0.95 }}
      aria-label={`Switch to ${theme === 'light' ? 'dark' : 'light'} mode`}
    >
      <div className="relative w-full h-full rounded-full overflow-hidden">
        <div className="absolute inset-0 bg-gradient-to-r from-neon-blue to-neon-purple rounded-full"></div>
        <div className="absolute inset-1 bg-dark-surface dark:bg-dark-background rounded-full flex items-center justify-center">
          <motion.div
            className={`w-6 h-6 rounded-full ${
              theme === 'light'
                ? 'bg-yellow-400 translate-x-0'
                : 'bg-indigo-700 translate-x-6'
            }`}
            animate={{ x: theme === 'light' ? 0 : 24 }}
            transition={{ type: 'spring', stiffness: 300, damping: 20 }}
          >
            {theme === 'light' ? '☀️' : '🌙'}
          </motion.div>
        </div>
      </div>
    </motion.button>
  );
};