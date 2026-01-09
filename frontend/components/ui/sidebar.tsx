import React, { useState } from 'react';
import Link from 'next/link';
import { motion } from 'framer-motion';
import { NeonWrapper } from '@/components/animations/neon-wrapper';

interface SidebarProps {
  isOpen: boolean;
  onClose: () => void;
}

export const Sidebar: React.FC<SidebarProps> = ({ isOpen, onClose }) => {
  const [activeItem, setActiveItem] = useState('dashboard');

  const menuItems = [
    { id: 'dashboard', label: 'Dashboard', href: '/dashboard' },
    { id: 'tasks', label: 'Tasks', href: '/tasks' },
    { id: 'calendar', label: 'Calendar', href: '#' },
    { id: 'settings', label: 'Settings', href: '#' },
    { id: 'agents', label: 'Agents', href: '#' },
    { id: 'skills', label: 'Skills', href: '#' },
  ];

  return (
    <>
      {/* Overlay */}
      {isOpen && (
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          exit={{ opacity: 0 }}
          className="fixed inset-0 bg-black/50 z-40 lg:hidden"
          onClick={onClose}
        />
      )}

      {/* Sidebar */}
      <motion.aside
        initial={{ x: '-100%' }}
        animate={{ x: isOpen ? 0 : '-100%' }}
        exit={{ x: '-100%' }}
        transition={{ type: 'tween', duration: 0.3 }}
        className="fixed left-0 top-0 h-full w-64 bg-surface z-50 shadow-xl lg:relative lg:translate-x-0 lg:z-0"
      >
        <div className="p-6 border-b border-secondary/20">
          <h2 className="text-xl font-bold bg-gradient-to-r from-neon-blue to-neon-purple bg-clip-text text-transparent">
            Todo App
          </h2>
        </div>

        <nav className="p-4">
          <ul className="space-y-2">
            {menuItems.map((item) => (
              <li key={item.id}>
                <Link href={item.href}>
                  <motion.a
                    whileHover={{ x: 5 }}
                    className={`block px-4 py-3 rounded-lg transition-colors ${
                      activeItem === item.id
                        ? 'bg-neon-blue/10 text-neon-blue border border-neon-blue/30'
                        : 'text-primary hover:bg-secondary/20'
                    }`}
                    onClick={() => {
                      setActiveItem(item.id);
                      if (window.innerWidth < 1024) onClose(); // Close on mobile after selection
                    }}
                  >
                    {item.label}
                  </motion.a>
                </Link>
              </li>
            ))}
          </ul>
        </nav>

        <div className="absolute bottom-0 left-0 right-0 p-4 border-t border-secondary/20">
          <button className="w-full py-3 bg-gradient-to-r from-neon-blue to-neon-purple text-white rounded-lg shadow-neon-blue hover:shadow-lg transition-all duration-300">
            Add New Task
          </button>
        </div>
      </motion.aside>
    </>
  );
};