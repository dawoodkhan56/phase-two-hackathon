import React from 'react';
import Link from 'next/link';
import { ThemeToggle } from '@/components/theme/theme-toggle';
import { MotionWrapper } from '@/components/animations/motion-wrapper';
import { NeonWrapper } from '@/components/animations/neon-wrapper';
import AuthUtils from '@/lib/auth';

export const Navbar: React.FC = () => {
  const user = AuthUtils.getUserData();
  const isAuthenticated = AuthUtils.isAuthenticated();

  const handleLogout = () => {
    AuthUtils.clearUserData();
    // In a real app, you'd redirect to login page
    window.location.href = '/auth/login';
  };

  return (
    <nav className="sticky top-0 z-10 bg-surface/80 backdrop-blur-sm border-b border-secondary/20">
      <div className="container mx-auto px-4 py-4">
        <div className="flex justify-between items-center">
          <MotionWrapper variant="fadeIn">
            <Link href="/dashboard" className="text-2xl font-bold bg-gradient-to-r from-neon-blue to-neon-purple bg-clip-text text-transparent">
              Todo App
            </Link>
          </MotionWrapper>

          <div className="flex items-center gap-4">
            {isAuthenticated && user && (
              <div className="flex items-center gap-3">
                <span className="text-primary hidden sm:inline">
                  Welcome, {user.name || user.email.split('@')[0]}
                </span>

                <div className="w-8 h-8 rounded-full bg-gradient-to-r from-neon-blue to-neon-purple flex items-center justify-center text-white text-sm font-bold">
                  {user.name?.charAt(0)?.toUpperCase() || user.email.charAt(0).toUpperCase()}
                </div>
              </div>
            )}

            <ThemeToggle />

            {isAuthenticated ? (
              <button
                onClick={handleLogout}
                className="px-4 py-2 rounded-lg border border-secondary/50 text-primary hover:bg-secondary/20 transition-colors"
              >
                Logout
              </button>
            ) : (
              <Link
                href="/auth/login"
                className="px-4 py-2 rounded-lg border border-secondary/50 text-primary hover:bg-secondary/20 transition-colors"
              >
                Login
              </Link>
            )}
          </div>
        </div>
      </div>
    </nav>
  );
};