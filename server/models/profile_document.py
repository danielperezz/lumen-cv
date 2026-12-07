"""
Profile document persistence: one JSON document per owner.
"""

from datetime import UTC, datetime

from sqlalchemy import JSON, Column, DateTime, Text

from server.database import Base


class ProfileDocument(Base):
    __tablename__ = "profile_documents"

    owner_key = Column(Text, primary_key=True)
    document = Column(JSON, nullable=False)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(UTC), nullable=False)
    updated_at = Column(
        DateTime(timezone=True), default=lambda: datetime.now(UTC), onupdate=lambda: datetime.now(UTC), nullable=False
    )
