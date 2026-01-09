'use client';

import React from 'react';
import { AuthForm } from '@/components/ui/auth-form';
import { NeonWrapper } from '@/components/animations/neon-wrapper';
import { MotionWrapper } from '@/components/animations/motion-wrapper';
import { useRouter } from 'next/navigation';
import AuthUtils from '@/lib/auth';

export default function LoginPage() {
  const router = useRouter();
  const [loading, setLoading] = React.useState(false);
  const [error, setError] = React.useState<string | null>(null);

  const handleLogin = async ({ email, password }: { email: string; password: string }) => {
    setLoading(true);
    setError(null);

    try {
      // In a real implementation, you would call your backend login API
      // For now, we'll simulate a successful login
      await new Promise(resolve => setTimeout(resolve, 1000)); // Simulate API call

      // Create a mock user with a JWT token
      const mockUser = {
        id: 'user-123',
        email,
        name: email.split('@')[0], // Use part of email as name
        createdAt: new Date().toISOString(),
        jwtToken: 'mock-jwt-token-for-demo-purposes'
      };

      AuthUtils.storeUserData(mockUser);

      // Redirect to dashboard
      router.push('/dashboard');
      router.refresh(); // Refresh to update auth state
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Login failed');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-dark-background to-surface p-4">
      <MotionWrapper variant="fadeIn" className="w-full max-w-md">
        <NeonWrapper color="purple" className="p-1 rounded-2xl">
          <div className="bg-dark-surface dark:bg-dark-background rounded-2xl p-8">
            <div className="text-center mb-8">
              <h1 className="text-4xl font-bold bg-gradient-to-r from-neon-blue to-neon-purple bg-clip-text text-transparent">
                Todo App
              </h1>
              <p className="text-secondary mt-2">Sign in to your account</p>
            </div>

            <AuthForm
              mode="login"
              onSubmit={handleLogin}
              loading={loading}
              error={error}
            />
          </div>
        </NeonWrapper>
      </MotionWrapper>
    </div>
  );
}