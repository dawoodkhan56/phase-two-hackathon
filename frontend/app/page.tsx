'use client';

import React from 'react';
import Link from 'next/link';
import { MotionWrapper } from '@/components/animations/motion-wrapper';
import { NeonWrapper } from '@/components/animations/neon-wrapper';

export default function HomePage() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-dark-background to-surface flex flex-col">
      <header className="container mx-auto px-4 py-8">
        <MotionWrapper variant="fadeIn">
          <h1 className="text-5xl md:text-7xl font-bold text-center bg-gradient-to-r from-neon-blue to-neon-purple bg-clip-text text-transparent mb-4">
            Todo App
          </h1>
          <p className="text-xl text-center text-secondary max-w-2xl mx-auto">
            A modern, animated todo application with neon styling and smooth interactions
          </p>
        </MotionWrapper>
      </header>

      <main className="flex-grow flex items-center justify-center p-4">
        <MotionWrapper variant="bounce" className="w-full max-w-md">
          <NeonWrapper color="blue" className="p-8 rounded-2xl">
            <div className="text-center">
              <h2 className="text-2xl font-bold text-primary mb-6">Get Started</h2>
              <p className="text-secondary mb-8">
                Join thousands of users who organize their tasks with style
              </p>

              <div className="flex flex-col sm:flex-row gap-4 justify-center">
                <Link href="/auth/signup">
                  <button className="px-6 py-3 bg-gradient-to-r from-neon-blue to-neon-purple text-white font-semibold rounded-lg shadow-neon-blue hover:shadow-lg transition-all duration-300 w-full sm:w-auto">
                    Create Account
                  </button>
                </Link>

                <Link href="/auth/login">
                  <button className="px-6 py-3 border border-neon-blue text-neon-blue font-semibold rounded-lg hover:bg-neon-blue/10 transition-colors w-full sm:w-auto">
                    Sign In
                  </button>
                </Link>
              </div>
            </div>
          </NeonWrapper>
        </MotionWrapper>
      </main>

      <footer className="container mx-auto px-4 py-8 text-center text-secondary">
        <p>DAWOOD KHAN © {new Date().getFullYear()} Todo App. All rights reserved.</p>
      </footer>
    </div>
  );
}