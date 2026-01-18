"""
Better Auth Configuration for the Todo Backend API

This module provides configuration settings and utilities for Better Auth integration.
"""

from typing import Dict, Any, Optional
from datetime import timedelta
import os
from src.config.settings import settings


class BetterAuthConfig:
    """
    Configuration class for Better Auth integration.
    """

    # JWT Configuration
    JWT_ALGORITHM = settings.JWT_ALGORITHM
    JWT_EXPIRES_DELTA = timedelta(seconds=settings.JWT_EXPIRES_DELTA)

    # Better Auth specific settings
    BETTER_AUTH_SECRET = settings.BETTER_AUTH_SECRET
    BETTER_AUTH_URL = settings.BETTER_AUTH_URL

    # Session configuration
    SESSION_COOKIE_NAME = "__Secure-better-auth.session"
    SESSION_MAX_AGE = 7 * 24 * 60 * 60  # 7 days in seconds

    # Token refresh configuration
    REFRESH_TOKEN_ENABLED = True
    REFRESH_TOKEN_EXPIRES_IN = 30 * 24 * 60 * 60  # 30 days in seconds

    # Security settings
    CSRF_PROTECTION_ENABLED = True
    SAME_SITE_COOKIE_POLICY = "strict"  # Changed to strict for better security
    SECURE_COOKIE = settings.ENVIRONMENT.lower() in ["production", "staging"]

    # User configuration
    EMAIL_VERIFICATION_REQUIRED = False  # Set to True for production
    PASSWORD_MIN_LENGTH = 8
    PASSWORD_REQUIRE_SPECIAL_CHARS = False  # Set to True for stricter requirements

    # Rate limiting and security
    MAX_LOGIN_ATTEMPTS = 5
    LOGIN_LOCKOUT_DURATION = 15 * 60  # 15 minutes in seconds

    # OAuth providers (if needed)
    OAUTH_PROVIDERS = {
        "google": {
            "client_id": os.getenv("GOOGLE_CLIENT_ID"),
            "client_secret": os.getenv("GOOGLE_CLIENT_SECRET"),
        },
        "github": {
            "client_id": os.getenv("GITHUB_CLIENT_ID"),
            "client_secret": os.getenv("GITHUB_CLIENT_SECRET"),
        },
        "facebook": {
            "client_id": os.getenv("FACEBOOK_CLIENT_ID"),
            "client_secret": os.getenv("FACEBOOK_CLIENT_SECRET"),
        }
    }

    @classmethod
    def get_jwt_config(cls) -> Dict[str, Any]:
        """
        Get JWT configuration dictionary.

        Returns:
            Dictionary containing JWT configuration parameters
        """
        return {
            "algorithm": cls.JWT_ALGORITHM,
            "expires_delta": cls.JWT_EXPIRES_DELTA,
            "secret": cls.BETTER_AUTH_SECRET,
        }

    @classmethod
    def get_session_config(cls) -> Dict[str, Any]:
        """
        Get session configuration dictionary.

        Returns:
            Dictionary containing session configuration parameters
        """
        return {
            "cookie_name": cls.SESSION_COOKIE_NAME,
            "max_age": cls.SESSION_MAX_AGE,
            "same_site": cls.SAME_SITE_COOKIE_POLICY,
            "secure": cls.SECURE_COOKIE,
            "http_only": True,  # Prevent XSS by making cookie inaccessible to JavaScript
            "partitioned": False  # Enable partitioned cookies if needed for cross-site requests
        }

    @classmethod
    def get_security_config(cls) -> Dict[str, Any]:
        """
        Get security configuration dictionary.

        Returns:
            Dictionary containing security configuration parameters
        """
        return {
            "csrf_protection": cls.CSRF_PROTECTION_ENABLED,
            "same_site_policy": cls.SAME_SITE_COOKIE_POLICY,
            "secure_cookies": cls.SECURE_COOKIE,
            "max_login_attempts": cls.MAX_LOGIN_ATTEMPTS,
            "lockout_duration": cls.LOGIN_LOCKOUT_DURATION
        }

    @classmethod
    def is_oauth_provider_enabled(cls, provider: str) -> bool:
        """
        Check if a specific OAuth provider is configured and enabled.

        Args:
            provider: Name of the OAuth provider (e.g., "google", "github")

        Returns:
            Boolean indicating if the provider is enabled
        """
        provider_config = cls.OAUTH_PROVIDERS.get(provider)
        if not provider_config:
            return False

        # Check if both client_id and client_secret are set
        return bool(provider_config.get("client_id") and provider_config.get("client_secret"))

    @classmethod
    def get_enabled_oauth_providers(cls) -> list:
        """
        Get list of enabled OAuth providers.

        Returns:
            List of enabled OAuth provider names
        """
        enabled_providers = []
        for provider, config in cls.OAUTH_PROVIDERS.items():
            if cls.is_oauth_provider_enabled(provider):
                enabled_providers.append(provider)

        return enabled_providers

    @classmethod
    def validate_config(cls) -> bool:
        """
        Validate the Better Auth configuration.

        Returns:
            Boolean indicating if the configuration is valid
        """
        # Check if secret is properly set
        if not cls.BETTER_AUTH_SECRET or len(cls.BETTER_AUTH_SECRET) < 32:
            raise ValueError("BETTER_AUTH_SECRET must be at least 32 characters long")

        # Check if URL is properly set
        if not cls.BETTER_AUTH_URL:
            raise ValueError("BETTER_AUTH_URL must be set")

        return True


# Global instance of BetterAuthConfig
better_auth_config = BetterAuthConfig()

# Validate the configuration on startup
try:
    better_auth_config.validate_config()
except ValueError as e:
    print(f"Configuration error: {e}")
    raise


def get_better_auth_config() -> BetterAuthConfig:
    """
    Get the global Better Auth configuration instance.

    Returns:
        BetterAuthConfig instance
    """
    return better_auth_config


# Default configuration for Better Auth
BETTER_AUTH_CONFIG = {
    "secret": settings.BETTER_AUTH_SECRET,
    "baseURL": settings.BETTER_AUTH_URL,
    "session": {
        "maxAge": better_auth_config.SESSION_MAX_AGE,
        "updateAge": 24 * 60 * 60,  # Update age every 24 hours
    },
    "emailAndPassword": {
        "enabled": True,
        "requireEmailVerification": better_auth_config.EMAIL_VERIFICATION_REQUIRED,
        "minPasswordLength": better_auth_config.PASSWORD_MIN_LENGTH,
    },
    "socialProviders": {
        "google": better_auth_config.is_oauth_provider_enabled("google"),
        "github": better_auth_config.is_oauth_provider_enabled("github"),
        "facebook": better_auth_config.is_oauth_provider_enabled("facebook"),
    },
    "rateLimit": {
        "windowMs": 15 * 60 * 1000,  # 15 minutes
        "max": better_auth_config.MAX_LOGIN_ATTEMPTS,
    },
    "cookies": {
        "secure": better_auth_config.SECURE_COOKIE,
        "sameSite": better_auth_config.SAME_SITE_COOKIE_POLICY,
        "path": "/",
        "httpOnly": True,
    },
}