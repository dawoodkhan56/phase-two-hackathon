from sqlmodel import Session, select, func
from typing import List, Optional, TypeVar, Generic
from uuid import UUID

from src.models.user import User
from src.models.task import Task


T = TypeVar('T')


class DatabaseUtils:
    """
    Utility class for common database operations.

    This class provides helper methods for common database operations
    that can be reused across different services.
    """

    @staticmethod
    def get_record_by_id(session: Session, model_class: type, record_id: UUID):
        """
        Get a record by its ID.

        Args:
            session: Database session
            model_class: The model class to query
            record_id: ID of the record to retrieve

        Returns:
            The record if found, None otherwise
        """
        statement = select(model_class).where(model_class.id == record_id)
        return session.exec(statement).first()

    @staticmethod
    def get_records_by_user_id(session: Session, model_class: type, user_id: UUID) -> List:
        """
        Get all records associated with a specific user ID.

        Args:
            session: Database session
            model_class: The model class to query
            user_id: User ID to filter by

        Returns:
            List of records associated with the user
        """
        statement = select(model_class).where(model_class.user_id == user_id)
        return session.exec(statement).all()

    @staticmethod
    def record_exists(session: Session, model_class: type, record_id: UUID) -> bool:
        """
        Check if a record exists by its ID.

        Args:
            session: Database session
            model_class: The model class to query
            record_id: ID of the record to check

        Returns:
            True if the record exists, False otherwise
        """
        record = DatabaseUtils.get_record_by_id(session, model_class, record_id)
        return record is not None

    @staticmethod
    def count_records_by_user(session: Session, model_class: type, user_id: UUID) -> int:
        """
        Count the number of records associated with a specific user.

        Args:
            session: Database session
            model_class: The model class to query
            user_id: User ID to count records for

        Returns:
            Number of records associated with the user
        """
        statement = select(func.count(model_class.id)).where(model_class.user_id == user_id)
        return session.exec(statement).one()

    @staticmethod
    def delete_record_by_id(session: Session, model_class: type, record_id: UUID) -> bool:
        """
        Delete a record by its ID.

        Args:
            session: Database session
            model_class: The model class to delete from
            record_id: ID of the record to delete

        Returns:
            True if the record was deleted, False if it didn't exist
        """
        record = DatabaseUtils.get_record_by_id(session, model_class, record_id)
        if not record:
            return False

        session.delete(record)
        session.commit()
        return True

    @staticmethod
    def bulk_insert(session: Session, model_class: type, records: List[dict]):
        """
        Bulk insert multiple records.

        Args:
            session: Database session
            model_class: The model class to insert into
            records: List of dictionaries containing record data

        Returns:
            List of created records
        """
        objects = [model_class(**record) for record in records]
        session.add_all(objects)
        session.commit()
        return objects

    @staticmethod
    def update_record_fields(session: Session, record, update_data: dict):
        """
        Update specific fields of a record.

        Args:
            session: Database session
            record: The record object to update
            update_data: Dictionary of field-value pairs to update

        Returns:
            Updated record
        """
        for field, value in update_data.items():
            if hasattr(record, field):
                setattr(record, field, value)

        from datetime import datetime
        if hasattr(record, 'updated_at'):
            record.updated_at = datetime.utcnow()

        session.add(record)
        session.commit()
        session.refresh(record)
        return record