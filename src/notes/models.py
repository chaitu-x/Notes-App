from sqlalchemy import Column, Integer, Text, String, Boolean, CheckConstraint, DateTime, func
from src.utils.db import Base

class NoteModel(Base):
    __tablename__ = "user_notes"

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=True)
    content = Column(Text, nullable=True)
    is_pinned = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), nullable=True)


    __table_args__ = (
        CheckConstraint(
            "NULLIF(TRIM(title), '') IS NOT NULL OR NULLIF(TRIM(content), '') IS NOT NULL",
            name="check_title_or_content_not_null"
        ),
    )