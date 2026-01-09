import React, { useState } from 'react';
import { motion } from 'framer-motion';
import { NeonWrapper } from '@/components/animations/neon-wrapper';
import { MotionWrapper } from '@/components/animations/motion-wrapper';

interface AuthFormProps {
  mode: 'login' | 'signup';
  onSubmit: (credentials: { email: string; password: string; name?: string }) => void;
  loading?: boolean;
  error?: string | null;
}

export const AuthForm: React.FC<AuthFormProps> = ({ mode, onSubmit, loading = false, error }) => {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [name, setName] = useState('');

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    onSubmit({
      email,
      password,
      ...(mode === 'signup' && name ? { name } : {})
    });
  };

  return (
    <MotionWrapper variant="fadeIn" className="w-full max-w-md">
      <NeonWrapper color="blue" className="p-8 rounded-xl bg-surface">
        <div className="text-center mb-8">
          <h2 className="text-3xl font-bold text-neon-blue mb-2">
            {mode === 'login' ? 'Welcome Back' : 'Create Account'}
          </h2>
          <p className="text-secondary">
            {mode === 'login' ? 'Sign in to your account' : 'Join us today'}
          </p>
        </div>

        {error && (
          <motion.div
            initial={{ opacity: 0, y: -10 }}
            animate={{ opacity: 1, y: 0 }}
            className="mb-4 p-3 bg-red-500/20 text-red-300 rounded-lg border border-red-500/50"
          >
            {error}
          </motion.div>
        )}

        <form onSubmit={handleSubmit} className="space-y-6">
          {mode === 'signup' && (
            <div>
              <label htmlFor="name" className="block text-sm font-medium mb-2">
                Name
              </label>
              <input
                id="name"
                type="text"
                value={name}
                onChange={(e) => setName(e.target.value)}
                className="w-full px-4 py-3 rounded-lg bg-surface border border-secondary/30 focus:border-neon-blue focus:outline-none focus:ring-2 focus:ring-neon-blue/50 text-primary transition-colors"
                placeholder="Your name"
                required={mode === 'signup'}
              />
            </div>
          )}

          <div>
            <label htmlFor="email" className="block text-sm font-medium mb-2">
              Email
            </label>
            <input
              id="email"
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              className="w-full px-4 py-3 rounded-lg bg-surface border border-secondary/30 focus:border-neon-blue focus:outline-none focus:ring-2 focus:ring-neon-blue/50 text-primary transition-colors"
              placeholder="your@email.com"
              required
            />
          </div>

          <div>
            <label htmlFor="password" className="block text-sm font-medium mb-2">
              Password
            </label>
            <input
              id="password"
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              className="w-full px-4 py-3 rounded-lg bg-surface border border-secondary/30 focus:border-neon-blue focus:outline-none focus:ring-2 focus:ring-neon-blue/50 text-primary transition-colors"
              placeholder="••••••••"
              required
            />
          </div>

          <motion.button
            type="submit"
            disabled={loading}
            className="w-full py-3 px-4 bg-gradient-to-r from-neon-blue to-neon-purple text-white font-semibold rounded-lg shadow-neon-blue hover:shadow-lg transition-all duration-300 disabled:opacity-50 disabled:cursor-not-allowed"
            whileHover={{ scale: 1.02 }}
            whileTap={{ scale: 0.98 }}
          >
            {loading ? (
              <span className="flex items-center justify-center">
                <span className="animate-spin mr-2">⏳</span>
                {mode === 'login' ? 'Signing In...' : 'Creating Account...'}
              </span>
            ) : mode === 'login' ? (
              'Sign In'
            ) : (
              'Sign Up'
            )}
          </motion.button>
        </form>

        <div className="mt-6 text-center text-sm">
          <p>
            {mode === 'login'
              ? "Don't have an account? "
              : "Already have an account? "}
            <a
              href={mode === 'login' ? '/auth/signup' : '/auth/login'}
              className="text-neon-blue hover:underline font-medium"
            >
              {mode === 'login' ? 'Sign up' : 'Sign in'}
            </a>
          </p>
        </div>
      </NeonWrapper>
    </MotionWrapper>
  );
};