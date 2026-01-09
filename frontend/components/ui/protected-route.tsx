'use client';

import React, { useEffect } from 'react';
import { useRouter } from 'next/navigation';
import AuthUtils from '@/lib/auth';

interface ProtectedRouteProps {
  children: React.ReactNode;
  fallback?: React.ReactNode;
}

export const ProtectedRoute: React.FC<ProtectedRouteProps> = ({
  children,
  fallback = <div>Loading...</div>
}) => {
  const router = useRouter();
  const [isLoading, setIsLoading] = React.useState(true);

  useEffect(() => {
    const checkAuth = async () => {
      // Check if user is authenticated
      if (!AuthUtils.isAuthenticated()) {
        // Redirect to login if not authenticated
        router.push('/auth/login');
      } else {
        setIsLoading(false);
      }
    };

    checkAuth();
  }, [router]);

  if (isLoading) {
    return fallback;
  }

  return <>{children}</>;
};