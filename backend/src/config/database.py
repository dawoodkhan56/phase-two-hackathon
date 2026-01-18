from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlmodel import Session
from typing import Generator

from src.config.settings import settings


# Create the database engine
engine = create_engine(
    settings.NEON_DB_URL,
    echo=settings.DATABASE_ECHO,
    pool_pre_ping=True,  # Verify connections before use
    pool_recycle=300,    # Recycle connections every 5 minutes
)


# Create session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


def get_session() -> Generator[Session, None, None]:
    """
    Dependency to get database session.

    Yields:
        Session: Database session for use in API endpoints
    """
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()


# Create base class for models
Base = declarative_base()