import React from 'react';
import { motion } from 'framer-motion';

interface NeonWrapperProps {
  children: React.ReactNode;
  color?: 'blue' | 'pink' | 'purple' | 'green' | 'yellow' | 'orange';
  animateOnHover?: boolean;
  pulse?: boolean;
  className?: string;
}

export const NeonWrapper: React.FC<NeonWrapperProps> = ({
  children,
  color = 'blue',
  animateOnHover = true,
  pulse = false,
  className = ''
}) => {
  const neonColors = {
    blue: 'shadow-neon-blue',
    pink: 'shadow-neon-pink',
    purple: 'shadow-neon-purple',
    green: 'shadow-neon-green',
    yellow: 'shadow-neon-yellow',
    orange: 'shadow-neon-orange',
  };

  const hoverEffect = animateOnHover
    ? 'hover:shadow-neon hover:scale-105 transition-all duration-300 ease-in-out'
    : '';

  const pulseEffect = pulse ? 'animate-pulse-neon' : '';

  const colorClass = neonColors[color];

  return (
    <motion.div
      className={`relative ${colorClass} ${hoverEffect} ${pulseEffect} ${className}`}
      whileHover={animateOnHover ? { scale: 1.03 } : {}}
      whileTap={animateOnHover ? { scale: 0.98 } : {}}
      transition={{ type: 'spring', stiffness: 300, damping: 20 }}
    >
      {children}
    </motion.div>
  );
};