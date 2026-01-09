import { User } from './types';

class AuthUtils {
  private static readonly TOKEN_KEY = 'jwt_token';
  private static readonly USER_KEY = 'user_data';

  /**
   * Store user data and JWT token in localStorage
   */
  static storeUserData(user: User): void {
    localStorage.setItem(this.USER_KEY, JSON.stringify(user));
    localStorage.setItem(this.TOKEN_KEY, user.jwtToken);
  }

  /**
   * Retrieve user data from localStorage
   */
  static getUserData(): User | null {
    const userData = localStorage.getItem(this.USER_KEY);
    if (!userData) return null;

    try {
      return JSON.parse(userData);
    } catch (error) {
      console.error('Failed to parse user data:', error);
      return null;
    }
  }

  /**
   * Retrieve JWT token from localStorage
   */
  static getToken(): string | null {
    return localStorage.getItem(this.TOKEN_KEY);
  }

  /**
   * Remove user data and token from localStorage
   */
  static clearUserData(): void {
    localStorage.removeItem(this.USER_KEY);
    localStorage.removeItem(this.TOKEN_KEY);
  }

  /**
   * Check if user is authenticated
   */
  static isAuthenticated(): boolean {
    const token = this.getToken();
    return !!token;
  }

  /**
   * Check if JWT token is expired
   * This is a simplified check - in production, you might want to decode the JWT and check exp claim
   */
  static isTokenExpired(): boolean {
    const token = this.getToken();
    if (!token) return true;

    try {
      // In a real implementation, you would decode the JWT and check the exp claim
      // For now, we'll just return false as a placeholder
      return false;
    } catch (error) {
      console.error('Error checking token expiration:', error);
      return true;
    }
  }

  /**
   * Get user ID from stored user data
   */
  static getUserId(): string | null {
    const user = this.getUserData();
    return user ? user.id : null;
  }

  /**
   * Refresh JWT token if needed
   * This is a placeholder implementation - in production, you would call your refresh endpoint
   */
  static async refreshToken(): Promise<boolean> {
    // Placeholder implementation
    // In a real app, you would call your backend's refresh token endpoint
    const refreshToken = localStorage.getItem('refresh_token');

    if (!refreshToken) {
      return false;
    }

    try {
      // Call refresh endpoint
      // const response = await fetch('/api/auth/refresh', {
      //   method: 'POST',
      //   headers: { 'Content-Type': 'application/json' },
      //   body: JSON.stringify({ refreshToken })
      // });

      // if (response.ok) {
      //   const data = await response.json();
      //   localStorage.setItem(this.TOKEN_KEY, data.token);
      //   return true;
      // }

      // For now, return true as a placeholder
      return true;
    } catch (error) {
      console.error('Error refreshing token:', error);
      return false;
    }
  }
}

export default AuthUtils;