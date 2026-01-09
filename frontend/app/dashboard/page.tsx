'use client';

import React from 'react';
import { ProtectedRoute } from '@/components/ui/protected-route';
import { TaskList } from '@/components/ui/task-list';
import { Navbar } from '@/components/ui/navbar';
import { MotionWrapper } from '@/components/animations/motion-wrapper';
import { NeonWrapper } from '@/components/animations/neon-wrapper';

export default function DashboardPage() {
  return (
    <ProtectedRoute>
      <div className="min-h-screen bg-gradient-to-br from-dark-background to-surface">
        <Navbar />

        <main className="container mx-auto px-4 py-8">
          <MotionWrapper variant="fadeIn" className="mb-8">
            <h1 className="text-4xl font-bold text-center mb-2 bg-gradient-to-r from-neon-blue to-neon-purple bg-clip-text text-transparent">
              Your Task Dashboard
            </h1>
            <p className="text-center text-secondary">
              Manage your tasks with style and efficiency
            </p>
          </MotionWrapper>

          <NeonWrapper color="blue" className="p-6 rounded-2xl">
            <TaskList />
          </NeonWrapper>
        </main>
      </div>
    </ProtectedRoute>
  );
}