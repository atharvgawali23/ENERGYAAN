import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """
    Base configuration for EnerGyaan application
    Load settings from environment variables with sensible defaults
    """

    # Flask settings
    DEBUG = os.getenv("DEBUG", "False").lower() == "true"
    TESTING = False

    # Database configuration
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URI", "sqlite:///energyaam.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # JWT configuration
    JWT_SECRET_KEY = os.getenv(
        "JWT_SECRET_KEY", "your_secret_key_here_change_in_production"
    )
    JWT_ACCESS_TOKEN_EXPIRES = int(os.getenv("JWT_TOKEN_EXPIRES", 3600))  # 1 hour

    # Security settings
    SESSION_COOKIE_SECURE = (
        os.getenv("SESSION_COOKIE_SECURE", "False").lower() == "true"
    )
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"

    # Rate limiting configuration
    RATELIMIT_STORAGE_URL = os.getenv("REDIS_URL", "memory://")
    RATELIMIT_STRATEGY = "fixed-window"

    # API request limits (requests per minute)
    RATE_LIMIT_LOGIN = 5  # 5 login attempts per minute
    RATE_LIMIT_REGISTER = 5  # 5 registrations per minute
    RATE_LIMIT_PREDICT = 10  # 10 predictions per minute
    RATE_LIMIT_HISTORY = 30  # 30 history requests per minute

    # Logging configuration
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

    # API versioning
    API_VERSION = "v1"

    # Security notes for developers:
    # 1. In production, ensure JWT_SECRET_KEY is set via environment variable
    # 2. Enable SESSION_COOKIE_SECURE=True in production (requires HTTPS)
    # 3. Use Redis for rate limiting in production: REDIS_URL=redis://localhost:6379
    # 4. Consider using HTTPS only in production
    # 5. Implement API key authentication for external integrations


class DevelopmentConfig(Config):
    """Development environment configuration"""

    DEBUG = True
    TESTING = False


class ProductionConfig(Config):
    """Production environment configuration"""

    DEBUG = False
    # In production:
    # - Set SESSION_COOKIE_SECURE = True
    # - Use environment variables for sensitive data
    # - Enable rate limiting with Redis
    # - Set up HTTPS


class TestingConfig(Config):
    """Testing environment configuration"""

    DEBUG = True
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    JWT_SECRET_KEY = "test-secret-key"
    RATELIMIT_ENABLED = False


# Select configuration based on environment
config = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
    "testing": TestingConfig,
    "default": DevelopmentConfig,
}
