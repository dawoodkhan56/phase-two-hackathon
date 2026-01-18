from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4

from sqlmodel import Field, SQLModel


class TimestampMixin:
    """
    Mixin class that adds timestamp fields to models.

    Provides created_at and updated_at fields that are automatically managed.
    """
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow, nullable=False)
    updated_at: Optional[datetime] = Field(default=None, nullable=True)


class UUIDPrimaryKeyMixin:
    """
    Mixin class that adds UUID primary key field to models.
    """
    id: UUID = Field(default_factory=uuid4, primary_key=True)


class BaseSQLModel(SQLModel, TimestampMixin, UUIDPrimaryKeyMixin):
    """
    Base model class that combines timestamp mixin with SQLModel.

    All models should inherit from this class to have consistent timestamp behavior.
    """
    pass