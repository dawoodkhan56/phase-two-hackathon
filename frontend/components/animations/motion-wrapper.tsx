import React from 'react';
import { motion, Variants } from 'framer-motion';

interface MotionWrapperProps {
  children: React.ReactNode;
  variant?: 'fadeIn' | 'slideIn' | 'stagger' | 'bounce' | 'scale';
  delay?: number;
  duration?: number;
  className?: string;
  initial?: any;
  animate?: any;
  exit?: any;
}

const variants: Record<string, Variants> = {
  fadeIn: {
    hidden: { opacity: 0 },
    visible: {
      opacity: 1,
      transition: { duration: 0.5 }
    }
  },
  slideIn: {
    hidden: { x: -20, opacity: 0 },
    visible: {
      x: 0,
      opacity: 1,
      transition: { duration: 0.5 }
    }
  },
  stagger: {
    hidden: { opacity: 0, y: 20 },
    visible: {
      opacity: 1,
      y: 0,
      transition: {
        staggerChildren: 0.1
      }
    }
  },
  bounce: {
    hidden: { scale: 0.8, opacity: 0 },
    visible: {
      scale: 1,
      opacity: 1,
      transition: {
        type: 'spring',
        stiffness: 300,
        damping: 20
      }
    }
  },
  scale: {
    hidden: { scale: 0.8, opacity: 0 },
    visible: {
      scale: 1,
      opacity: 1,
      transition: { duration: 0.3 }
    }
  }
};

export const MotionWrapper: React.FC<MotionWrapperProps> = ({
  children,
  variant = 'fadeIn',
  delay = 0,
  duration = 0.5,
  className = '',
  initial,
  animate,
  exit
}) => {
  const computedVariants = variants[variant];

  return (
    <motion.div
      className={className}
      initial={initial !== undefined ? initial : "hidden"}
      animate={animate !== undefined ? animate : "visible"}
      exit={exit}
      variants={computedVariants}
      transition={{
        delay,
        duration,
        type: 'spring',
        stiffness: 100,
        damping: 15
      }}
    >
      {children}
    </motion.div>
  );
};